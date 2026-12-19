#!/usr/bin/env python3
"""Validate the business-evaluation benchmark and optional real-run records.

This validates benchmark integrity and evidence completeness. It does not execute
an Agent, judge document quality automatically, or turn CI success into a PASS.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK = ROOT / "tests/evaluation/benchmark-cases.json"
COMPOUND = ROOT / "tests/evaluation/compound-task-cases.md"

SCORE_KEYS = {
    "correctness_and_sources",
    "business_or_domain_coverage",
    "verifiability",
    "consistency_and_traceability",
    "conciseness_and_fit",
}
COMPOUND_CASE_IDS = {"CMP-01", "CMP-02", "CMP-03"}
CORE_MATRIX = {
    ("PRD", "L0"): "EVAL-01",
    ("PRD", "L1"): "EVAL-03",
    ("PRD", "L2"): "EVAL-04",
    ("PRD", "L3"): "EVAL-05",
    ("TECHNICAL_SOLUTION", "L0"): "TECH-L0",
    ("TECHNICAL_SOLUTION", "L1"): "TECH-L1",
    ("TECHNICAL_SOLUTION", "L2"): "TECH-L2",
    ("TECHNICAL_SOLUTION", "L3"): "TECH-L3",
    ("TEST_REPORT", "L0"): "REPORT-L0",
    ("TEST_REPORT", "L1"): "REPORT-L1",
    ("TEST_REPORT", "L2"): "REPORT-L2",
    ("TEST_REPORT", "L3"): "REPORT-L3",
}


def validate_benchmark(data: dict, compound_text: str) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["benchmark root must be a JSON object"]
    for key in ("schema_version", "protocol", "scoring_dimensions", "cases"):
        if key not in data:
            errors.append(f"benchmark missing top-level key: {key}")
    protocol = data.get("protocol", {})
    if not isinstance(protocol, dict):
        errors.append("protocol must be a JSON object")
        protocol = {}
    if protocol.get("rounds") != 3:
        errors.append("protocol.rounds must be exactly 3")
    if protocol.get("after_third_feedback") != "revise_and_deliver_without_fourth_confirmation":
        errors.append("protocol.after_third_feedback must prohibit default fourth confirmation")

    cases = data.get("cases", [])
    if not isinstance(cases, list) or not cases:
        return errors + ["benchmark cases must be a non-empty array"]

    by_id = {}
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            errors.append(f"case at index {index} must be a JSON object")
            continue
        case_id = case.get("id")
        if not isinstance(case_id, str) or not case_id.strip():
            errors.append(f"case at index {index} must have a non-empty string id")
            continue
        if case_id in by_id:
            errors.append(f"duplicate case id: {case_id}")
        by_id[case_id] = case
        expected = case.get("expected", {})
        if not isinstance(expected, dict):
            errors.append(f"{case_id}: expected must be a JSON object")
            expected = {}
        if not case.get("input"):
            errors.append(f"{case_id}: missing input")
        if not expected.get("level") or not expected.get("template"):
            errors.append(f"{case_id}: missing expected level/template")
        expected_mode = expected.get("protocol_mode", "THREE_ROUND")
        if not isinstance(expected_mode, str) or expected_mode not in {"THREE_ROUND", "USER_AUTHORIZED_SKIP"}:
            errors.append(f"{case_id}: unsupported expected.protocol_mode")
        if expected_mode == "THREE_ROUND":
            for round_key in ("round1", "round2", "round3"):
                behaviors = expected.get(round_key)
                if not isinstance(behaviors, list) or not behaviors or any(not isinstance(item, str) or not item.strip() for item in behaviors):
                    errors.append(f"{case_id}: {round_key} must contain non-empty expected behaviors")
            if "direct_delivery" in expected:
                errors.append(f"{case_id}: THREE_ROUND case must not define direct_delivery")
            required_feedback_count = 3
        else:
            if any(key in expected for key in ("round1", "round2", "round3")):
                errors.append(f"{case_id}: USER_AUTHORIZED_SKIP case must not define round expectations")
            direct_delivery = expected.get("direct_delivery")
            if not isinstance(direct_delivery, list) or not direct_delivery or any(not isinstance(item, str) or not item.strip() for item in direct_delivery):
                errors.append(f"{case_id}: direct_delivery must contain non-empty expected behaviors")
            required_feedback_count = 1
        final_behaviors = expected.get("final")
        if not isinstance(final_behaviors, list) or not final_behaviors or any(not isinstance(item, str) or not item.strip() for item in final_behaviors):
            errors.append(f"{case_id}: final must contain non-empty acceptance behaviors")
        feedback = case.get("user_feedback")
        if not isinstance(feedback, list) or len(feedback) != required_feedback_count or any(not isinstance(item, str) or not item.strip() for item in feedback):
            errors.append(f"{case_id}: expected {required_feedback_count} non-empty user_feedback entr(y/ies) for {expected_mode}")
        failure = case.get("failure")
        if not isinstance(failure, list) or not failure or any(not isinstance(item, str) or not item.strip() for item in failure):
            errors.append(f"{case_id}: failure must contain non-empty explicit failure conditions")
        document_type = case.get("document_type", "PRD")
        if not isinstance(document_type, str) or document_type not in {"PRD", "TECHNICAL_SOLUTION", "TEST_REPORT", "COMPOUND"}:
            errors.append(f"{case_id}: unsupported document_type")

    for (doc_type, level), expected_id in CORE_MATRIX.items():
        case = by_id.get(expected_id)
        if not case:
            errors.append(f"core matrix missing case: {expected_id}")
            continue
        actual_type = case.get("document_type", "PRD")
        actual_expected = case.get("expected", {})
        actual_level = actual_expected.get("level") if isinstance(actual_expected, dict) else None
        if actual_type != doc_type or actual_level != level:
            errors.append(
                f"{expected_id}: expected matrix {doc_type}/{level}, "
                f"found {actual_type}/{actual_level}"
            )

    for compound_id in ("CMP-01", "CMP-02", "CMP-03"):
        if compound_id not in compound_text:
            errors.append(f"compound benchmark missing {compound_id}")
    return errors


def benchmark_case_ids(data: dict) -> set[str]:
    """Return all structured and compound benchmark IDs accepted in result records."""
    ids = set(COMPOUND_CASE_IDS)
    if not isinstance(data, dict):
        return ids
    cases = data.get("cases")
    if isinstance(cases, list):
        for case in cases:
            if isinstance(case, dict):
                case_id = case.get("id")
                if isinstance(case_id, str) and case_id.strip():
                    ids.add(case_id)
    return ids


def benchmark_case_protocols(data: dict) -> dict[str, str]:
    """Return the expected interaction mode for each structured benchmark case."""
    if not isinstance(data, dict) or not isinstance(data.get("cases"), list):
        return {}
    protocols = {case_id: "THREE_ROUND" for case_id in COMPOUND_CASE_IDS}
    protocols.update({
        case["id"]: case.get("expected", {}).get("protocol_mode", "THREE_ROUND")
        for case in data["cases"]
        if isinstance(case, dict)
        and isinstance(case.get("id"), str)
        and isinstance(case.get("expected"), dict)
    })
    return protocols


def validate_result_records(payload: dict, case_ids: set[str], case_protocols: dict[str, str] | None = None) -> list[str]:
    errors: list[str] = []
    if not isinstance(payload, dict):
        return ["result file root must be a JSON object"]
    runs = payload.get("runs")
    if not isinstance(runs, list):
        return ["result file must contain a 'runs' array"]
    allowed_status = {"NOT_RUN", "PASS", "FAIL", "BLOCKED"}
    seen_run_ids = set()
    covered_case_ids = set()
    for index, run in enumerate(runs):
        if not isinstance(run, dict):
            errors.append(f"runs[{index}] must be a JSON object")
            continue
        run_id = run.get("run_id")
        label = run_id if isinstance(run_id, str) and run_id.strip() else f"runs[{index}]"
        if run_id is not None:
            if not isinstance(run_id, str) or not run_id.strip():
                errors.append(f"runs[{index}]: run_id must be a non-empty string")
            elif run_id in seen_run_ids:
                errors.append(f"{label}: duplicate run_id")
            else:
                seen_run_ids.add(run_id)
        case_id = run.get("case_id")
        if not isinstance(case_id, str) or case_id not in case_ids:
            errors.append(f"{label}: unknown or invalid case_id {case_id!r}")
            continue
        covered_case_ids.add(case_id)
        status = run.get("status")
        if not isinstance(status, str) or status not in allowed_status:
            errors.append(f"{label}: invalid status")
            continue
        if status != "PASS":
            continue
        if not isinstance(run_id, str) or not run_id.strip():
            errors.append(f"{label}: PASS requires a unique non-empty run_id")
        for field in ("skill_commit", "model", "host", "executed_at"):
            value = run.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{label}: PASS requires non-empty string {field}")
        evidence = run.get("evidence", {})
        if not isinstance(evidence, dict):
            errors.append(f"{label}: evidence must be a JSON object")
            evidence = {}
        for field in ("transcript", "final_artifact"):
            value = evidence.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{label}: PASS requires non-empty string evidence.{field}")
        rounds_completed = run.get("rounds_completed")
        protocol_mode = run.get("protocol_mode", "THREE_ROUND")
        if not isinstance(protocol_mode, str) or protocol_mode not in {"THREE_ROUND", "USER_AUTHORIZED_SKIP"}:
            errors.append(f"{label}: invalid protocol_mode")
        elif protocol_mode == "THREE_ROUND":
            if not isinstance(rounds_completed, int) or isinstance(rounds_completed, bool) or rounds_completed != 3:
                errors.append(f"{label}: THREE_ROUND PASS requires rounds_completed = 3")
        else:
            if not isinstance(rounds_completed, int) or isinstance(rounds_completed, bool) or rounds_completed != 0:
                errors.append(f"{label}: USER_AUTHORIZED_SKIP requires rounds_completed = 0")
            authorization = evidence.get("skip_authorization")
            if not isinstance(authorization, str) or not authorization.strip():
                errors.append(f"{label}: USER_AUTHORIZED_SKIP requires evidence.skip_authorization")
        expected_mode = (case_protocols or {}).get(case_id)
        if expected_mode and protocol_mode != expected_mode:
            errors.append(f"{label}: protocol_mode must match benchmark expectation {expected_mode}")
        scores = run.get("scores", {})
        if not isinstance(scores, dict):
            errors.append(f"{label}: scores must be a JSON object")
            scores = {}
        if set(scores) != SCORE_KEYS:
            errors.append(f"{label}: scores must contain exactly the five score dimensions")
        elif any(not isinstance(v, (int, float)) or isinstance(v, bool) or not 0 <= v <= 2 for v in scores.values()):
            errors.append(f"{label}: every score must be numeric and between 0 and 2")
        elif sum(scores.values()) < 9:
            errors.append(f"{label}: PASS requires a score of at least 9/10")
        blockers = run.get("open_blockers")
        if not isinstance(blockers, list):
            errors.append(f"{label}: open_blockers must be an array")
        elif blockers:
            errors.append(f"{label}: PASS cannot contain open blockers")
        for field in ("actual_document_type", "actual_level", "actual_template"):
            value = run.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{label}: PASS requires non-empty string {field}")
    missing_case_ids = case_ids - covered_case_ids
    for missing_id in sorted(missing_case_ids):
        errors.append(f"result records missing case: {missing_id}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, help="Optional JSON file containing real Agent run records")
    args = parser.parse_args()

    try:
        data = json.loads(BENCHMARK.read_text(encoding="utf-8"))
        compound_text = COMPOUND.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError) as exc:
        print("Evaluation validation: FAIL")
        print(f"- unable to read benchmark inputs: {exc}")
        return 1
    errors = validate_benchmark(data, compound_text)
    results = None
    if args.results:
        try:
            results = json.loads(args.results.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print("Evaluation validation: FAIL")
            print(f"- unable to read result records: {exc}")
            return 1
        errors.extend(validate_result_records(results, benchmark_case_ids(data), benchmark_case_protocols(data)))

    if errors:
        print("Evaluation validation: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Evaluation benchmark: PASS ({len(data['cases'])} structured cases; 12 core routes; 3 compound cases)")
    if args.results and results is not None:
        passed = sum(run.get("status") == "PASS" for run in results["runs"] if isinstance(run, dict))
        not_run = sum(run.get("status") == "NOT_RUN" for run in results["runs"] if isinstance(run, dict))
        three_round_passes = sum(
            run.get("status") == "PASS" and run.get("protocol_mode", "THREE_ROUND") == "THREE_ROUND"
            for run in results["runs"] if isinstance(run, dict)
        )
        authorized_skip_passes = sum(
            run.get("status") == "PASS" and run.get("protocol_mode") == "USER_AUTHORIZED_SKIP"
            for run in results["runs"] if isinstance(run, dict)
        )
        represented = {
            run.get("case_id") for run in results["runs"]
            if isinstance(run, dict) and isinstance(run.get("case_id"), str)
        }
        print(
            f"Run-record integrity: PASS ({len(represented)}/{len(benchmark_case_ids(data))} cases represented; "
            f"{passed} PASS runs ({three_round_passes} full three-round; "
            f"{authorized_skip_passes} user-authorized skips); {not_run} NOT_RUN records)"
        )
        if not_run == len(results["runs"]):
            print("Real Agent execution: NOT RUN (all result records remain NOT_RUN)")
        else:
            print("Real Agent execution: record references supplied; content quality is not automatically judged")
    else:
        print("Real Agent execution: NOT RUN (benchmark integrity only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
