import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = [
    "templates/micro-change.md",
    "templates/small-feature.md",
    "templates/standard-requirement.md",
    "templates/complex-initiative.md",
    "templates/requirements-document-template.md",
    "templates/technical-solution/L0-technical-change.md",
    "templates/technical-solution/L1-lightweight-solution.md",
    "templates/technical-solution/L2-standard-solution.md",
    "templates/technical-solution/L3-architecture-design.md",
    "templates/test-report/L0-test-record.md",
    "templates/test-report/L1-brief-report.md",
    "templates/test-report/L2-standard-report.md",
    "templates/test-report/L3-comprehensive-report.md",
]


class FinalDocumentOutputTests(unittest.TestCase):
    def test_all_templates_use_the_unified_confirmation_section(self):
        for relative_path in TEMPLATES:
            with self.subTest(template=relative_path):
                content = (ROOT / relative_path).read_text(encoding="utf-8")
                self.assertIn("待确认事项与依赖说明", content)

    def test_requirement_templates_do_not_emit_the_function_list_disclaimer(self):
        for relative_path in TEMPLATES[:5]:
            with self.subTest(template=relative_path):
                content = (ROOT / relative_path).read_text(encoding="utf-8")
                self.assertNotIn("注：功能清单用于概览本次需求范围", content)

    def test_templates_do_not_contain_assistant_usage_notes(self):
        for relative_path in TEMPLATES:
            with self.subTest(template=relative_path):
                content = (ROOT / relative_path).read_text(encoding="utf-8")
                self.assertNotIn("使用原则：", content)
                self.assertNotIn("使用提醒：", content)
                self.assertNotIn("大型模板不代表每节都必须填写", content)
                self.assertNotIn("大型方案不意味着每节必须保留", content)
                self.assertNotIn("大型报告按实际项目裁剪", content)

    def test_missing_information_does_not_automatically_trigger_clarification(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        policy = (ROOT / "references/information-gap-and-clarification.md").read_text(encoding="utf-8")
        three_rounds = (ROOT / "references/three-round-interaction.md").read_text(encoding="utf-8")
        permissions = (ROOT / "references/ui-field-and-module-spec.md").read_text(encoding="utf-8")
        self.assertIn("references/information-gap-and-clarification.md", skill)
        self.assertIn("NOT_PROVIDED", policy)
        self.assertIn("NO_DIFFERENCE", policy)
        self.assertIn("不同答案会实质改变", policy)
        self.assertIn("明确无差异/不适用时直接记录结论，不提问", three_rounds)
        self.assertIn("无权限差异", permissions)
        self.assertIn("不生成权限 UNKNOWN", permissions)

    def test_non_text_source_assets_are_preserved(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        policy = (ROOT / "references/non-text-assets-preservation.md").read_text(encoding="utf-8")
        output = (ROOT / "references/final-document-output.md").read_text(encoding="utf-8")
        formats = (ROOT / "references/output-formats.md").read_text(encoding="utf-8")
        quality = (ROOT / "references/quality-review.md").read_text(encoding="utf-8")
        self.assertIn("references/non-text-assets-preservation.md", skill)
        self.assertIn("默认必须保留", policy)
        self.assertIn("原始目标 URL", policy)
        self.assertIn("位置可以调整", policy)
        self.assertIn("超链接、图片、截图、流程图", output)
        self.assertIn("本地相对图片安全嵌入 DOCX 和 PDF", formats)
        self.assertIn("不会自动下载远程图片", formats)
        self.assertIn("HTML 保留原始图片与超链接引用", formats)
        self.assertIn("原文中的链接、图片、截图、流程图、图表、附件和音视频", quality)

    def test_skill_requires_process_free_final_output(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        rules = (ROOT / "references/final-document-output.md").read_text(encoding="utf-8")
        self.assertIn("references/final-document-output.md", skill)
        self.assertIn("内部分析与对话说明", rules)
        self.assertIn("待确认事项与依赖说明", rules)
        self.assertIn("未擅自改写", rules)
        self.assertNotIn("注：功能清单用于概览本次需求范围", skill)


if __name__ == "__main__":
    unittest.main()
