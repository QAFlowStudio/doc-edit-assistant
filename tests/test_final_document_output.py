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


def test_all_templates_use_the_unified_confirmation_section():
    for relative_path in TEMPLATES:
        content = (ROOT / relative_path).read_text(encoding="utf-8")
        assert "待确认事项与依赖说明" in content, relative_path


def test_requirement_templates_do_not_emit_the_function_list_disclaimer():
    for relative_path in TEMPLATES[:5]:
        content = (ROOT / relative_path).read_text(encoding="utf-8")
        assert "注：功能清单用于概览本次需求范围" not in content, relative_path


def test_templates_do_not_contain_assistant_usage_notes():
    for relative_path in TEMPLATES:
        content = (ROOT / relative_path).read_text(encoding="utf-8")
        assert "使用原则：" not in content, relative_path


def test_skill_requires_process_free_final_output():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    rules = (ROOT / "references/final-document-output.md").read_text(encoding="utf-8")
    assert "references/final-document-output.md" in skill
    assert "内部执行" in rules
    assert "待确认事项与依赖说明" in rules
    assert "未擅自改写" in rules
