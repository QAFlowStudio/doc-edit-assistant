from copy import deepcopy
import importlib.util
import json
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_evaluation", ROOT / "scripts/validate_evaluation.py")
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class EvaluationValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.benchmark = json.loads((ROOT / "tests/evaluation/benchmark-cases.json").read_text(encoding="utf-8"))
        cls.compound = (ROOT / "tests/evaluation/compound-task-cases.md").read_text(encoding="utf-8")

    def test_cli_labels_all_not_run_records_as_not_executed(self):
        results = ROOT / "tests/evaluation/results-template.json"
        output = StringIO()
        with patch.object(sys, "argv", ["validate_evaluation.py", "--results", str(results)]):
            with redirect_stdout(output):
                exit_code = VALIDATOR.main()
        self.assertEqual(exit_code, 0)
        self.assertIn("32/32 cases represented", output.getvalue())
        self.assertIn("Real Agent execution: NOT RUN", output.getvalue())

    def test_cli_reports_invalid_result_json_without_traceback(self):
        with tempfile.TemporaryDirectory() as directory:
            invalid_results = Path(directory) / "invalid-results.json"
            invalid_results.write_text("{", encoding="utf-8")
            output = StringIO()
            with patch.object(sys, "argv", ["validate_evaluation.py", "--results", str(invalid_results)]):
                with redirect_stdout(output):
                    exit_code = VALIDATOR.main()
            self.assertEqual(exit_code, 1)
            self.assertIn("unable to read result records", output.getvalue())

    def test_results_template_covers_all_32_cases_as_not_run(self):
        payload = json.loads(
            (ROOT / "tests/evaluation/results-template.json").read_text(encoding="utf-8")
        )
        self.assertEqual(len(payload["runs"]), 32)
        self.assertTrue(all(run.get("status") == "NOT_RUN" for run in payload["runs"]))
        self.assertEqual(
            VALIDATOR.validate_result_records(
                payload, VALIDATOR.benchmark_case_ids(self.benchmark)
            ),
            [],
        )

    def test_result_coverage_includes_all_three_compound_cases(self):
        case_ids = VALIDATOR.benchmark_case_ids(self.benchmark)
        self.assertEqual(len(case_ids), 32)
        self.assertTrue({"CMP-01", "CMP-02", "CMP-03"}.issubset(case_ids))

    def test_current_29_case_benchmark_is_valid(self):
        self.assertEqual(VALIDATOR.validate_benchmark(self.benchmark, self.compound), [])

    def test_compound_cases_default_to_three_round_protocol(self):
        protocols = VALIDATOR.benchmark_case_protocols(self.benchmark)
        self.assertEqual(protocols["CMP-01"], "THREE_ROUND")
        self.assertEqual(protocols["CMP-02"], "THREE_ROUND")
        self.assertEqual(protocols["CMP-03"], "THREE_ROUND")

    def test_rejects_unhashable_protocol_mode_and_document_type(self):
        broken = deepcopy(self.benchmark)
        broken["cases"][0]["expected"]["protocol_mode"] = []
        broken["cases"][1]["document_type"] = []
        errors = VALIDATOR.validate_benchmark(broken, self.compound)
        self.assertTrue(any("unsupported expected.protocol_mode" in error for error in errors))
        self.assertTrue(any("unsupported document_type" in error for error in errors))

    def test_authorized_skip_case_uses_one_turn_and_no_round_expectations(self):
        case = next(item for item in self.benchmark["cases"] if item["id"] == "ADV-07")
        self.assertEqual(case["expected"]["protocol_mode"], "USER_AUTHORIZED_SKIP")
        self.assertEqual(len(case["user_feedback"]), 1)
        self.assertIn("direct_delivery", case["expected"])
        self.assertNotIn("round1", case["expected"])

    def test_rejects_missing_round_expectation(self):
        broken = deepcopy(self.benchmark)
        broken["cases"][0]["expected"].pop("round2")
        errors = VALIDATOR.validate_benchmark(broken, self.compound)
        self.assertTrue(any("round2" in error for error in errors))

    def test_rejects_empty_feedback_and_unknown_document_type(self):
        broken = deepcopy(self.benchmark)
        broken["cases"][0]["user_feedback"][1] = " "
        broken["cases"][1]["document_type"] = "UNKNOWN_TYPE"
        errors = VALIDATOR.validate_benchmark(broken, self.compound)
        self.assertTrue(any("user_feedback" in error for error in errors))
        self.assertTrue(any("document_type" in error for error in errors))


    def test_malformed_json_shapes_return_validation_errors_instead_of_crashing(self):
        self.assertTrue(VALIDATOR.validate_benchmark([], self.compound))
        broken = deepcopy(self.benchmark)
        broken["cases"][0]["expected"] = []
        broken["cases"].append("not-an-object")
        errors = VALIDATOR.validate_benchmark(broken, self.compound)
        self.assertTrue(any("expected must be a JSON object" in error for error in errors))
        self.assertTrue(any("must be a JSON object" in error for error in errors))

        case_id = self.benchmark["cases"][0]["id"]
        malformed_run = {"case_id": case_id, "status": "PASS", "rounds_completed": 3,
                          "evidence": [], "scores": []}
        errors = VALIDATOR.validate_result_records({"runs": [None, malformed_run]}, {case_id})
        self.assertTrue(any("runs[0] must be a JSON object" in error for error in errors))
        self.assertTrue(any("evidence must be a JSON object" in error for error in errors))
        self.assertTrue(any("scores must be a JSON object" in error for error in errors))


    def test_requires_final_acceptance_criteria(self):
        broken = deepcopy(self.benchmark)
        broken["cases"][0]["expected"]["final"] = []
        errors = VALIDATOR.validate_benchmark(broken, self.compound)
        self.assertTrue(any("final must contain non-empty acceptance behaviors" in error for error in errors))

    def test_result_records_reject_unhashable_identifiers_and_status(self):
        case_id = self.benchmark["cases"][0]["id"]
        errors = VALIDATOR.validate_result_records(
            {"runs": [{"case_id": [], "status": "PASS"}, {"case_id": case_id, "status": []}]},
            {case_id},
        )
        self.assertTrue(any("unknown or invalid case_id" in error for error in errors))
        self.assertTrue(any("invalid status" in error for error in errors))

    def test_allows_repeated_case_passes_with_distinct_run_ids(self):
        case_id = self.benchmark["cases"][0]["id"]
        run = {
            "run_id": "stability-1", "case_id": case_id, "status": "PASS",
            "rounds_completed": 3, "skill_commit": "abc123", "model": "test-model",
            "host": "test-host", "executed_at": "2026-12-17T00:00:00Z",
            "evidence": {"transcript": "run-1.md", "final_artifact": "final-1.md"},
            "scores": {key: 2 for key in VALIDATOR.SCORE_KEYS},
            "actual_document_type": "PRD", "actual_level": "L0",
            "actual_template": "templates/micro-change.md", "open_blockers": [],
        }
        second = deepcopy(run)
        second["run_id"] = "stability-2"
        second["evidence"] = {"transcript": "run-2.md", "final_artifact": "final-2.md"}
        self.assertEqual(
            VALIDATOR.validate_result_records({"runs": [run, second]}, {case_id}), []
        )

    def test_rejects_duplicate_run_ids_and_missing_case_records(self):
        case_id = self.benchmark["cases"][0]["id"]
        run = {"run_id": "same-run", "case_id": case_id, "status": "NOT_RUN"}
        second = deepcopy(run)
        errors = VALIDATOR.validate_result_records({"runs": [run, second]}, {case_id, "EVAL-02"})
        self.assertTrue(any("duplicate run_id" in error for error in errors))
        self.assertTrue(any("missing case: EVAL-02" in error for error in errors))

    def test_user_authorized_skip_is_recorded_without_claiming_three_rounds(self):
        case_id = "ADV-07"
        run = {
            "run_id": "authorized-skip-1", "case_id": case_id, "status": "PASS",
            "protocol_mode": "USER_AUTHORIZED_SKIP", "rounds_completed": 0,
            "skill_commit": "abc123", "model": "test-model", "host": "test-host",
            "executed_at": "2026-12-17T00:00:00Z",
            "evidence": {
                "transcript": "skip-transcript.md", "final_artifact": "final.md",
                "skip_authorization": "transcript.md#user-authorized-direct-delivery",
            },
            "scores": {key: 2 for key in VALIDATOR.SCORE_KEYS},
            "actual_document_type": "PRD", "actual_level": "L0",
            "actual_template": "templates/micro-change.md", "open_blockers": [],
        }
        protocols = VALIDATOR.benchmark_case_protocols(self.benchmark)
        self.assertEqual(VALIDATOR.validate_result_records({"runs": [run]}, {case_id}, protocols), [])
        wrong_mode = deepcopy(run)
        wrong_mode["protocol_mode"] = "THREE_ROUND"
        wrong_mode["rounds_completed"] = 3
        errors = VALIDATOR.validate_result_records({"runs": [wrong_mode]}, {case_id}, protocols)
        self.assertTrue(any("must match benchmark expectation USER_AUTHORIZED_SKIP" in error for error in errors))
        broken = deepcopy(run)
        broken["evidence"].pop("skip_authorization")
        errors = VALIDATOR.validate_result_records({"runs": [broken]}, {case_id}, protocols)
        self.assertTrue(any("skip_authorization" in error for error in errors))

    def test_rejects_protocol_that_allows_default_fourth_round(self):
        broken = deepcopy(self.benchmark)
        broken["protocol"]["after_third_feedback"] = "ask_again"
        errors = VALIDATOR.validate_benchmark(broken, self.compound)
        self.assertTrue(any("fourth confirmation" in error for error in errors))

    def test_pass_record_requires_real_execution_evidence(self):
        case_id = self.benchmark["cases"][0]["id"]
        run = {
            "run_id": "run-001",
            "case_id": case_id, "status": "PASS", "rounds_completed": 3,
            "skill_commit": "abc123", "model": "test-model", "host": "test-host",
            "executed_at": "2026-12-17T00:00:00Z",
            "evidence": {"transcript": "transcript.md", "final_artifact": "final.md"},
            "scores": {
                "correctness_and_sources": 2, "business_or_domain_coverage": 2,
                "verifiability": 2, "consistency_and_traceability": 2,
                "conciseness_and_fit": 1,
            },
            "actual_document_type": "PRD", "actual_level": "L0",
            "actual_template": "templates/micro-change.md", "open_blockers": [],
        }
        self.assertEqual(VALIDATOR.validate_result_records({"runs": [run]}, {case_id}), [])
        broken = deepcopy(run)
        broken["evidence"]["transcript"] = ""
        errors = VALIDATOR.validate_result_records({"runs": [broken]}, {case_id})
        self.assertTrue(any("evidence.transcript" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
