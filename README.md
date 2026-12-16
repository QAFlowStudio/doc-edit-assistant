<div align="center">

# Doc Edit Assistant

### 面向 AI Agent 的专业文档设计、编辑与评审 Skill

支持 **PRD、技术方案、测试报告** 三类专业文档。从材料理解、问题澄清到模板选择、内容生成和质量检查，帮助用户更快形成清晰、可靠、可评审的文档。

<p>
  <img src="https://img.shields.io/badge/Skill-v2.1.0-2563EB" alt="Skill version 2.1.0">
  <img src="https://img.shields.io/badge/Document-PRD%20%7C%20Technical%20Solution%20%7C%20Test%20Report-475569" alt="PRD, Technical Solution, Test Report">
  <img src="https://img.shields.io/badge/Output-Markdown%20%7C%20Word%20%7C%20PDF%20%7C%20HTML-0F766E" alt="Markdown, Word, PDF, HTML">
</p>

</div>

---

## 能做什么

Doc Edit Assistant 不只是润色文字，而是根据文档类型和实际任务，完成从输入材料到专业文档交付的完整工作。

| 文档类型 | 能力说明 | 模板体系 |
|---|---|---|
| **PRD 需求文档** | 从业务想法、需求描述和现有资料中梳理背景、目标、功能、规则、流程、异常及验收要求；也可评审和修订已有 PRD。 | L0 微小变更 · L1 小型需求 · L2 标准需求 · L3 复杂项目 |
| **技术方案** | 基于已确认需求和技术资料，分析现状、架构、模块、数据接口、技术依赖、可靠性、安全及实施风险，形成可评审的设计方案。 | L0 技术变更 · L1 轻量方案 · L2 标准方案 · L3 架构设计 |
| **测试报告** | 汇总真实测试范围、版本环境、执行结果、缺陷和质量风险，核对统计口径，形成有证据支撑的测试记录或质量报告。 | L0 测试记录 · L1 简版报告 · L2 标准报告 · L3 综合报告 |

也支持现有文档评审、内容重组、需求变更影响分析、局部修订，以及从同一份 Markdown 主稿生成多种格式。

## 工作流程

围绕“先理解、再决策、后成稿、交付前复核”组织工作。根据文档类型和任务复杂度调整分析深度，不要求用户手动选择模板或执行复杂命令。

<ol>
  <li>**识别任务与文档类型**：判断用户要创建、评审、修订哪类文档，明确输入材料和交付目标。</li>
  <li>**首步偏好确认**：技术方案和测试报告新建/设计任务，在正式分析前确认文档风格、输出格式、阅读对象和表达详略；用户确认后再开始工作。PRD 沿用原有流程，已明确的选项不重复询问。</li>
  <li>**智能分析与决策**：提取事实、识别缺口和冲突，分别评估文档专业复杂度、风险和所需调研深度，选择对应 L0–L3 模板。</li>
  <li>**三轮反馈与内容收敛**：第一轮理解与问题识别；第二轮澄清与关键决策；第三轮展示草案并吸收修改意见。简单任务保持轻量，纯评审和格式转换不强制走满三轮。</li>
  <li>**生成文档与质量检查**：按选定模板形成文档，检查事实准确性、结构完整性、逻辑一致性、风险覆盖和表达质量。</li>
  <li>**修订并交付**：修复发现的问题，按确认的格式输出；多格式内容从同一主稿派生，保持事实、数据和结论一致。</li>
</ol>

<details>
<summary>查看三轮反馈的具体目标</summary>

| 轮次 | 主要目标 | 阶段产物 |
|---|---|---|
| 第一轮：理解与识别 | 对齐理解，集中识别问题、缺口、冲突和风险，并说明影响 | 问题清单与待确认事项 |
| 第二轮：澄清与决策 | 补充关键信息，收敛范围、流程、规则或技术方案 | 澄清结果与关键决策 |
| 第三轮：草案与确认 | 展示完整文档草案，吸收最后修改意见 | 修订后的文档与质量结论 |

偏好确认不计入三轮反馈，也不额外增加默认第四轮。用户明确授权直接出稿时，可按授权处理，并说明尚未确认的事项。

</details>

## 模板体系：三类文档与 12 个规模模板

项目提供 **3 类文档 × 4 个复杂度级别，共 12 个专业模板**。每类文档独立评估复杂度，按 L0 到 L3 从轻量到完整递进；风险升级会增加必要分析和验证，不会机械扩大文档篇幅。

### PRD｜需求文档

| 级别 | 模板 | 适用范围 |
|---|---|---|
| **L0 微小** | [微小变更](templates/micro-change.md) | 文案、单字段或低风险局部调整 |
| **L1 小型** | [小型需求](templates/small-feature.md) | 单一功能或小范围规则调整 |
| **L2 标准** | [标准需求](templates/standard-requirement.md) | 多场景、多规则或跨模块需求 |
| **L3 复杂** | [复杂项目](templates/complex-initiative.md) | 多模块、多系统或复杂业务流程 |

### 技术方案

| 级别 | 模板 | 适用范围 |
|---|---|---|
| **L0 微小** | [技术变更](templates/technical-solution/L0-technical-change.md) | 局部技术调整或低风险变更 |
| **L1 小型** | [轻量方案](templates/technical-solution/L1-lightweight-solution.md) | 单模块、有限依赖的实现方案 |
| **L2 标准** | [标准方案](templates/technical-solution/L2-standard-solution.md) | 多模块协作、数据接口或重要技术决策 |
| **L3 复杂** | [架构设计](templates/technical-solution/L3-architecture-design.md) | 跨系统架构、复杂依赖或重大技术改造 |

### 测试报告

| 级别 | 模板 | 适用范围 |
|---|---|---|
| **L0 微小** | [测试记录](templates/test-report/L0-test-record.md) | 单点验证或简单测试记录 |
| **L1 小型** | [简版报告](templates/test-report/L1-brief-report.md) | 单一功能或有限范围测试 |
| **L2 标准** | [标准报告](templates/test-report/L2-standard-report.md) | 多场景、多模块或常规版本测试 |
| **L3 复杂** | [综合报告](templates/test-report/L3-comprehensive-report.md) | 大型版本、跨系统测试或综合质量评估 |

## 核心特点

### 智能决策，而不是固定套模板

- **先分文档类型，再评估规模**：PRD、技术方案、测试报告分别使用专业评分维度和质量标准。
- **复杂度与调研深度分开判断**：复杂度决定文档结构，调研深度决定需要补充多少信息；材料长短、文件数量不直接决定级别。
- **风险驱动分析**：资金、计费、权限、安全、核心状态、数据一致性等高风险事项触发必要升级，不以增加篇幅代替风险控制。
- **未知不当作已知**：证据不足的维度标记待确认，不把未知按低风险或零分处理。

### 专业内容与事实边界

- **问题先行**：先集中呈现问题、缺口、冲突和风险，说明原因及其影响，不擅自补全关键需求或设计决策。
- **事实可追溯**：区分来源事实、用户确认内容、待确认信息和建议方案；不把建议写成已确定结论。
- **领域规则独立**：PRD 关注业务规则与验收，技术方案关注设计依据与实施风险，测试报告关注执行证据与统计口径。
- **最小充分表达**：按实际范围组织章节，删除不适用内容，避免重复描述和模板堆砌。

### 一致的文档交付体验

- **风格可选**：默认采用国内互联网企业通用专业风格，也可选择正式公文规范风格或企业/团队自定义规范。
- **格式可选**：支持 Markdown、Word、PDF、HTML；提供便于复制到飞书的适配稿。
- **质量门禁**：交付前检查内容、结构、逻辑、术语、排版及专业风险，发现问题先修复再复核。
- **主稿一致**：多格式交付从同一份 Markdown 主稿生成，避免不同文件的事实、数据和结论不一致。

## 如何使用

安装 Skill 后，直接向 AI Agent 描述任务并提供相关材料即可，无需记忆专用命令。

| 想完成的任务 | 可以这样提出 |
|---|---|
| 设计 PRD | “根据这段业务描述梳理问题，经过需求澄清后形成 PRD。” |
| 设计技术方案 | “基于已确认需求和现有技术资料，分析风险并形成技术方案。” |
| 生成测试报告 | “根据本次版本的测试执行记录和缺陷数据，核对统计口径并生成测试报告。” |
| 评审已有文档 | “检查这份文档的完整性、逻辑、风险和待确认事项，并给出修订建议。” |
| 分析需求变更 | “对比原需求和本次变更，识别影响范围，只修订受影响的内容。” |
| 多格式交付 | “输出 Markdown 和 Word，确保两份文档内容一致。” |

## 了解更多

Doc Edit Assistant 可运行于支持 Skill 加载、文件访问和必要工具执行的 AI Agent 宿主中。模型与宿主相互独立：模型提供理解和推理能力，宿主负责加载 Skill、访问文件及执行导出任务。具体能力取决于宿主权限、模型配置和运行环境。

- **宿主与模型兼容**：适配 Codex、Claude Code、WorkBuddy、DeepSeek Harness、CodeBuddy Code、Huawei CodeArts Agent；可在具备相应工具能力的宿主中搭配不同模型使用。详见[宿主环境与模型兼容指南](references/host-runtime-compatibility.md)。
- **安装与更新**：各平台原生安装方式、目录、导入步骤及验证说明，见[安装指南](INSTALL.md)。

<details>
<summary>各宿主 Skill 安装目录速览</summary>

- Codex：`.agents/skills/doc-edit-assistant/` · 用户级：`~/.agents/skills/doc-edit-assistant/`
- Claude Code：`.claude/skills/doc-edit-assistant/` · 用户级：`~/.claude/skills/doc-edit-assistant/`
- DeepSeek Harness：`.dsh/skills/doc-edit-assistant/`
- CodeBuddy Code：`.codebuddy/skills/doc-edit-assistant/` · 用户级：`~/.codebuddy/skills/doc-edit-assistant/`
- Huawei CodeArts Agent：`.codeartsdoer/skills/doc-edit-assistant/` · Windows 用户级：`%USERPROFILE%/.codeartsdoer/skills/doc-edit-assistant/` · CLI 用户级：`~/.codeartsdoer/skills/doc-edit-assistant/`

完整安装步骤、作用范围和验证方式见[安装指南](INSTALL.md)。

</details>
- **完整执行规范**：[SKILL.md](SKILL.md)。
- **专业评分与模板路由**：[文档类型路由](references/document-type-routing.md)、[技术方案路由](references/technical-solution-routing.md)、[测试报告路由](references/test-report-routing.md)。
- **交付偏好确认**：[技术方案与测试报告交付偏好](references/document-delivery-preferences.md)。
- **文档风格规范**：[互联网企业通用文档风格](references/document-style-internet-general.md)。
- **格式与导出**：[输出格式规范](references/output-formats.md)、[统一导出器](scripts/export_prd.py)。
- **版本记录**：[CHANGELOG](CHANGELOG.md)。

---

<div align="center">

**Doc Edit Assistant v2.1.0**

当前版本：2.1.0

<sub>让 AI Agent 不只生成文档，更能理解文档、组织决策并交付可靠成果。</sub>

</div>
