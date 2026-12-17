<div align="center">

  <h1>Doc Edit Assistant</h1>
  <h3>From Source Material to Clear, Reliable Documents</h3>
  <p><strong>面向 AI Agent 的专业文档设计、编辑与评审 Skill</strong></p>
  <p>覆盖需求文档、技术方案和测试报告。</p>

  <p>
    <img src="https://img.shields.io/badge/Skill-v2.1.0-2563EB" alt="Skill version 2.1.0">
    <img src="https://img.shields.io/badge/Agent-Codex%20%7C%20Claude%20Code%20%7C%20WorkBuddy%20%7C%20DeepSeek%20Harness%20%7C%20CodeBuddy%20%7C%20CodeArts%20Agent-475569" alt="Codex, Claude Code, WorkBuddy, DeepSeek Harness, CodeBuddy, and CodeArts Agent">
    <img src="https://img.shields.io/badge/Output-Markdown%20%7C%20Feishu%20%7C%20Word%20%7C%20PDF%20%7C%20HTML-0F766E" alt="Markdown, Feishu, Word, PDF and HTML output">
  </p>
</div>

<p align="center">
  贯通<strong>材料识别、内容分析、问题澄清、文档设计与质量校验</strong>，支持专业文档规范交付。
</p>

---

## 能做什么

<table>
  <tr>
    <td width="50%">🔎 <strong>多类型文档分析</strong><br><sub>识别需求文档、技术方案和测试报告，按领域提取目标、范围、架构、执行结果与风险</sub></td>
    <td width="50%">🧭 <strong>类型与规模双路由</strong><br><sub>先识别文档类型，再按专业维度评估 L0–L3，自动选择对应模板</sub></td>
  </tr>
  <tr>
    <td>💬 <strong>三轮文档共创</strong><br><sub>理解与问题识别、澄清与关键决策、草案与最终确认；按任务需要轻量推进</sub></td>
    <td>📝 <strong>专业文档生成</strong><br><sub>三类文档各有 L0–L3 模板，可将同一份主稿导出为 Word、PDF、HTML</sub></td>
  </tr>
  <tr>
    <td>🔗 <strong>关联与可追溯</strong><br><sub>检查功能依赖、业务衔接、数据/状态关系，以及需求到验收的对应关系</sub></td>
    <td>☑ <strong>质量评审与交付</strong><br><sub>校验准确性、完整性、清晰度、逻辑一致性、排版和可验收性</sub></td>
  </tr>
</table>

也支持现有文档评审、内容重组、需求变更影响分析、局部修订，以及从同一份 Markdown 主稿生成多种格式。

## 工作流程

围绕文档目标组织处理过程：先识别任务与材料，再按文档类型开展专业分析，通过必要的用户反馈收敛内容，最终完成质量检查与规范交付。三轮反馈嵌入流程，不替代专业分析和质量门禁。

<p align="center">
  <img src="assets/prd-workflow.svg" width="92%" alt="Doc Edit Assistant 完整工作流程图">
</p>

1. **输入识别：** 判断任务意图、目标文档类型和处理范围，区分新建、评审、修改、变更及格式转换等任务。
2. **材料读取与来源校验：** 读取用户指定的文件和资料，确认正文可用性；记录来源，不能以文件名、链接标题或摘要代替正文。
3. **首步偏好确认（适用任务）：** 技术方案和测试报告的新建/设计任务，在正式分析前确认文档风格、输出格式、阅读对象和表达详略；需求文档沿用原有流程。已明确的偏好不重复询问。
4. **内容分析与问题识别：** 按来源提取事实，区分 CONFIRMED、UNKNOWN、CONFLICT、PROPOSED 和 OUT_OF_SCOPE，识别信息缺口、冲突与风险；同时盘点原文链接、图片、图表和附件等非文字素材。
5. **专业评估与智能路由：** 按需求文档、技术方案或测试报告分别执行专业分析，独立评估复杂度、风险及所需调研深度，匹配对应 L0–L3 模板。
6. **反馈与决策收敛：** 设计任务默认通过三轮反馈完成理解、澄清和草案确认；问题按影响排序，无需确认时不制造问题。纯评审、局部润色和格式转换不强制走满三轮。
7. **文档生成：** 按选定模板和最小充分原则形成完整文档主稿，保留必要事实依据、关键决策及真实未决事项；原文映射和编号调整等过程信息仅内部留存。
8. **质量门禁与修复复核：** 执行对应文档类型的专业检查，修复发现的问题并重新验证；真实未决事项集中到待确认事项章节，不输出过程说明，不以格式完整代替质量通过。
9. **规范交付：** 按确认的格式输出；多格式文件从同一主稿生成，并核对导出结果及内容一致性。实际导出能力取决于宿主工具和权限。

**流程适配：** 偏好确认仅适用于规定的技术方案和测试报告设计任务；用户明确授权直接出稿时按授权简化并说明限制。三轮反馈是设计任务的交互检查点，贯穿分析、决策和草案阶段，不是额外叠加的独立流程。

<details>
<summary>查看三轮反馈的具体目标</summary>

| 轮次 | 目标 | 阶段产物 |
|---|---|---|
| **第一轮：理解与识别** | 对齐理解，识别问题、缺口、冲突和风险 | 问题清单与待确认事项 |
| **第二轮：澄清与决策** | 补充关键信息，收敛范围、流程、规则或方案 | 澄清结果与关键决策 |
| **第三轮：草案与确认** | 展示完整文档草案，吸收最后修改意见 | 修订后的文档与质量结论 |

偏好确认不计入三轮专业反馈周期，也不额外增加默认第四轮。用户明确授权直接出稿时，可按授权处理，并说明尚未确认的事项。

</details>

## 模板体系：三类文档与 12 个规模模板

项目提供 **3 类文档 × 4 个复杂度级别，共 12 个专业模板**。从 L0 到 L3 由轻量到完整递进；每类文档独立评估复杂度，风险升级会增加必要分析和验证，不会机械扩大文档篇幅。

<table>
  <thead>
    <tr>
      <th width="15%">文档类型</th>
      <th width="21%">L0 · 微小</th>
      <th width="21%">L1 · 小型</th>
      <th width="21%">L2 · 标准</th>
      <th width="22%">L3 · 复杂</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>需求文档</strong></td>
      <td><a href="templates/micro-change.md">微小变更</a><br><sub>文案、单字段调整</sub></td>
      <td><a href="templates/small-feature.md">小型需求</a><br><sub>单一功能、小范围规则</sub></td>
      <td><a href="templates/standard-requirement.md">标准需求</a><br><sub>多场景、多规则</sub></td>
      <td><a href="templates/complex-initiative.md">复杂项目</a><br><sub>多模块、多系统</sub></td>
    </tr>
    <tr>
      <td><strong>技术方案</strong></td>
      <td><a href="templates/technical-solution/L0-technical-change.md">技术变更</a><br><sub>局部、低风险调整</sub></td>
      <td><a href="templates/technical-solution/L1-lightweight-solution.md">轻量方案</a><br><sub>单模块、有限依赖</sub></td>
      <td><a href="templates/technical-solution/L2-standard-solution.md">标准方案</a><br><sub>多模块、接口与关键决策</sub></td>
      <td><a href="templates/technical-solution/L3-architecture-design.md">架构设计</a><br><sub>跨系统、重大技术改造</sub></td>
    </tr>
    <tr>
      <td><strong>测试报告</strong></td>
      <td><a href="templates/test-report/L0-test-record.md">测试记录</a><br><sub>单点验证、执行记录</sub></td>
      <td><a href="templates/test-report/L1-brief-report.md">简版报告</a><br><sub>单一功能、有限范围</sub></td>
      <td><a href="templates/test-report/L2-standard-report.md">标准报告</a><br><sub>多场景、常规版本测试</sub></td>
      <td><a href="templates/test-report/L3-comprehensive-report.md">综合报告</a><br><sub>跨系统、综合质量评估</sub></td>
    </tr>
  </tbody>
</table>

## 核心特点

| 能力 | 带来的价值 |
|---|---|
| **智能决策** | 文档类型决定专业规范，复杂度决定模板规模，调研深度决定补充信息的范围；三者分开判断。 |
| **风险驱动分析** | 资金、计费、权限、安全、核心状态、数据一致性等高风险事项触发必要升级，不以增加篇幅代替风险控制。 |
| **以输入为事实边界** | 只依据用户输入、已读取材料和明确确认的信息；不补造业务规则、技术事实、执行数据或质量结论。 |
| **事实可追溯** | 区分来源事实、用户确认内容、待确认信息和建议方案；未知保留 UNKNOWN，冲突保留 CONFLICT，建议标记 PROPOSED。 |
| **最小充分表达** | 页面路径按改动范围定位；字段、权限、流程和验收按需展开，避免重复描述和模板堆砌。 |
| **质量门禁** | 检查准确性、完整性、歧义、逻辑一致性、排版和功能关联，发现问题先修复再复核。 |

## 如何使用

安装 Skill 后，直接向 AI Agent 描述任务并提供相关材料即可，无需记忆专用命令。

| 想完成的任务 | 可以这样提出 |
|---|---|
| 设计需求文档 | 根据这段业务描述梳理问题，经过需求澄清后形成需求文档。 |
| 设计技术方案 | 基于已确认需求和现有技术资料，分析风险并形成技术方案。 |
| 生成测试报告 | 根据本次版本的测试执行记录和缺陷数据，核对统计口径并生成测试报告。 |
| 评审已有文档 | 检查这份文档的完整性、逻辑、风险和待确认事项，并给出修订建议。 |
| 分析需求变更 | 对比原需求和本次变更，识别影响范围，只修订受影响的内容。 |
| 多格式交付 | 输出 Markdown 和 Word，确保两份文档内容一致。 |

## 了解更多

Doc Edit Assistant 可运行于支持 Skill 加载、文件访问和必要工具执行的 AI Agent 宿主中。模型负责理解与推理，宿主负责加载 Skill、访问文件及执行导出任务；具体能力取决于宿主权限、模型配置和运行环境。

- **宿主与模型兼容：** 适配 Codex、Claude Code、WorkBuddy、DeepSeek Harness、CodeBuddy Code、Huawei CodeArts Agent。详见[宿主环境与模型兼容指南](references/host-runtime-compatibility.md)。
- **安装与更新：** 各平台原生安装方式、目录、导入步骤及验证说明，见[安装指南](INSTALL.md)。

<details>
<summary>宿主安装目录速览</summary>

| 宿主 | 项目级目录 | 用户级目录 |
|---|---|---|
| Codex | `.agents/skills/doc-edit-assistant/` | `~/.agents/skills/doc-edit-assistant/` |
| Claude Code | `.claude/skills/doc-edit-assistant/` | `~/.claude/skills/doc-edit-assistant/` |
| DeepSeek Harness | `.dsh/skills/doc-edit-assistant/` | `~/.dsh/skills/doc-edit-assistant/` 或 `~/.agents/skills/doc-edit-assistant/` |
| CodeBuddy Code | `.codebuddy/skills/doc-edit-assistant/` | `~/.codebuddy/skills/doc-edit-assistant/` |
| Huawei CodeArts Agent | `.codeartsdoer/skills/doc-edit-assistant/` | `%USERPROFILE%/.codeartsdoer/skills/doc-edit-assistant/` 或 `~/.codeartsdoer/skills/doc-edit-assistant/` |

完整安装步骤、目录作用域和验证方式见[安装指南](INSTALL.md)。

</details>

- **完整执行规范：** [SKILL.md](SKILL.md)。
- **专业评分与模板路由：** [文档类型路由](references/document-type-routing.md)、[技术方案路由](references/technical-solution-routing.md)、[测试报告路由](references/test-report-routing.md)。
- **交付偏好确认：** [技术方案与测试报告交付偏好](references/document-delivery-preferences.md)。
- **文档风格规范：** [互联网企业通用文档风格](references/document-style-internet-general.md)。
- **信息缺口与澄清门禁：** [信息缺口识别与澄清触发规范](references/information-gap-and-clarification.md)，区分未提及、无差异与真实未知，避免制造确认问题。
- **非文字素材保留：** [原文非文字素材保留规范](references/non-text-assets-preservation.md)，保留链接、图片、图表、流程图、附件等素材，并允许按需求调整位置。
- **最终稿交付规范：** [最终文档输出规则](references/final-document-output.md)，统一清理过程说明、模板注释和冗余旁注。
- **格式与导出：** [输出格式规范](references/output-formats.md)、[统一导出器](scripts/export_prd.py)。
- **版本记录：** [CHANGELOG](CHANGELOG.md)。

---

<div align="center">

**Doc Edit Assistant v2.1.0**

当前版本：2.1.0

<sub>让 AI Agent 不只生成文档，更能理解文档、组织决策并交付可靠成果。</sub>

</div>
