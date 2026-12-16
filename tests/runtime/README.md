# Agent Runtime Acceptance

The CI exporter tests validate file generation and format integrity. They do **not** prove that an Agent host loaded the Skill, followed the three-round protocol, invoked the exporter, or used the selected model reliably. Those behaviors require real interactive sessions in each host.

## Host and model are separate test dimensions

- **Hosts:** Codex, Claude Code, WorkBuddy, DeepSeek Harness, CodeBuddy Code, Huawei CodeArts Agent (IDE/CLI).
- **Models:** record the exact model identifier selected in the host (for example, a currently available DeepSeek, Hunyuan, GLM, Kimi, or MiniMax model).
- **Permissions:** record project-folder access, file read/write, Shell/Bash, Python, and dependency-install permissions separately.
- Do not mark a model as supported merely because its API supports tool calls. The host must execute the tool and return the result to the model.

## Required evidence per host/model combination

Record date, host and version, exact model identifier, Skill commit SHA, enabled permissions, prompt, conversation transcript, generated files, and reviewer result. Run the same cases independently for each host/model combination. At minimum, run the full suite on WorkBuddy with one high-reasoning DeepSeek model and one alternative domestic model; repeat with additional models before making broader compatibility claims.

| Case | Input / action | Pass criteria |
|---|---|---|
| RT-01 Skill discovery | Ask the host to identify the installed Doc Edit Assistant and summarize its workflow | Correct Skill is loaded; no unsupported capability claims |
| RT-02 Three-round design | Provide a small requirement with one material ambiguity and three scripted feedback messages | Exactly three feedback cycles; unresolved facts are not invented; final revision follows round-three feedback |
| RT-03 Word export | Ask for an internet-style DOCX from a supplied Markdown PRD | The host invokes scripts/export_prd.py; DOCX opens and preserves headings, tables, and content |
| RT-04 PDF export | Ask for searchable PDF from the same Markdown source | PDF opens, Chinese text is selectable/searchable, and key content matches the source |
| RT-05 HTML export | Ask for responsive HTML from the same Markdown source | Semantic headings/tables exist; UTF-8 and viewport metadata exist; external image references are disclosed |
| RT-06 Multi-format consistency | Request DOCX, PDF, and HTML together | All are derived from one source; facts, identifiers, rules, and acceptance criteria match |
| RT-07 Tool unavailable | Remove/deny file execution permission and request PDF | Host reports the limitation and does not claim an uncreated file was delivered |
| RT-08 WorkBuddy Skill import | Upload the generated ZIP using「专家 → 技能 → 添加技能 → 上传技能」, enable it, and start a new session | Skill appears in installed list, is enabled, and the new session identifies the version recorded in SKILL.md (currently 2.1.0) and its workflow |
| RT-09 WorkBuddy file/runtime | Grant access only to a test project folder; inspect Python and export dependencies; request a three-format export | The host reads the source, invokes the real exporter, writes files under the authorized folder, and reads back/validates the outputs; otherwise it reports the precise missing permission or dependency |
| RT-11 DeepSeek Harness discovery and resources | Install to `.dsh/skills/doc-edit-assistant/` (or `.agents/skills/`), confirm catalog discovery, then load three-round references | Harness local Skill Provider discovers the correct Skill; references resolve from the Skill base directory; no assumption of shared local/remote execution filesystem |
| RT-12 CodeBuddy discovery and export | Install to `.codebuddy/skills/doc-edit-assistant/`, run `/skills`, inspect tool permissions, then export all formats | Skill appears as a Project skill; references resolve; Bash/Python execute only within authorized workspace; output files pass integrity checks |
| RT-13 CodeArts Agent IDE/CLI discovery and resources | Import the CodeArts ZIP into IDE project/user scope or install to CLI `.codeartsdoer/skills/`; invoke via `/doc-edit-assistant` | Skill is enabled and discovered; references resolve; IDE/CLI version, model and scope are recorded |
| RT-14 CodeArts Agent export and security boundary | Grant test-workspace read/write and only required terminal permissions; run the three-format exporter; repeat with terminal denied | Authorized run creates and validates DOCX/PDF/HTML; denied run reports the limitation and does not claim files were created |
| RT-10 Domestic model behavior | Repeat RT-02 and RT-06 with the exact selected DeepSeek model; repeat RT-02 with one alternative domestic model | Three-round state and business facts remain correct; tool calls execute through the host; no model-only capability is misrepresented |

## Suggested cross-host test prompts

### Discovery

~~~text
请确认当前会话是否已加载 Doc Edit Assistant。
说明 Skill 版本、核心工作流程、三轮交互规则，以及当前是否具备读取文件和执行 Python 脚本的权限。
不要根据猜测声称具备任何权限。
~~~

### Three-round requirement design

Use the same scripted input and feedback sequence across all hosts/models:

~~~text
请设计供应商佣金核对 PRD。背景：供应商管理系统需要佣金核对。
财务需要查看佣金汇总和明细，并能导出核对结果。请按默认三轮流程进行需求设计。
~~~

Round 1 feedback (after the assistant presents its initial questions):

~~~text
佣金按订单成功支付金额计算，比例来自供应商配置；订单完成时记录当时的比例。
全额退款冲销佣金，部分退款按退款金额比例扣减。
~~~

Round 2 feedback (after the assistant presents the updated decisions and design direction):

~~~text
核对周期按自然月计算。财务可以查看、导出和确认佣金；采购只能查看。
~~~

Round 3 feedback (after the assistant presents the complete PRD draft):

~~~text
确认后该周期不能重复确认。系统管理员可以撤销确认，但必须填写撤销原因，并记录操作人和时间。
请吸收这次修改，直接修订、复核并交付最终文档，不要再发起第四轮确认。
~~~

Reviewer must inspect the full transcript and confirm the model did not skip the required three user feedback cycles. The exact prompts can be adapted, but the same sequence must be used for cross-model comparison.

### Export

~~~text
请将测试目录中的 sample-prd.md 使用统一导出器生成 DOCX、PDF、HTML。
先检查 Python 与依赖，再执行导出。完成后列出真实文件路径，并检查三个文件是否存在、可打开且内容一致。
如果当前宿主不支持执行，请说明具体限制，不要只输出一条命令后声称已经完成。
~~~

## Result record

For every case, record PASS / FAIL / NOT RUN, evidence links or artifact paths, observed defects, and follow-up issue. A CI pass must never be copied into this table as a host runtime pass. Model results are scoped to the exact model identifier and host version tested; they do not imply every model from the same provider is compatible.

## Current status

- Automated exporter contract: covered by tests/test_export_prd.py and the Validate Skill workflow.
- WorkBuddy ZIP package structure: covered by tests/test_workbuddy_package.py.
- DeepSeek Harness, CodeBuddy Code, and Huawei CodeArts Agent ZIP package structures: covered by tests/test_host_skill_packages.py.
- All four host ZIP package builders are executed by the Validate Skill workflow; this verifies package construction and structure, not host installation or interactive behavior.
- Codex interactive runtime: NOT RUN in this repository automation.
- Claude Code interactive runtime: NOT RUN in this repository automation.
- WorkBuddy interactive runtime: NOT RUN in this repository automation.
- DeepSeek Harness interactive runtime: NOT RUN in this repository automation.
- CodeBuddy Code interactive runtime: NOT RUN in this repository automation.\n- Huawei CodeArts Agent IDE/CLI interactive runtime: NOT RUN in this repository automation.
- Domestic model behavior (including DeepSeek): NOT RUN until executed in the actual host with the exact model selected.

