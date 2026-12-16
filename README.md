<div align="center">

  <h1>PRD Design Assistant</h1>
  <h3>From Ideas to Clear Product Requirements</h3>
  <p><strong>面向 AI Agent 的智能产品需求设计 Skill</strong></p>
  <p>将需求描述、调研资料和现有文档转化为清晰、适量、可确认、可验收的产品需求文档。</p>

  <p>
    <img src="https://img.shields.io/badge/Skill-v1.9.0-2563EB" alt="Skill version 1.9.0">
    <img src="https://img.shields.io/badge/Agent-Codex%20%7C%20Claude%20Code%20%7C%20WorkBuddy%20%7C%20DeepSeek%20Harness%20%7C%20CodeBuddy%20%7C%20CodeArts%20Agent-475569" alt="Codex, Claude Code, WorkBuddy, DeepSeek Harness, CodeBuddy, and CodeArts Agent">
    <img src="https://img.shields.io/badge/Output-Markdown%20%7C%20Feishu%20%7C%20Word%20%7C%20PDF%20%7C%20HTML-0F766E" alt="Markdown, Feishu, Word, PDF and HTML output">
  </p>
</div>

<p align="center">
  不只是整理需求：从<strong>材料识别 → 需求分析 → 智能决策 → 三轮共创 → 质量门禁 → 文档交付</strong>，形成完整的需求设计流程。
</p>

---

## 能做什么

<table>
  <tr>
    <td width="50%">🔎 <strong>需求识别与分析</strong><br><sub>读取需求描述、草稿、会议纪要和调研资料，提取目标、范围、角色、流程、规则与风险</sub></td>
    <td width="50%">🧭 <strong>智能分级与路由</strong><br><sub>独立判断需求复杂度和调研深度，选择匹配的文档结构</sub></td>
  </tr>
  <tr>
    <td>💬 <strong>三轮需求共创</strong><br><sub>先识别问题，再澄清方案，最后确认完整草案；吸收反馈后直接修订交付</sub></td>
    <td>📝 <strong>按需生成 PRD</strong><br><sub>从内置模板中选择并裁剪，并可将同一份主稿导出为 Word、PDF、HTML</sub></td>
  </tr>
  <tr>
    <td>🔗 <strong>关联与可追溯</strong><br><sub>检查功能之间的依赖、业务衔接、数据/状态关系，以及需求到验收的对应关系</sub></td>
    <td>☑ <strong>质量评审与交付</strong><br><sub>校验准确性、完整性、清晰度、逻辑一致性、排版和可验收性</sub></td>
  </tr>
</table>

## 核心特点

| 能力 | 带来的价值 |
|---|---|
| **小需求小文档，大需求充分分析** | 根据业务复杂度选择 L0–L3 模板，不因材料多、文档长或参与人多而扩大需求规模。 |
| **复杂度与调研深度分开决策** | 复杂度决定文档结构，调研深度决定补充信息的范围；高风险优先补足关键规则，不机械扩写。 |
| **三轮反馈嵌入主流程** | 理解与问题识别、澄清与方案决策、草案与最终确认；第三轮反馈后直接修订，不追加默认第四轮。 |
| **事实优先，保留不确定性** | 对已确认、未知、冲突和建议分别标记，不把推断写成事实，不替用户做关键业务决策。 |
| **最小充分表达** | 页面路径按改动范围定位；字段、权限、流程和验收按需展开，避免重复描述和模板堆砌。 |
| **交付前质量门禁** | 检查错别字、冗余、描述歧义、逻辑一致性、排版可读性和功能关联，发现问题先修复再复核。 |

## 工作流程

从需求材料到 PRD 交付，三轮反馈是需求共创检查点，嵌入原有分析与质量流程，不替代复杂度判断、模板路由和交付门禁。

<p align="center">
  <img src="assets/prd-workflow.svg" width="85%" alt="PRD Design Assistant 工作流程图">
</p>

- **输入识别：** 支持已有需求文档评审、需求变更、调研资料整理、草稿完善和口头需求梳理。依赖指定文档时，必须先成功读取正文。
- **问题先行：** 集中呈现问题、缺口、冲突和风险，说明原因、影响及需要用户决策的事项，不擅自补全关键需求。
- **按需推进：** 简单需求保持轻量；复杂需求围绕关键规则、角色、流程、数据、依赖和异常展开。
- **修复再交付：** 对最终文档进行内容与表达校验，修复发现的问题并复核；未解决事项明确标记和说明影响。

## 智能决策

需求复杂度与调研深度是两个独立维度：**复杂度决定文档结构，调研深度决定需要补充多少信息。**

### 需求复杂度

依据范围与功能、用户与角色、流程与状态、规则与数据、依赖与协作、业务风险六个维度评估。

| 级别 | 分数 | 典型情况 | 默认模板 |
|---|---:|---|---|
| **L0 微小** | 0–2 | 文案、单字段或低风险局部调整 | [微小变更](templates/micro-change.md) |
| **L1 小型** | 3–5 | 单一功能、小范围规则调整 | [小型需求](templates/small-feature.md) |
| **L2 中型** | 6–8 | 多场景、多规则或跨模块影响 | [标准需求](templates/standard-requirement.md) |
| **L3 大型** | 9–12 | 多模块/系统、复杂流程或广泛影响 | [复杂项目](templates/complex-initiative.md) |

资金、计费、结算、关键库存结果、权限隐私、安全合规、核心状态、不可逆操作和数据一致性等高风险事项会触发风险升级。未知维度标记 U，不按 0 分计算；风险升级意味着补足关键分析和验收，不代表必须扩大文档篇幅。

### 调研深度

| 深度 | 适用情况 | 调研范围 |
|---|---|---|
| **R0 轻量核对** | 目标明确、材料充分、风险低 | 核对目标、变更点、影响对象和验收 |
| **R1 定向补充** | 存在关键缺口或歧义 | 只补充影响需求结论的信息 |
| **R2 跨域调研** | 多模块/系统、高风险或关键依赖 | 分析上下游、权限、状态、异常和来源冲突 |

L0/L1 也可能需要 R1/R2，但不会因此自动使用大型模板。材料篇幅、文件数量和参与人数不直接决定复杂度或调研深度。

## 三轮需求共创

| 轮次 | 目标 | 主要产物 |
|---|---|---|
| **第一轮：理解与识别** | 对齐当前理解，识别问题、缺口、冲突和风险 | 问题清单、影响说明、待决策事项 |
| **第二轮：澄清与决策** | 补充关键信息，收敛范围、流程、规则和方案 | 澄清结果、关键方案及影响 |
| **第三轮：草案与确认** | 展示完整需求草案，吸收最终修改意见 | 修订后的正式文档与质量结论 |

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

**统一导出方式：** 将 PRD 保存为 Markdown 主稿后，安装导出依赖并执行 `python scripts/export_prd.py 需求主稿.md --style internet --formats docx,pdf,html --out-dir dist`。公文风格使用 `--style government`。原有两套 Word 模板脚本仍用于生成空白/示例模板。飞书云文档在线写入仍依赖连接器、授权和文档权限。

所有模板统一保留三个必备章节：**需求背景、需求目标、功能清单**。功能清单用于概览，具体规则和验收以对应功能的详细描述为准；其他章节按本次需求裁剪。

## 怎么使用

**不需要记命令或手动走流程。** 安装 Skill 后，把需求材料交给 AI Agent，直接描述希望完成的任务即可。

| 任务 | 示例指令 |
|---|---|
| 从需求描述形成 PRD | 「根据这段需求描述梳理问题，经过需求澄清后形成需求文档。」 |
| 整理调研资料 | 「读取会议纪要和调研资料，提取事实、冲突和待确认事项。」 |
| 评审现有 PRD | 「评审这份需求文档，检查范围、角色、规则、流程、验收和冗余。」 |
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
    <td>需求理解、分析、分级、调研决策和 PRD 编写</td>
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
    <td>不替代技术方案设计、代码实现或真实系统验证</td>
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

## 安装

### Codex / Claude Code

两个平台共用同一份 Skill，不需要维护不同版本。

| 平台 | 项目级安装目录 | 个人级安装目录 |
|---|---|---|
| Codex | `.agents/skills/prd-design-assistant/` | `~/.agents/skills/prd-design-assistant/` |
| Claude Code | `.claude/skills/prd-design-assistant/` | `~/.claude/skills/prd-design-assistant/` |

将仓库完整克隆或复制到对应目录，保留 `SKILL.md`、`references/`、`templates/` 和 `scripts/` 等目录结构，然后重新加载或启动会话即可调用。

### WorkBuddy

1. 下载 CI 产物中的 `prd-design-assistant-workbuddy.zip`，或在仓库根目录执行 `python scripts/package_workbuddy_skill.py` 生成。
2. 在 WorkBuddy 中进入「专家 → 技能 → 添加技能 → 上传技能」，选择 ZIP 包。
3. 在「已安装」中启用 PRD Design Assistant，并新建会话验证 Skill 加载。
4. 将本次 PRD 项目目录授权给 WorkBuddy；需要导出文件时，确认 Bash/Python 执行权限和依赖可用。

WorkBuddy 版 ZIP 保留 Skill 所需的主指令、参考资料、模板、导出脚本和依赖清单，不包含仓库测试、CI 配置和 Git 元数据。详细说明见 [WorkBuddy 兼容指南](references/host-runtime-compatibility.md)。

### DeepSeek Harness

1. 下载 CI 产物中的 `prd-design-assistant-deepseek-harness.zip`，解压到项目的 `.dsh/skills/`，确保最终路径为 `.dsh/skills/prd-design-assistant/SKILL.md`。
2. 也可使用兼容目录 `.agents/skills/`；DeepSeek Harness 官方本地 Skill Provider 同时扫描这两个项目级目录。
3. 确认 Skill 被发现后，检查 Harness 当前执行宿主是否能读取 references、访问项目文件并执行 Python/Shell。

### CodeBuddy Code

1. 下载 CI 产物中的 `prd-design-assistant-codebuddy.zip`，解压到项目的 `.codebuddy/skills/`，确保最终路径为 `.codebuddy/skills/prd-design-assistant/SKILL.md`。
2. 个人级安装可解压到 `~/.codebuddy/skills/prd-design-assistant/`。
3. 在 CodeBuddy Code 中执行 `/skills` 检查 Skill 是否发现；确认 `Read`、`Write`、`Bash` 等所需工具在权限策略中可用，并检查 Bash 沙箱与 Python 依赖。

### Huawei CodeArts Agent

1. 从 CI artifact 获取 `prd-design-assistant-codearts-agent.zip`。
2. 在 CodeArts Agent IDE 中打开「设置 → 技能与规则 → 全部已安装」，选择「项目级」或「个人级」，通过「导入」上传 ZIP 并完成安全检测。
3. 在技能列表确认已启用，通过 `/prd-design-assistant` 调用。
4. IDE 项目级目录为 `.codeartsdoer/skills/prd-design-assistant/`，个人级目录为 `%USERPROFILE%/.codeartsdoer/skills/prd-design-assistant/`。CodeArts CLI 对应目录为 `.codeartsdoer/skills/prd-design-assistant/` 和 `~/.codeartsdoer/skills/prd-design-assistant/`。
5. 官方 IDE ZIP 导入限制为 5 MB；打包器会检查压缩包大小。导出前检查终端/Python权限和依赖。

### 导出依赖

需要生成 Word/PDF/HTML 时，在宿主可执行的 Python 环境中安装 `requirements-export.txt`。WorkBuddy 个人 Skill 的 Python 环境与 Connector CLI 的托管 runtime 不是同一概念，具体以当前宿主权限和环境为准。

**运行说明：** Skill 的文件读写、联网及外部文档连接能力，取决于宿主平台提供的工具、权限和会话配置。仓库静态检查通过不等于已完成所有平台的真实运行时验证。

## 项目资源

如果希望了解或扩展 Skill，可从以下入口开始：

- [SKILL.md](SKILL.md)：执行入口，包含完整工作流程、决策规则和行为约束。
- [需求模板](templates/)：L0–L3 不同复杂度的需求文档模板。
- [设计规范](references/)：需求分析、交互、流程、质量评审和输出规范。
- [评测用例](tests/)：用于检查分级路由、需求交互和文档质量的回归案例。
- [统一导出器](scripts/export_prd.py)：从同一份 Markdown 主稿生成 Word、PDF 和 HTML。
- [平台运行验收](tests/runtime/README.md)：Codex、Claude Code、WorkBuddy、DeepSeek Harness、CodeBuddy、CodeArts Agent 及模型组合的统一真实交互验收标准。
- [WorkBuddy 打包器](scripts/package_workbuddy_skill.py)：生成可上传的 WorkBuddy 专用 Skill ZIP。
- [DeepSeek Harness 打包器](scripts/package_deepseek_harness_skill.py)：生成可安装到 `.dsh/skills/` 的 Skill ZIP。
- [CodeBuddy 打包器](scripts/package_codebuddy_skill.py)：生成可安装到 `.codebuddy/skills/` 的 Skill ZIP。
- [CodeArts Agent 打包器](scripts/package_codearts_agent_skill.py)：生成可导入 CodeArts Agent IDE 的 Skill ZIP（自动检查 5 MB 限制）。
- [CHANGELOG.md](CHANGELOG.md)：版本更新与变更记录。

## 项目结构

```text
.
├── SKILL.md                         # Skill 执行入口
├── README.md                        # 项目说明
├── CHANGELOG.md                     # 版本记录
├── references/                      # 需求设计与质量规范
├── templates/                       # L0–L3 需求模板
├── tests/                            # 回归案例与评测基准
├── examples/                         # 示例材料
├── scripts/                          # 文档导出、模板生成与校验脚本
├── requirements-export.txt           # DOCX/PDF/HTML 导出依赖
└── .github/workflows/                # CI 自动检查
```

---

**当前版本：1.9.0** · 详细执行规则以 [SKILL.md](SKILL.md) 为准。
