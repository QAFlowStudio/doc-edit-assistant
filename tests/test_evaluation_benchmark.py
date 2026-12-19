import unittest

from scripts.validate_evaluation import (
    CORE_MATRIX,
    SCORE_KEYS,
    validate_benchmark,
    validate_result_records,
)


class EvaluationBenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.cases = []
        for (doc_type, level), case_id in CORE_MATRIX.items():
            self.cases.append({
                "id": case_id,
                "document_type": doc_type,
                "input": "business input",
                "expected": {
                    "level": level,
                    "template": f"{level}-template",
                    "round1": ["identify"],
                    "round2": ["clarify"],
                    "round3": ["draft"],
                    "final": ["revise and deliver after third feedback", "do not ask a fourth confirmation"],
                },
                "user_feedback": ["one", "two", "three"],
                "failure": ["do not invent facts"],
            })

    def test_core_matrix_and_compound_cases_are_required(self):
        errors = validate_benchmark(
            {"schema_version": "1", "protocol": {"rounds": 3, "after_third_feedback": "revise_and_deliver_without_fourth_confirmation"}, "scoring_dimensions": {}, "cases": self.cases},
            "CMP-01 CMP-02 CMP-03",
        )
        self.assertEqual(errors, [])

    def test_missing_round_or_feedback_is_rejected(self):
        broken = [dict(case) for case in self.cases]
        broken[0] = dict(broken[0], user_feedback=["only one"])
        errors = validate_benchmark(
            {"schema_version": "1", "protocol": {}, "scoring_dimensions": {}, "cases": broken},
            "CMP-01 CMP-02 CMP-03",
        )
        self.assertTrue(any("expected 3 non-empty user_feedback" in error for error in errors))

    def test_pass_requires_three_rounds_evidence_and_nine_points(self):
        run = {
            "run_id": "run-1",
            "case_id": "EVAL-01",
            "status": "PASS",
            "skill_commit": "abc123",
            "model": "model-x",
            "host": "host-x",
            "executed_at": "2026-12-16",
            "evidence": {"transcript": "records/EVAL-01.md", "final_artifact": "artifacts/EVAL-01.md"},
            "rounds_completed": 3,
            "scores": {key: 2 for key in SCORE_KEYS},
            "open_blockers": [],
            "actual_document_type": "PRD",
            "actual_level": "L0",
            "actual_template": "micro-change",
        }
        remaining = [
            {"run_id": f"not-run-{case['id']}", "case_id": case["id"], "status": "NOT_RUN"}
            for case in self.cases if case["id"] != run["case_id"]
        ]
        self.assertEqual(
            validate_result_records({"runs": [run, *remaining]}, {case["id"] for case in self.cases}), []
        )

    def test_pass_without_evidence_or_with_low_score_is_rejected(self):
        run = {
            "case_id": "EVAL-01",
            "status": "PASS",
            "rounds_completed": 2,
            "scores": {key: 1 for key in SCORE_KEYS},
            "open_blockers": ["BLOCKER-1"],
        }
        errors = validate_result_records({"runs": [run]}, {case["id"] for case in self.cases})
        self.assertTrue(any("evidence.transcript" in error for error in errors))
        self.assertTrue(any("rounds_completed" in error for error in errors))
        self.assertTrue(any("at least 9/10" in error for error in errors))
        self.assertTrue(any("open blockers" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
