<div align="center">

  <h1>Doc Edit Assistant</h1>
  <h3>From Source Material to Clear, Reliable Documents</h3>
  <p><strong>面向 AI Agent 的专业文档编辑与设计 Skill</strong></p>
  <p>支持 PRD、技术方案和测试报告三类专业文档；依据用户输入和来源材料，完成内容分析、问题澄清、结构设计、质量门禁与规范交付。</p>

  <p>
    <img src="https://img.shields.io/badge/Skill-v2.1.0-2563EB" alt="Skill version 2.1.0">
    <img src="https://img.shields.io/badge/Agent-Codex%20%7C%20Claude%20Code%20%7C%20WorkBuddy%20%7C%20DeepSeek%20Harness%20%7C%20CodeBuddy%20%7C%20CodeArts%20Agent-475569" alt="Codex, Claude Code, WorkBuddy, DeepSeek Harness, CodeBuddy, and CodeArts Agent">
    <img src="https://img.shields.io/badge/Output-Markdown%20%7C%20Feishu%20%7C%20Word%20%7C%20PDF%20%7C%20HTML-0F766E" alt="Markdown, Feishu, Word, PDF and HTML output">
  </p>
</div>

<p align="center">
  不只是文字润色：从<strong>材料识别 → 内容分析 → 问题澄清 → 结构设计 → 质量门禁 → 文档交付</strong>，形成完整的专业文档处理流程。
</p>

---

## 能做什么

<table>
  <tr>
    <td width="50%">🔎 <strong>多类型文档分析</strong><br><sub>识别 PRD、技术方案和测试报告，按领域提取目标、范围、架构、执行结果与风险</sub></td>
    <td width="50%">🧭 <strong>类型与规模双路由</strong><br><sub>先识别文档类型，再按专业维度评估 L0–L3，选择对应模板</sub></td>
  </tr>
  <tr>
    <td>💬 <strong>三轮文档共创</strong><br><sub>PRD、技术方案和测试报告共用反馈节奏；第三轮反馈后直接修订并执行对应专业门禁</sub></td>
    <td>📝 <strong>按需生成专业文档</strong><br><sub>三类文档各有 L0–L3 模板，可将同一份主稿导出为 Word、PDF、HTML</sub></td>
  </tr>
  <tr>
    <td>🔗 <strong>关联与可追溯</strong><br><sub>检查功能之间的依赖、业务衔接、数据/状态关系，以及需求到验收的对应关系</sub></td>
    <td>☑ <strong>质量评审与交付</strong><br><sub>校验准确性、完整性、清晰度、逻辑一致性、排版和可验收性</sub></td>
  </tr>
</table>

## 核心特点

| 能力 | 带来的价值 |
|---|---|
| **小需求小文档，大需求充分分析** | 按文档类型使用独立专业维度评估 L0–L3，不因材料多、文档长或参与人多而扩大需求规模。 |
| **复杂度与调研深度分开决策** | 复杂度决定文档结构，调研深度决定补充信息的范围；高风险优先补足关键规则，不机械扩写。 |
| **三轮反馈嵌入主流程** | 理解与问题识别、澄清与方案决策、草案与最终确认；第三轮反馈后直接修订，不追加默认第四轮。 |
| **以输入为事实边界** | 只依据用户输入、已读取材料和明确确认的信息编辑文档；不补造业务规则、技术事实、执行数据、缺陷数量或质量结论。 |
| **事实可追溯，建议不混写** | 关键业务内容标明来源；未知保留 UNKNOWN，冲突保留 CONFLICT，专业建议单独标记 PROPOSED，未经用户采纳不进入正式需求。 |
| **最小充分表达** | 页面路径按改动范围定位；字段、权限、流程和验收按需展开，避免重复描述和模板堆砌。 |
| **交付前质量门禁** | 检查错别字、冗余、描述歧义、逻辑一致性、排版可读性和功能关联，发现问题先修复再复核。 |

## 工作流程

技术方案和测试报告在正式分析前，先确认文档风格、输出格式、阅读对象和表达详略；用户确认后再进入专业分析。该步骤不计入三轮反馈。PRD 继续沿用原有流程。从来源材料到专业文档交付，三轮反馈是文档共创检查点，嵌入原有分析与质量流程，不替代复杂度判断、模板路由和交付门禁。

<p align="center">
  <img src="assets/prd-workflow.svg" width="85%" alt="Doc Edit Assistant 工作流程图">
</p>

- **首步偏好确认：** 技术方案和测试报告新建/设计任务，先确认互联网企业通用风格/公文规范/团队自定义风格、输出格式、阅读对象和表达详略；默认项可一键接受，已明确项不重复询问。
- **输入识别：** 支持已有需求文档评审、需求变更、调研资料整理、草稿完善和口头需求梳理。依赖指定文档时，必须先成功读取正文。
- **问题先行：** 集中呈现问题、缺口、冲突和风险，说明原因、影响及需要用户决策的事项，不擅自补全关键需求。
- **按需推进：** 简单需求保持轻量；复杂需求围绕关键规则、角色、流程、数据、依赖和异常展开。
- **修复再交付：** 对最终文档进行内容与表达校验，修复发现的问题并复核；未解决事项明确标记和说明影响。

## 智能决策

文档类型、专业复杂度和调研深度分开决策：**文档类型决定专业规范，复杂度决定模板规模，调研深度决定需要补充多少信息。**

### 专业规模与模板路由

PRD、技术方案和测试报告分别使用不同的专业评分维度；不得把 PRD 的业务复杂度分数直接用于技术方案或测试报告。

| 级别 | 分数 | 典型情况 | 默认模板 |
|---|---:|---|---|
| **L0 微小** | 0–2 | 文案、单字段或低风险局部调整 | [微小变更](templates/micro-change.md) |
| **L1 小型** | 3–5 | 单一功能、小范围规则调整 | [小型需求](templates/small-feature.md) |
| **L2 中型** | 6–8 | 多场景、多规则或跨模块影响 | [标准需求](templates/standard-requirement.md) |
| **L3 大型** | 9–12 | 多模块/系统、复杂流程或广泛影响 | [复杂项目](templates/complex-initiative.md) |

资金、计费、结算、关键库存结果、权限隐私、安全合规、核心状态、不可逆操作和数据一致性等高风险事项会触发风险升级。未知维度标记 U，不按 0 分计算；风险升级意味着补足关键分析和验收，不代表必须扩大文档篇幅。



### 三类文档与 12 个规模模板

| 文档类型 | L0 | L1 | L2 | L3 |
|---|---|---|---|---|
| PRD | [微小变更](templates/micro-change.md) | [小型需求](templates/small-feature.md) | [标准需求](templates/standard-requirement.md) | [复杂项目](templates/complex-initiative.md) |
| 技术方案 | [技术变更](templates/technical-solution/L0-technical-change.md) | [轻量方案](templates/technical-solution/L1-lightweight-solution.md) | [标准方案](templates/technical-solution/L2-standard-solution.md) | [架构设计](templates/technical-solution/L3-architecture-design.md) |
| 测试报告 | [测试记录](templates/test-report/L0-test-record.md) | [简版报告](templates/test-report/L1-brief-report.md) | [标准报告](templates/test-report/L2-standard-report.md) | [综合报告](templates/test-report/L3-comprehensive-report.md) |

- PRD：按业务范围、角色、流程、规则、依赖和业务风险评估。
- 技术方案：按系统范围、架构变化、数据接口、技术依赖、非功能要求和实施风险评估。
- 测试报告：按测试范围、测试类型、版本环境、执行批次、缺陷风险和证据追溯复杂度评估。

各类型的评分细则、强制升级条件和模板边界见 [文档类型路由](references/document-type-routing.md)、[技术方案路由](references/technical-solution-routing.md) 和 [测试报告路由](references/test-report-routing.md)。

### 调研深度

| 深度 | 适用情况 | 调研范围 |
|---|---|---|
| **R0 轻量核对** | 目标明确、材料充分、风险低 | 核对目标、变更点、影响对象和验收 |
| **R1 定向补充** | 存在关键缺口或歧义 | 只补充影响需求结论的信息 |
| **R2 跨域调研** | 多模块/系统、高风险或关键依赖 | 分析上下游、权限、状态、异常和来源冲突 |

L0/L1 也可能需要 R1/R2，但不会因此自动使用大型模板。材料篇幅、文件数量和参与人数不直接决定复杂度或调研深度。

## 三轮文档共创

| 轮次 | 目标 | 主要产物 |
|---|---|---|
| **第一轮：理解与识别** | 对齐当前理解，识别问题、缺口、冲突和风险 | 问题清单、影响说明、待决策事项 |
| **第二轮：澄清与决策** | 补充关键信息，收敛范围、流程、规则和方案 | 澄清结果、关键方案及影响 |
| **第三轮：草案与确认** | 展示完整文档草案，吸收最终修改意见 | 修订后的正式文档与质量结论 |

三轮不是为了凑轮次提问。没有待澄清问题时，直接请用户确认阶段成果；简单需求每轮可以很简短。纯文档评审、格式转换和局部润色不强制执行三轮。用户明确授权跳过交互或直接出稿时，按授权处理并说明确认限制。

## 输出是什么

- **Markdown：** 默认格式，适合 Git 版本管理、差异比较和 AI Agent 读取。
- **飞书适配稿：** 提供便于复制到飞书文档的标题、段落和表格排版。
- **Word（.docx）：** 通过统一导出器从 Markdown 主稿生成可编辑文档，支持互联网通用风格和公文风格。
- **PDF（.pdf）：** 内置导出器生成中文可检索 PDF，并按所选风格映射版式。
- **HTML（.html）：** 内置导出器生成 UTF-8、语义化、响应式 HTML，CSS 内嵌，无需外部样式依赖。
- **双/多格式：** 从同一内容主稿派生，事实、编号、规则、验收和待确认项保持一致。

**风格与格式解耦：** 默认采用国内互联网企业通用文档风格，Markdown、飞书、Word、PDF 和 HTML 均遵循同一套标题层级、编号、术语和视觉层次原则。用户可另行选择 Word 公文版式风格；项目/团队模板优先。输出格式只负责承载风格，不决定使用哪套风格。

飞书适配稿是可复制的排版内容，**不代表自动创建或写入飞书云文档**；在线写入取决于宿主平台是否具备相应连接器、授权和文档权限。

**统一导出方式：** 将对应类型文档保存为 Markdown 主稿后，安装导出依赖并执行 `python scripts/export_prd.py 文档主稿.md --style internet --formats docx,pdf,html --out-dir dist`。公文风格使用 `--style government`。原有两套 Word 模板脚本仍用于生成空白/示例模板。飞书云文档在线写入仍依赖连接器、授权和文档权限。

PRD 模板继续保留需求背景、需求目标、功能清单三个必备章节；技术方案和测试报告使用各自的专业结构，不套用 PRD 章节约束。

## 怎么使用

**不需要记命令或手动走流程。** 安装 Skill 后，把文档材料交给 AI Agent，直接描述希望完成的任务即可。

| 任务 | 示例指令 |
|---|---|
| 从需求描述形成 PRD | 「根据这段需求描述梳理问题，经过需求澄清后形成需求文档。」 |
| 整理调研资料 | 「读取会议纪要和调研资料，提取事实、冲突和待确认事项。」 |
| 评审现有 PRD | 「评审这份需求文档，检查范围、角色、规则、流程、验收和冗余。」 |
| 设计技术方案 | 「基于已确认需求和现有技术资料，分析风险并形成 L0–L3 技术方案。」 |
| 生成测试报告 | 「读取本次版本的测试执行记录和缺陷数据，核对统计口径并形成测试报告。」 |
| 处理需求变更 | 「对比原需求和本次变更，只修订受影响的内容。」 |
| 轻量修改 | 「只调整这个字段，按小需求处理，不要重复描述未变化页面。」 |
| 输出双格式 | 「输出 Markdown 和飞书适配稿，确保内容一致。」 |

## 能力边界

<table>
  <tr>
    <th width="50%">✅ 可以完成</th>
    <th width="50%">⛔ 不负责 / 不会擅自做</th>
  </tr>
  <tr>
    <td>PRD、技术方案和测试报告的识别、分析、分级、路由与编写</td>
    <td>不替代产品负责人做关键业务决策</td>
  </tr>
  <tr>
    <td>评审现有文档，识别优点、缺陷、冲突和待确认项</td>
    <td>不把文件名、摘要或经验猜测当作已读取的正文</td>
  </tr>
  <tr>
    <td>定义业务规则、页面字段、权限、流程和验收要求</td>
    <td>不臆造缺失规则、菜单路径、字段取值或验收结果</td>
  </tr>
  <tr>
    <td>输出 Markdown、飞书适配稿、Word、PDF、HTML 及多格式内容</td>
    <td>不把可复制的飞书排版稿说成已写入云文档</td>
  </tr>
  <tr>
    <td>从产品、设计、研发和测试视角检查需求可理解性</td>
    <td>不替代代码实现、真实测试执行或正式发布审批</td>
  </tr>
</table>

## 宿主与模型兼容

**模型与宿主分离：** Codex、Claude Code、WorkBuddy、DeepSeek Harness、CodeBuddy Code、Huawei CodeArts Agent 是运行 Skill 的宿主；DeepSeek、混元、GLM、Kimi、MiniMax 等是宿主可选用的模型。模型负责理解与推理，宿主负责加载 Skill、读取文件、执行脚本和保存产物。仅接入模型 API 不代表具备本地文件操作能力。

| 适配对象 | 定位 | 当前适配方式 |
|---|---|---|
| Codex | Agent 宿主 | 原生 Skill 目录安装 |
| Claude Code | Agent 宿主 | 原生 Skill 目录安装 |
| WorkBuddy | 国内 Agent 宿主 | 专用 ZIP 包、WorkBuddy Frontmatter、参考资料加载入口和脚本执行说明 |
| DeepSeek Harness | Agent 宿主/运行框架 | 原生目录 Skill；支持 `.dsh/skills/` 与 `.agents/skills/` 项目级发现 |
| CodeBuddy Code | 国内 Agent 宿主 | 原生目录 Skill；项目级 `.codebuddy/skills/`，支持脚本与按需参考资料 |
| Huawei CodeArts Agent | 国内 Agent 宿主 | 原生 Skill；IDE 项目/个人级目录、ZIP 导入和 CLI 目录安装 |
| DeepSeek / 混元 / GLM / Kimi / MiniMax | 模型 | 在支持 Skill 与工具执行的宿主中使用；按统一运行验收矩阵验证 |

WorkBuddy、DeepSeek Harness、CodeBuddy、CodeArts Agent 等宿主适配和模型选择说明见 [宿主环境与国内模型兼容指南](references/host-runtime-compatibility.md)。各宿主的可用模型会随版本、套餐和配置变化，不在核心 Skill 中锁定具体型号。

## 项目资源

如果希望了解或扩展 Skill，可从以下入口开始：

- [SKILL.md](SKILL.md)：执行入口，包含完整工作流程、决策规则和行为约束。
- [PRD、技术方案与测试报告模板](templates/)：L0–L3 不同复杂度的需求文档模板。
- [文档类型、专业分析与工作流规范](references/)：文档类型路由、专业分析、首步交付偏好确认、交互、质量评审和输出规范。
- [技术方案与测试报告交付偏好](references/document-delivery-preferences.md)：正式分析前确认风格、格式、阅读对象和详略。
- [评测用例](tests/)：用于检查分级路由、需求交互和文档质量的回归案例。
- [统一导出器](scripts/export_prd.py)：从同一份 Markdown 主稿生成 Word、PDF 和 HTML。
- [平台运行验收](tests/runtime/README.md)：Codex、Claude Code、WorkBuddy、DeepSeek Harness、CodeBuddy、CodeArts Agent 及模型组合的统一真实交互验收标准。
- [WorkBuddy 打包器](scripts/package_workbuddy_skill.py)：生成可上传的 WorkBuddy 专用 Skill ZIP。
- [DeepSeek Harness 打包器](scripts/package_deepseek_harness_skill.py)：生成可安装到 `.dsh/skills/` 的 Skill ZIP。
- [CodeBuddy 打包器](scripts/package_codebuddy_skill.py)：生成可安装到 `.codebuddy/skills/` 的 Skill ZIP。
- [CodeArts Agent 打包器](scripts/package_codearts_agent_skill.py)：生成可导入 CodeArts Agent IDE 的 Skill ZIP（自动检查 5 MB 限制）。
- [CHANGELOG.md](CHANGELOG.md)：版本更新与变更记录。



### 安装与快捷部署

本项目适配 Codex、Claude Code、WorkBuddy、DeepSeek Harness、CodeBuddy Code 和 Huawei CodeArts Agent。各宿主的官方 Skill 目录、元数据要求、原生安装方式、快捷命令、安装验证和更新/卸载说明已集中整理，避免把第三方安装器误写成平台官方能力。

**从这里开始：** [安装指南（INSTALL.md）](INSTALL.md)

| 宿主 | 快捷安装方式 | 关键入口 |
|---|---|---|
| Codex | 内置 `$skill-installer` 或 Git clone | `.agents/skills/doc-edit-assistant/` |
| Claude Code | Git clone 到官方 Skill 目录 | `.claude/skills/doc-edit-assistant/` |
| WorkBuddy | 生成专用 ZIP 后上传 | Skills → Add Skill → Upload Skill |
| DeepSeek Harness | Git clone 到官方扫描目录 | `.dsh/skills/` 或 `.agents/skills/` |
| CodeBuddy Code | Git clone 到官方 Skill 目录 | `.codebuddy/skills/doc-edit-assistant/` |
| Huawei CodeArts Agent | 官方 `npx skills add` 或 IDE ZIP 导入 | `.codeartsdoer/skills/` |

安装方式必须区分宿主原生支持与快捷目录复制。没有官方 CLI 的平台，不使用虚构的统一安装命令。完整步骤、PowerShell 示例、作用域、更新卸载和官方文档链接见 [INSTALL.md](INSTALL.md)。

**官方目录速查：**

| 宿主 | 项目级目录 | 用户级目录 |
|---|---|---|
| Codex | `.agents/skills/doc-edit-assistant/` | `~/.agents/skills/doc-edit-assistant/` |
| Claude Code | `.claude/skills/doc-edit-assistant/` | `~/.claude/skills/doc-edit-assistant/` |
| DeepSeek Harness | `.dsh/skills/doc-edit-assistant/`（兼容 `.agents/skills/doc-edit-assistant/`） | `~/.dsh/skills/doc-edit-assistant/` 或 `~/.agents/skills/doc-edit-assistant/` |
| CodeBuddy Code | `.codebuddy/skills/doc-edit-assistant/` | `~/.codebuddy/skills/doc-edit-assistant/` |
| Huawei CodeArts Agent | `.codeartsdoer/skills/doc-edit-assistant/` | IDE：`%USERPROFILE%/.codeartsdoer/skills/doc-edit-assistant/`；CLI：`~/.codeartsdoer/skills/doc-edit-assistant/` |
| WorkBuddy | 按官方项目 Skill 目录机制 | 默认用户配置目录；推荐 ZIP 导入 |

---

**当前版本：2.1.0** · 详细执行规则以 [SKILL.md](SKILL.md) 为准。
