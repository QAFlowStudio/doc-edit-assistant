from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DocumentTypeRoutingTests(unittest.TestCase):
    def test_document_type_router_maps_all_three_types(self):
        router = (ROOT / "references/document-type-routing.md").read_text(encoding="utf-8")
        for marker in (
            "PRD",
            "TECHNICAL_SOLUTION",
            "TEST_REPORT",
            "templates/micro-change.md",
            "templates/technical-solution/L0-technical-change.md",
            "templates/test-report/L0-test-record.md",
        ):
            self.assertIn(marker, router)

    def test_each_new_document_type_has_exactly_four_scale_templates(self):
        expected = {
            "technical-solution": {
                "L0-technical-change.md",
                "L1-lightweight-solution.md",
                "L2-standard-solution.md",
                "L3-architecture-design.md",
            },
            "test-report": {
                "L0-test-record.md",
                "L1-brief-report.md",
                "L2-standard-report.md",
                "L3-comprehensive-report.md",
            },
        }
        for category, filenames in expected.items():
            actual = {path.name for path in (ROOT / "templates" / category).glob("*.md")}
            self.assertEqual(actual, filenames)
            for filename in filenames:
                self.assertTrue((ROOT / "templates" / category / filename).read_text(encoding="utf-8").strip())

    def test_technical_templates_keep_proposals_distinct_from_facts(self):
        for path in (ROOT / "templates/technical-solution").glob("*.md"):
            content = path.read_text(encoding="utf-8")
            self.assertIn("文档类型：技术方案", content)
            self.assertIn("PROPOSED", content)

    def test_test_reports_require_execution_evidence_and_statuses(self):
        routing = (ROOT / "references/test-report-routing.md").read_text(encoding="utf-8")
        for marker in ("不得计为通过", "未提供真实执行记录时", "不得形成通过率", "缺陷数为 0"):
            self.assertIn(marker, routing)
        for path in (ROOT / "templates/test-report").glob("*.md"):
            content = path.read_text(encoding="utf-8")
            self.assertIn("文档类型：测试报告", content)
            self.assertIn("PASS", content)
            self.assertIn("FAIL", content)

    def test_delivery_preferences_are_confirmed_before_analysis(self):
        preferences = (ROOT / "references/document-delivery-preferences.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references/document-workflow-adaptation.md").read_text(encoding="utf-8")
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for marker in ("文档风格", "输出格式", "阅读对象", "表达详略", "用户确认偏好后", "不计入三轮专业反馈周期", "国内互联网企业通用专业风格"):
            self.assertIn(marker, preferences)
        self.assertIn("首步交付偏好确认", workflow)
        self.assertIn("references/document-delivery-preferences.md", skill)
        for path in (ROOT / "templates/technical-solution").glob("*.md"):
            self.assertTrue(any(word in path.read_text(encoding="utf-8") for word in ("摘要", "结论")))
        for path in (ROOT / "templates/test-report").glob("*.md"):
            self.assertTrue(any(word in path.read_text(encoding="utf-8") for word in ("摘要", "结论")))

    def test_existing_prd_template_paths_remain_unchanged(self):
        for rel in (
            "templates/micro-change.md",
            "templates/small-feature.md",
            "templates/standard-requirement.md",
            "templates/complex-initiative.md",
            "templates/requirements-document-template.md",
        ):
            self.assertTrue((ROOT / rel).is_file())


    def test_evaluation_benchmark_covers_all_core_routes_and_adversarial_cases(self):
        benchmark = json.loads((ROOT / "tests/evaluation/benchmark-cases.json").read_text(encoding="utf-8"))
        cases = benchmark["cases"]
        ids = [case["id"] for case in cases]
        self.assertEqual(len(ids), len(set(ids)), "benchmark case IDs must be unique")
        core = {
            (case["document_type"], case["expected"].get("level"))
            for case in cases
            if case["id"].startswith(("TECH-", "REPORT-", "EVAL-"))
        }
        for document_type in ("PRD", "TECHNICAL_SOLUTION", "TEST_REPORT"):
            for level in ("L0", "L1", "L2", "L3"):
                self.assertIn((document_type, level), core, f"missing core route: {document_type}/{level}")
        required_adversarial = {
            "ADV-01", "ADV-02", "ADV-03", "ADV-04",
            "ADV-05", "ADV-06", "ADV-07", "ADV-08", "ADV-09", "ADV-10",
            "ADV-11", "ADV-12",
        }
        self.assertTrue(required_adversarial.issubset(set(ids)))
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case.get("input", "").strip())
                mode = case.get("expected", {}).get("protocol_mode", "THREE_ROUND")
                expected_feedback_count = 1 if mode == "USER_AUTHORIZED_SKIP" else 3
                self.assertEqual(len(case.get("user_feedback", [])), expected_feedback_count)
                self.assertTrue(case.get("expected", {}).get("checks") or case.get("expected", {}).get("final") or case.get("expected", {}).get("round1") or case.get("expected", {}).get("direct_delivery"))
                self.assertTrue(case.get("failure"), "each scenario must define observable failure modes")


if __name__ == "__main__":
    unittest.main()
