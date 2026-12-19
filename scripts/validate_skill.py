#!/usr/bin/env python3
"""Static repository checks for the doc-edit-assistant Skill package and host compatibility."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "INSTALL.md",
    "references/three-round-interaction.md",
    "references/document-type-routing.md",
    "references/document-workflow-adaptation.md",
    "references/final-document-output.md",
    "references/information-gap-and-clarification.md",
    "references/non-text-assets-preservation.md",
    "tests/final-document-output-cases.md",
    "tests/test_final_document_output.py",
    "references/document-delivery-preferences.md",
    "references/technical-solution-routing.md",
    "references/test-report-routing.md",
    "tests/document-type-routing-cases.md",
    "tests/test_document_type_routing.py",
    "references/decision-routing.md",
    "references/document-review-and-rewrite.md",
    "references/quality-review.md",
    "references/workflow-state-transition.md",
    "tests/workflow-state-transition-cases.md",
    "references/output-formats.md",
    "references/word-output.md",
    "references/document-style-internet-general.md",
    "scripts/generate_word_template.py",
    "scripts/generate_word_internet_template.py",
    "scripts/export_prd.py",
    "requirements-export.txt",
    "requirements-test.txt",
    "tests/test_export_prd.py",
    "tests/fixtures/sample-prd.md",
    "tests/runtime/README.md",
    "references/host-runtime-compatibility.md",
    "scripts/package_workbuddy_skill.py",
    "tests/test_workbuddy_package.py",
    "scripts/package_deepseek_harness_skill.py",
    "scripts/package_codebuddy_skill.py",
    "scripts/package_codearts_agent_skill.py",
    "tests/test_host_skill_packages.py",
    "references/ui-field-and-module-spec.md",
    "tests/decision-routing-cases.md",
    "tests/page-location-granularity-cases.md",
    "tests/three-round-interaction-cases.md",
    "tests/evaluation/benchmark-cases.json",
    "tests/evaluation/scorecard.md",
    "tests/evaluation/compound-task-cases.md",
    "tests/evaluation/results-template.json",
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
REQUIRED_TEXT = {
    "README.md": [
        "三类文档与 12 个规模模板",
        "技术方案",
        "测试报告",
        "templates/technical-solution/L0-technical-change.md",
        "templates/test-report/L3-comprehensive-report.md",
        "首步偏好确认",
        "references/document-delivery-preferences.md",
    ],
    "INSTALL.md": [
        "Codex 内置安装器",
        "Claude Code",
        "WorkBuddy",
        "DeepSeek Harness",
        "CodeBuddy Code",
        "Huawei CodeArts Agent",
        "npx skills add https://github.com/QAFlowStudio/doc-edit-assistant --skill doc-edit-assistant -a codearts-agent",
        "官方规范核对清单",
    ],
    "SKILL.md": [
        "高质量专业文档",
        "references/document-type-routing.md",
        "references/document-workflow-adaptation.md",
        "references/final-document-output.md",
        "references/information-gap-and-clarification.md",
        "最终文档只呈现业务与决策结果",
        "references/technical-solution-routing.md",
        "references/test-report-routing.md",
        "templates/technical-solution/",
        "templates/test-report/",
        "第一轮：需求理解与问题识别",
        "第二轮：需求澄清与方案决策",
        "第三轮：需求草案与最终确认",
        "不再额外发起第四轮确认",
        "L0–L3",
        "R0–R2",
        "页面、模块、字段与测试点明确性",
        "查询区和列表区分开描述",
        "流程与状态流转强制约束",
        "操作者/角色",
        "流程与状态流转规范",
        "现有需求文档评审与修订规范",
        "scripts/export_prd.py",
        "requirements-export.txt",
        "唯一 Markdown 文档主稿",
        "Markdown、飞书、Word、PDF、HTML 输出路由、统一导出器用法及生成能力边界",
        "10.1 宿主环境适配",
        "references/host-runtime-compatibility.md",
        "DeepSeek 是模型品牌；DeepSeek Harness 是 Agent 宿主/运行框架",
    ],
    "references/output-formats.md": [
        "规范支持与仓库内置生成能力边界",
        "scripts/export_prd.py",
        "DOCX、PDF 和 HTML",
        "同一份 .md 主稿",
        "使用 `scripts/export_prd.py --formats docx` 从唯一 Markdown 主稿生成可编辑 DOCX",
    ],
    "references/quality-review.md": [
        "Word 是否由 scripts/export_prd.py",
        "PDF 是否为真实可打开、中文可检索的 PDF",
        "HTML 是否为真实 UTF-8 文件",
        "不得把空白模板当作 PRD",
        "多类型文档的专业质量门禁",
        "无真实执行记录时",
        "真实 Agent 运行时测试",
    ],
    "tests/test_export_prd.py": [
        "test_internet_style_exports_three_real_formats",
        "test_government_style_exports_three_real_formats",
    ],
    "scripts/package_workbuddy_skill.py": [
        'rglob("*.md")',
    ],
    "scripts/package_deepseek_harness_skill.py": [
        'rglob("*.md")',
    ],
    "scripts/package_codebuddy_skill.py": [
        'rglob("*.md")',
    ],
    "scripts/package_codearts_agent_skill.py": [
        'rglob("*.md")',
    ],
    "tests/test_workbuddy_package.py": [
        "test_package_contains_skill_runtime_and_resources",
    ],
    "tests/test_host_skill_packages.py": [
        "test_deepseek_harness_package",
        "test_codebuddy_package",
        "test_codearts_agent_package",
    ],
    "references/host-runtime-compatibility.md": [
        "模型与宿主分离",
        "WorkBuddy 适配",
        "DeepSeek Harness 适配",
        "CodeBuddy Code 适配",
        "华为云 CodeArts Agent（码道）适配",
        "DeepSeek 的两种使用方式",
        "个人 Skill 的实际 Python 解释器",
        "MCP",
    ],
    "tests/runtime/README.md": [
        "Codex interactive runtime: NOT RUN",
        "Claude Code interactive runtime: NOT RUN",
        "A CI pass must never be copied",
        "WorkBuddy interactive runtime: NOT RUN",
        "DeepSeek Harness interactive runtime: NOT RUN",
        "CodeBuddy Code interactive runtime: NOT RUN",
        "Huawei CodeArts Agent IDE/CLI interactive runtime: NOT RUN",
        "Domestic model behavior (including DeepSeek): NOT RUN",
    ],
    "tests/decision-routing-cases.md": [
        "案例 12：输出规范不得冒充内置导出器",
        "以上 11 个路由案例",
    ],
    "references/document-review-and-rewrite.md": [
        "证据化的优点与缺点",
        "跨章节一致性专项检查",
        "自动生成、AI 内容和跨系统发布",
        "异常与恢复",
        "尚不能作为已确认的实施依据",
    ],
    "references/three-round-interaction.md": [
        "第 1 轮 / 共 3 轮",
        "NOT_PROVIDED",
        "NO_DIFFERENCE",
        "第 2 轮 / 共 3 轮",
        "第 3 轮 / 共 3 轮",
        "不再发起第四轮",
        "CONFIRMED",
        "UNKNOWN",
        "CONFLICT",
        "PROPOSED",
        "NOT_PROVIDED |",
        "NO_DIFFERENCE |",
    ],
    "references/document-type-routing.md": [
        "文档类型识别",
        "PRD",
        "TECHNICAL_SOLUTION",
        "TEST_REPORT",
        "文档类型 + 专业规模级别",
    ],
    "references/technical-solution-routing.md": [
        "六维复杂度评分",
        "强制风险升级",
        "技术方案质量门禁",
        "文档结构与表达基线",
        "结论先行",
        "PROPOSED",
    ],
    "references/test-report-routing.md": [
        "六维复杂度评分",
        "强制风险升级",
        "执行证据与统计口径（强制）",
        "文档结构与表达基线",
        "摘要先行",
        "PASS",
        "FAIL",
        "BLOCKED",
        "NOT_RUN",
    ],
    "references/document-delivery-preferences.md": [
        "文档风格",
        "输出格式",
        "阅读对象",
        "表达详略",
        "用户确认偏好后",
        "不计入三轮专业反馈周期",
        "国内互联网企业通用专业风格",
    ],
    "references/information-gap-and-clarification.md": [
        "NOT_PROVIDED",
        "NO_DIFFERENCE",
        "只有缺口真实存在",
        "角色存在不代表一定存在权限差异",
    ],
    "references/non-text-assets-preservation.md": [
        "原文非文字素材保留规范",
        "默认必须保留",
        "原始目标 URL",
        "交付前强制检查",
    ],
    "references/output-formats.md": [
        "本地相对图片安全嵌入 DOCX 和 PDF",
        "路径越界、损坏或不支持的图片",
        "DOCX 超链接建立可点击关系",
        "PDF 保留可点击链接目标",
    ],
    "references/final-document-output.md": [
        "对话过程输出与最终文档交付分离",
        "章节映射",
        "待确认事项与依赖说明",
        "功能清单只列功能 ID",
    ],
    "references/document-workflow-adaptation.md": [
        "首步交付偏好确认",
        "三轮反馈映射",
        "PRD",
        "技术方案",
        "测试报告",
        "不追加默认第四轮",
    ],
    "tests/document-type-routing-cases.md": [
        "PRD 既有路由保持兼容",
        "没有执行记录",
        "复合交付",
    ],
    "references/decision-routing.md": [
        "未知维度记为 U",
        "不得按区间上限自动升级",
    ],
    "tests/three-round-interaction-cases.md": [
        "严格三个反馈周期，不追加第四轮",
        "第三次用户反馈后直接修订",
    ],
    "references/three-round-interaction.md": [
        "决策价值测试",
        "Q0 阻断决策",
        "Q1 重要决策",
        "Q2 次要细节",
    ],
    "references/ui-field-and-module-spec.md": [
        "查询区与列表区必须分别说明",
        "无权限差异",
        "不生成权限 UNKNOWN",
        "字段名称",
        "业务值",
        "所需角色/权限点",
        "前置条件/测试数据",
        "问题链接",
        "页面菜单路径与定位必须明确",
        "一级菜单 → 二级菜单 → 页面名称 → 模块名称 → 字段/操作项",
        "截图只能辅助说明，不能替代文字定位",
        "定位粒度智能决策",
        "多个字段新增或修改",
        "最小充分定位深度",
    ],
    "references/workflow-state-transition.md": [
        "操作者",
        "所需权限",
        "初始状态/开始条件",
        "结束条件",
        "状态流转表",
        "不默认要求 BPMN",
    ],
    "tests/workflow-state-transition-cases.md": [
        "简单直线流程优先文字",
        "审批流程明确角色和权限",
        "开始和结束条件明确",
        "复杂流程才使用图示",
    ],
    "references/quality-review.md": [
        "需求文档质量评分（内部自检）",
        "信息缺口与澄清必要性（全类型强制）",
        "正确性与来源",
        "简洁性与适配",
        "PASS",
        "PARTIAL_PASS",
        "BLOCKED",
        "无未解决 BLOCKER 或 MAJOR",
        "最终文档语言与表达门禁（强制）",
        "交付前校对清单",
        "错别字、漏字",
        "核心业务/技术规则、关键条件",
        "排版可读性与功能关联性门禁（强制）",
        "功能清单中的每项功能都能定位到对应的功能详细描述",
        "排版层次清晰",
        "页面菜单路径与元素定位",
        "最小充分定位层级",
        "同页多个字段集中列出",
    ],
}

def fail(message: str) -> None:
    print(f"ERROR: {message}")
    sys.exit(1)

for rel in REQUIRED_FILES:
    path = ROOT / rel
    if not path.is_file():
        fail(f"missing required file: {rel}")
    if not path.read_text(encoding="utf-8").strip():
        fail(f"empty required file: {rel}")

broken = []
link_pattern = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
for md in ROOT.rglob("*.md"):
    if any(part.startswith(".") for part in md.relative_to(ROOT).parts):
        continue
    content = md.read_text(encoding="utf-8")
    for target in link_pattern.findall(content):
        target = target.strip()
        if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
            continue
        target_path = target.split("#", 1)[0].split("?", 1)[0]
        if not target_path:
            continue
        resolved = (md.parent / target_path).resolve()
        if not resolved.exists():
            broken.append(f"{md.relative_to(ROOT)} -> {target}")

if broken:
    fail("broken relative Markdown links:\n  " + "\n  ".join(broken))

# Every PRD template must retain the same three mandatory sections and a shallow
# heading hierarchy. Explanatory notes under the feature list are prohibited.
TEMPLATE_FILES = [
    "templates/micro-change.md",
    "templates/small-feature.md",
    "templates/standard-requirement.md",
    "templates/complex-initiative.md",
    "templates/requirements-document-template.md",
]
for rel in TEMPLATE_FILES:
    content = (ROOT / rel).read_text(encoding="utf-8")
    headings = re.findall(r"^(#{1,6})\s+(.+)$", content, re.MULTILINE)
    heading_text = [title for _, title in headings]
    for required in ("需求背景", "需求目标", "功能清单", "功能详细描述"):
        if not any(required in title for title in heading_text):
            fail(f"{rel} missing required section: {required}")
    if "注：功能清单用于概览本次需求范围" in content:
        fail(f"{rel} contains a prohibited feature-list disclaimer")
    too_deep = [title for marks, title in headings if len(marks) > 4]
    if too_deep:
        fail(f"{rel} exceeds four heading levels: {too_deep[0]}")

for rel, markers in REQUIRED_TEXT.items():
    content = (ROOT / rel).read_text(encoding="utf-8")
    for marker in markers:
        if marker not in content:
            fail(f"{rel} missing required rule: {marker}")

# Canonical information-state definitions and Markdown table integrity.
skill_policy = (ROOT / "SKILL.md").read_text(encoding="utf-8")
interaction_policy = (ROOT / "references/three-round-interaction.md").read_text(encoding="utf-8")
if "UNKNOWN：缺失或含义不明确" in skill_policy:
    fail("SKILL.md contains a conflicting legacy UNKNOWN definition")
if r"|\n|" in interaction_policy:
    fail("three-round interaction table contains literal escaped newline markers")

# The package must keep a host-neutral Skill identity and document both install locations.
skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
frontmatter = re.match(r"^---\s*\n(.*?)\n---\s*\n", skill_text, re.DOTALL)
if not frontmatter:
    fail("SKILL.md must start with YAML frontmatter")
if not re.search(r"^name:\s*doc-edit-assistant\s*$", frontmatter.group(1), re.MULTILINE):
    fail("SKILL.md name must be doc-edit-assistant")
if len("doc-edit-assistant") > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", "doc-edit-assistant"):
    fail("SKILL.md name violates CodeArts Agent naming constraints")
description_match = re.search(r"^description:\s*(.+)$", frontmatter.group(1), re.MULTILINE)
if not description_match or len(description_match.group(1)) > 1024:
    fail("SKILL.md description must be non-empty and no longer than 1024 characters")
if not re.search(r"^description:\s*.+$", frontmatter.group(1), re.MULTILINE):
    fail("SKILL.md must define a non-empty description")
for metadata_key in ("display_name", "display_name_en", "description_zh", "description_en", "version", "author"):
    if not re.search(rf"^{metadata_key}:\s*.+$", frontmatter.group(1), re.MULTILINE):
        fail(f"SKILL.md missing host display metadata field: {metadata_key}")
version_match = re.search(r"^version:\s*([0-9]+\.[0-9]+\.[0-9]+)\s*$", frontmatter.group(1), re.MULTILINE)
if not version_match:
    fail("SKILL.md version metadata must use semantic versioning")
current_version = version_match.group(1)
version_markers = {
    "README.md": f"当前版本：{current_version}",
    "INSTALL.md": f"Doc Edit Assistant v{current_version}",
    "CHANGELOG.md": f"## [{current_version}]",
    "references/host-runtime-compatibility.md": f"Skill 版本 {current_version}",
}
for rel, marker in version_markers.items():
    content = (ROOT / rel).read_text(encoding="utf-8")
    if marker not in content:
        fail(f"{rel} must reference current Skill version {current_version}")
readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
for install_path in (
    ".agents/skills/doc-edit-assistant/",
    "~/.agents/skills/doc-edit-assistant/",
    ".claude/skills/doc-edit-assistant/",
    "~/.claude/skills/doc-edit-assistant/",
    ".dsh/skills/doc-edit-assistant/",
    ".codebuddy/skills/doc-edit-assistant/",
    "~/.codebuddy/skills/doc-edit-assistant/",
    ".codeartsdoer/skills/doc-edit-assistant/",
    "%USERPROFILE%/.codeartsdoer/skills/doc-edit-assistant/",
    "~/.codeartsdoer/skills/doc-edit-assistant/",
):
    if install_path not in readme_text:
        fail(f"README.md missing supported installation path: {install_path}")

benchmark_path = ROOT / "tests/evaluation/benchmark-cases.json"
try:
    benchmark = json.loads(benchmark_path.read_text(encoding="utf-8"))
except (json.JSONDecodeError, OSError) as exc:
    fail(f"invalid benchmark JSON: {exc}")

cases = benchmark.get("cases", [])
if len(cases) < 8:
    fail(f"benchmark must contain at least 8 cases; found {len(cases)}")
case_ids = [case.get("id") for case in cases]
if len(case_ids) != len(set(case_ids)) or any(not case_id for case_id in case_ids):
    fail("benchmark case IDs must be present and unique")

for case in cases:
    expected = case.get("expected", {})
    mode = expected.get("protocol_mode", "THREE_ROUND")
    if mode == "THREE_ROUND":
        round_keys = ("round1", "round2", "round3")
        feedback_count = 3
        if "direct_delivery" in expected:
            fail(f"{case.get('id')} THREE_ROUND case must not define direct_delivery")
    elif mode == "USER_AUTHORIZED_SKIP":
        round_keys = ()
        feedback_count = 1
        if any(key in expected for key in ("round1", "round2", "round3")):
            fail(f"{case.get('id')} authorized-skip case must not define round expectations")
        direct_delivery = expected.get("direct_delivery")
        if not isinstance(direct_delivery, list) or not direct_delivery or any(not isinstance(item, str) or not item.strip() for item in direct_delivery):
            fail(f"{case.get('id')} missing non-empty expected.direct_delivery")
    else:
        fail(f"{case.get('id')} has unsupported expected.protocol_mode")
    for required_key in (*round_keys, "final"):
        if not isinstance(expected.get(required_key), list) or not expected[required_key]:
            fail(f"{case.get('id')} missing non-empty expected.{required_key}")
    if not case.get("input") or not case.get("name"):
        fail(f"{case.get('id')} missing name or input")
    feedback = case.get("user_feedback")
    if not isinstance(feedback, list) or len(feedback) != feedback_count or any(not isinstance(item, str) or not item.strip() for item in feedback):
        fail(f"{case.get('id')} must define {feedback_count} non-empty user feedback entr(y/ies) for {mode}")

dimensions = benchmark.get("scoring_dimensions", [])
if len(dimensions) != 5 or sum(item.get("weight", 0) for item in dimensions) != 10:
    fail("benchmark must define five scoring dimensions with total weight 10")

# Cross-document consistency and adaptive page-location regression checks.
ui_spec = (ROOT / "references/ui-field-and-module-spec.md").read_text(encoding="utf-8")
quality_spec = (ROOT / "references/quality-review.md").read_text(encoding="utf-8")
quality_review_dimensions = quality_spec.split("## 3. 需求文档质量评分", 1)[0]
quality_section_ids = re.findall(r"^### ([A-J])\\.", quality_review_dimensions, re.MULTILINE)
if quality_section_ids != list("ABCDEFGHIJ"):
    fail("quality review dimensions must be uniquely numbered A through J in order")
compat_template = (ROOT / "templates/requirements-document-template.md").read_text(encoding="utf-8")
location_cases = (ROOT / "tests/page-location-granularity-cases.md").read_text(encoding="utf-8")
if "涉及字段、按钮、标签页、弹窗或抽屉时，继续定位到对应元素" in ui_spec:
    fail("UI spec contains the obsolete unconditional element-level location rule")
for marker in ("定位粒度智能决策", "同一页面内多个字段新增或修改", "最小充分定位深度"):
    if marker not in ui_spec:
        fail(f"UI spec missing adaptive location rule: {marker}")
if "是否按改动范围选择能够唯一识别对象的最小必要层级" not in quality_spec:
    fail("quality review does not enforce adaptive page-location granularity")
if "下游理解提示" in compat_template:
    fail("compatibility template must not contain a standalone downstream-understanding chapter")
for marker in ("同一页面多个字段", "同一页面多个独立模块", "单个字段独立变更", "多个页面分别改动"):
    if marker not in location_cases:
        fail(f"page-location regression cases missing coverage: {marker}")

skill_headings = (ROOT / "SKILL.md").read_text(encoding="utf-8")
h_general = skill_headings.find("### 6.1 PRD 模板的统一结构约束")
h_flow = skill_headings.find("### 6.2 PRD 流程与状态流转强制约束")
if h_general < 0 or h_flow < 0 or h_general > h_flow:
    fail("SKILL.md section 6 subsections must be ordered 6.1 then 6.2")

complex_template = (ROOT / "templates/complex-initiative.md").read_text(encoding="utf-8")
top_numbers = [int(n) for n in re.findall(r"^## (\d+)\. ", complex_template, re.MULTILINE)]
if top_numbers != list(range(1, len(top_numbers) + 1)):
    fail(f"complex-initiative top-level section numbering is not continuous: {top_numbers}")
compat_numbers = [int(n) for n in re.findall(r"^## (\d+)\. ", compat_template, re.MULTILINE)]
if compat_numbers != list(range(1, len(compat_numbers) + 1)):
    fail(f"compatibility template section numbering is not continuous: {compat_numbers}")


# Each supported document type must expose exactly four scale-specific templates.
DOCUMENT_TYPE_TEMPLATES = {
    "technical-solution": ["L0-technical-change.md", "L1-lightweight-solution.md", "L2-standard-solution.md", "L3-architecture-design.md"],
    "test-report": ["L0-test-record.md", "L1-brief-report.md", "L2-standard-report.md", "L3-comprehensive-report.md"],
}
for category, filenames in DOCUMENT_TYPE_TEMPLATES.items():
    if len(filenames) != 4:
        fail(f"{category} must define exactly four L0-L3 templates")
    for filename in filenames:
        rel = f"templates/{category}/{filename}"
        template_path = ROOT / rel
        if not template_path.is_file() or not template_path.read_text(encoding="utf-8").strip():
            fail(f"missing or empty document-type template: {rel}")
        content = template_path.read_text(encoding="utf-8")
        expected_type = "技术方案" if category == "technical-solution" else "测试报告"
        if f"文档类型：{expected_type}" not in content:
            fail(f"{rel} missing document type metadata")
        if category == "technical-solution" and "PROPOSED" not in content:
            fail(f"{rel} missing proposed-decision boundary")
        if category == "test-report" and ("PASS" not in content or "FAIL" not in content):
            fail(f"{rel} missing execution status fields")
test_routing = (ROOT / "references/test-report-routing.md").read_text(encoding="utf-8")
for marker in ("计划执行", "不得计为通过", "未提供真实执行记录时", "不得形成通过率"):
    if marker not in test_routing:
        fail(f"test-report routing missing evidence safeguard: {marker}")

# Validate the generated Word template's OOXML structure and actual layout properties.
from zipfile import ZipFile, BadZipFile
from docx import Document as WordDocument
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

word_template = ROOT / "dist" / "PRD-党政公文风格模板.docx"
internet_template = ROOT / "dist" / "PRD-国内互联网企业通用风格模板.docx"
if internet_template.exists():
    try:
        internet_word = WordDocument(internet_template)
        internet_section = internet_word.sections[0]
        for attr, expected in (("page_width", Cm(21)), ("page_height", Cm(29.7)), ("top_margin", Cm(2.54)), ("bottom_margin", Cm(2.54)), ("left_margin", Cm(3.17)), ("right_margin", Cm(3.17))):
            if abs(getattr(internet_section, attr) - expected) > 400:
                fail(f"internet-style Word template has incorrect {attr}")
        internet_normal = internet_word.styles["Normal"]
        internet_east = internet_normal._element.rPr.rFonts.get(qn("w:eastAsia"))
        if internet_east != "宋体" or internet_normal.font.size != Pt(12) or internet_normal.paragraph_format.line_spacing != 1.5:
            fail("internet-style Word body must use 12 pt 宋体 and 1.5 line spacing")
        for level, east, size in ((1, "黑体", 16), (2, "黑体", 14), (3, "楷体_GB2312", 12), (4, "宋体", 12)):
            style = internet_word.styles[f"Internet Heading {level}"]
            actual = style._element.rPr.rFonts.get(qn("w:eastAsia"))
            if actual != east or style.font.size != Pt(size) or not style.font.bold:
                fail(f"internet-style Word heading level {level} has incorrect typography")
        if not any(p.text == "1 需求背景" for p in internet_word.paragraphs):
            fail("internet-style Word template missing numbered PRD sections")
    except (KeyError, AttributeError, TypeError, ValueError) as exc:
        fail(f"internet-style Word template validation failed: {exc}")

if word_template.exists():
    try:
        with ZipFile(word_template) as archive:
            required_parts = {
                "[Content_Types].xml",
                "word/document.xml",
                "word/styles.xml",
                "word/footer1.xml",
                "word/footer2.xml",
            }
            missing_parts = required_parts.difference(archive.namelist())
            if missing_parts:
                fail(f"generated Word template missing OOXML parts: {sorted(missing_parts)}")
            document_xml = archive.read("word/document.xml").decode("utf-8")
            for marker in ("需求背景", "需求目标", "功能清单", "功能详细描述", "（1）"):
                if marker not in document_xml:
                    fail(f"generated Word template missing required PRD content: {marker}")
            if document_xml.count("<w:docGrid") != 1:
                fail("generated Word template must contain exactly one document grid")

        word = WordDocument(word_template)
        section = word.sections[0]
        for attr, expected in (
            ("page_width", Cm(21)),
            ("page_height", Cm(29.7)),
            ("top_margin", Cm(3.7)),
            ("bottom_margin", Cm(3.5)),
            ("left_margin", Cm(2.8)),
            ("right_margin", Cm(2.6)),
        ):
            if abs(getattr(section, attr) - expected) > 400:
                fail(f"generated Word template has incorrect {attr}")

        grid = section._sectPr.find(qn("w:docGrid"))
        if grid is None or grid.get(qn("w:type")) != "linesAndChars":
            fail("generated Word template must define a linesAndChars document grid")
        if grid.get(qn("w:linePitch")) != "560" or grid.get(qn("w:charSpace")) != "0":
            fail("generated Word template document grid must use a 28 pt line pitch")

        normal = word.styles["Normal"]
        normal_east = normal._element.rPr.rFonts.get(qn("w:eastAsia"))
        if normal_east != "仿宋_GB2312" or normal.font.size != Pt(16):
            fail("Word body must use 16 pt 仿宋_GB2312")
        if normal.paragraph_format.line_spacing != Pt(28):
            fail("Word body must use fixed 28 pt line spacing")
        body_example = next((p for p in word.paragraphs if p.text.startswith("说明需求来源")), None)
        if body_example is None or body_example.paragraph_format.first_line_indent != Pt(32):
            fail("Word body must use a two-character first-line indent")

        expected_styles = {
            "PRD 一级标题": "黑体",
            "PRD 二级标题": "楷体_GB2312",
            "PRD 三级标题": "仿宋_GB2312",
            "PRD 四级标题": "仿宋_GB2312",
        }
        for style_name, east_font in expected_styles.items():
            style = word.styles[style_name]
            actual_east = style._element.rPr.rFonts.get(qn("w:eastAsia"))
            if actual_east != east_font or style.font.size != Pt(16):
                fail(f"Word heading style {style_name} has incorrect font or size")
            if style.font.bold:
                fail(f"Word heading style {style_name} must not force bold")

        title_runs = [run for p in word.paragraphs for run in p.runs if run.text == "产品需求文档"]
        if not title_runs:
            fail("Word template title is missing")
        title_run = title_runs[0]
        title_east = title_run._element.rPr.rFonts.get(qn("w:eastAsia"))
        if title_east != "方正小标宋简体" or title_run.font.size != Pt(22) or title_run.bold:
            fail("Word title must be centered, 22 pt 方正小标宋简体, and not bold")

        if not word.settings.odd_and_even_pages_header_footer:
            fail("Word template must enable separate odd/even page footers")
        if section.footer.paragraphs[0].alignment != WD_ALIGN_PARAGRAPH.RIGHT:
            fail("odd-page number must be right-aligned")
        if section.even_page_footer.paragraphs[0].alignment != WD_ALIGN_PARAGRAPH.LEFT:
            fail("even-page number must be left-aligned")
        for footer in (section.footer, section.even_page_footer):
            xml = footer._element.xml
            if "PAGE" not in xml or 'w:val="28"' not in xml:
                fail("page number must use a PAGE field in 14 pt text")
            if "— " not in "".join(p.text for p in footer.paragraphs):
                fail("page number must have a leading one-character dash")
    except BadZipFile:
        fail("generated Word template is not a valid DOCX package")
    except (KeyError, AttributeError, TypeError, ValueError) as exc:
        fail(f"generated Word template layout validation failed: {exc}")

exporter_text = (ROOT / "scripts/export_prd.py").read_text(encoding="utf-8")
for marker in ("def export_docx", "def export_pdf", "def export_html", "STSong-Light", "data-style"):
    if marker not in exporter_text:
        fail(f"unified exporter missing implementation marker: {marker}")
for dependency in ("python-docx", "mistune", "beautifulsoup4", "reportlab"):
    if dependency not in (ROOT / "requirements-export.txt").read_text(encoding="utf-8"):
        fail(f"requirements-export.txt missing dependency: {dependency}")
runtime_acceptance = (ROOT / "tests/runtime/README.md").read_text(encoding="utf-8")
if any(marker not in runtime_acceptance for marker in ("Codex interactive runtime: NOT RUN", "Claude Code interactive runtime: NOT RUN", "WorkBuddy interactive runtime: NOT RUN", "Domestic model behavior (including DeepSeek): NOT RUN")):
    fail("runtime acceptance must distinguish unexecuted host/model tests from CI checks")

print(f"PASS: {len(REQUIRED_FILES)} required files, Markdown links, protocol markers, 12 scale templates, exporter contract, WorkBuddy package contract, and {len(cases)} benchmark cases validated.")
print("NOTE: Static validation only; real multi-turn model behavior requires separate dialogue evaluation.")
