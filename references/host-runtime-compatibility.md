# 宿主环境与国内模型兼容指南

> **安装说明入口：** 各宿主官方目录、元数据约束、快捷安装命令、项目/用户作用域及安装验证统一维护在 [INSTALL.md](../INSTALL.md)。本文件侧重运行时能力、权限和验收，不重复维护易失效的安装命令。

## 1. 适配原则：模型与宿主分离

本 Skill 的核心需求分析、三轮交互、模板路由和质量门禁与模型厂商无关。运行时由宿主（Agent Host）提供，模型只负责理解、推理和决定是否调用工具。

- **宿主能力**决定 Skill 是否能被发现、读取项目文件、调用脚本、安装依赖和保存交付文件。
- **模型能力**影响中文理解、长上下文、复杂推理、工具调用可靠性和多轮状态保持。
- **模型名称不等于宿主能力**。仅接入 DeepSeek API，不会自动获得本地文件系统、Shell 或 Python 执行权限。

因此，兼容性必须按“宿主 × 模型 × 权限 × 运行环境”记录，不能简单声明“支持某模型”。

## 2. WorkBuddy 适配（首个国内宿主）

WorkBuddy 官方支持上传本地 Skill 包，也提供技能市场的一键安装入口。上传/创建的技能默认保存在用户配置目录；仅当前项目使用的技能可放在工作目录下的项目 Skill 目录。官方导入和安全检查流程以 [WorkBuddy Skills 文档](https://www.workbuddy.ai/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills) 为准。

### 安装

1. 从 CI 产物中取得 prd-design-assistant-workbuddy.zip，或从源码根目录执行 `python scripts/package_workbuddy_skill.py --output dist/prd-design-assistant-workbuddy.zip`。
2. 打开 WorkBuddy 的 Skills/技能页面，选择 Add Skill → Upload Skill，选择 ZIP 技能包。
3. 在「已安装」中确认 PRD Design Assistant 已启用。
4. 新建会话，要求 WorkBuddy 说明已加载的 Skill 名称、版本和工作流程。
5. 将项目目录授权给 WorkBuddy；需要导出文件时，确认允许执行 Python / Bash 命令。

WorkBuddy 的技能启用状态与会话加载存在生命周期差异。安装、启用或更新 Skill 后，建议新建会话再验收，不要仅凭当前旧会话判断加载结果。

### 文件结构

ZIP 解压后的根目录必须是 prd-design-assistant/，并至少包含：

- SKILL.md
- references/*.md
- templates/*.md
- scripts/export_prd.py
- requirements-export.txt

不要只上传单独的 SKILL.md，否则引用规范、模板和导出脚本可能缺失。仓库提供 scripts/package_workbuddy_skill.py 生成标准包。

### 运行与导出

WorkBuddy 的 Skill 可包含 Python 脚本，并通过 Bash 工具执行。执行导出前，必须在已授权的项目目录中确认：

~~~bash
python --version
python -m pip show python-docx mistune beautifulsoup4 reportlab
~~~

如依赖缺失且当前环境允许安装，再执行：

~~~bash
python -m pip install -r requirements-export.txt
~~~

然后从唯一 Markdown 主稿生成文件：

~~~bash
python scripts/export_prd.py 需求主稿.md --style internet --formats docx,pdf,html --out-dir dist
~~~

注意：WorkBuddy 对 Connector CLI 的托管 Python runtime 规范，不应误认为自动适用于所有个人 Skill。个人 Skill 的实际 Python 解释器、目录授权、Shell 权限和依赖安装能力，以当前 WorkBuddy 版本及用户授权为准。若无法执行，交付 Markdown 并如实说明，不得伪称已生成文件。

### 权限与安全

- 只授权当前 PRD 项目目录，不要为了导出而授权整个用户目录或系统盘。
- 运行安装命令前说明依赖用途；不得执行与导出无关的系统配置修改。
- 不要求联网访问或第三方 API 才能完成基础 PRD 设计与本地导出。
- 对用户材料、需求文档和导出结果遵循宿主自身的数据权限与隐私规则。

## 3. DeepSeek Harness 适配

DeepSeek Harness 是 DeepSeek AI 的 Agent Harness/运行框架，不能与 DeepSeek 模型或 API 混为一谈。Harness 官方本地 Skill Provider 支持目录包 `<name>/SKILL.md`，Frontmatter 必须包含 `name` 和 `description`；当前 Skill 已具备这两个字段。官方扫描目录及快捷安装命令见 [INSTALL.md](../INSTALL.md)。

### 安装位置

按官方本地 Skill Provider 的项目级扫描规则，优先使用：

```text
.dsh/skills/prd-design-assistant/
├── SKILL.md
├── references/
├── templates/
└── scripts/
```

兼容安装位置为 `.agents/skills/prd-design-assistant/`。不要将 Skill 再嵌套一层目录；官方扫描器不递归发现任意深度的 `**/SKILL.md`。也可按用户级目录安装到 `~/.dsh/skills/prd-design-assistant/` 或 `~/.agents/skills/prd-design-assistant/`。

### 资源与脚本

- Skill 被发现只证明 Frontmatter 和目录入口可识别，不代表 references、templates 已自动全部加载。
- 需要引用资料时，使用 Harness 当前会话可用的文件读取工具，按 Skill 安装目录读取对应相对路径；不得假定宿主自动展开所有引用。
- 运行 `scripts/export_prd.py` 时，先确认工具执行所在的 host/workspace 与 Skill 文件所在位置一致，并使用实际可访问的脚本路径。
- 确认 Python、导出依赖、工作区读写权限和命令执行权限。Harness 的执行宿主可能与 UI/本地宿主不同，不能假定两者共享同一文件系统。
- 若 Skill Provider 未启用或未挂载，目录存在也不会自动产生 Skill 能力；需检查当前 Harness preset/composition 是否包含本地 Skill Provider。

### 验收

1. 通过 Harness 当前 Skill catalog/工具确认 `prd-design-assistant` 已被发现。
2. 要求模型读取并概述 `references/three-round-interaction.md`，确认引用资料可访问。
3. 使用统一三轮测试用例，检查轮次、决策状态和最终修订。
4. 在测试工作区运行导出器，验证 DOCX/PDF/HTML 实际产物。
5. 记录 Harness 版本、preset/provider 配置、模型 ID、执行 host、目录权限和产物证据。

## 4. CodeBuddy Code 适配

CodeBuddy Code 官方 Skills 文档支持标准 `SKILL.md` + YAML Frontmatter，并支持 `scripts/`、`references/`、`assets/` 等打包资源。官方定义的是原生目录发现机制；本项目的 Git clone 命令属于向该目录部署文件的快捷方式，不是 CodeBuddy 专属安装 CLI。项目级和用户级目录分别为：

- 项目级：`.codebuddy/skills/prd-design-assistant/`
- 用户级：`~/.codebuddy/skills/prd-design-assistant/`

### 安装与发现

1. 下载 `prd-design-assistant-codebuddy.zip` 并解压到项目级 `.codebuddy/skills/`，或安装到用户级目录。
2. 在 CodeBuddy Code 会话中运行 `/skills`，检查 PRD Design Assistant 是否出现在 Project skills 或 User skills。
3. 当前项目的 Frontmatter 已包含必需的 `name` 和 `description`；其他扩展字段用于 WorkBuddy 展示，CodeBuddy 的核心识别不依赖这些字段。
4. CodeBuddy 支持 `CODEBUDDY_SKILL_DIR` 变量，可用于定位当前 Skill 目录；当宿主需要显式定位脚本或参考资料时，优先使用该变量，避免依赖当前工作目录。

### 工具权限与导出

- Skill 的 `allowed-tools` 可用于限制工具白名单。导出流程需要读取用户输入、写入交付文件并执行 Python；请按组织安全策略显式授权所需的 Read/Write/Bash 能力。
- 不要为了运行导出器而默认开放无限制 Shell。结合 CodeBuddy 工具白名单和 Bash 沙箱，按最小权限原则配置。
- 执行前检查 `python --version` 和 `python -m pip show python-docx mistune beautifulsoup4 reportlab`。
- 仅在环境允许且用户授权时安装 `requirements-export.txt`；导出后检查实际文件存在、可打开、PDF 中文可检索且多格式内容一致。
- 项目级 Skill 优先于用户级同名 Skill；避免在两个目录放置不同版本的同名 Skill。

### 验收

1. 运行 `/skills` 确认 Skill 发现及来源。
2. 确认 references 可按需读取，模板与脚本路径指向本 Skill 目录。
3. 执行三轮需求设计测试，检查模型是否遵循三次反馈周期。
4. 授予测试目录读写与必要 Shell 权限，执行多格式导出。
5. 记录 CodeBuddy 版本、模型 ID、Skill commit、工具白名单、沙箱配置和产物证据。

## 5. 华为云 CodeArts Agent（码道）适配

CodeArts Agent 原生支持 Skill：Skill 是包含必需 `SKILL.md` 与可选 `scripts/`、`references/`、`assets/` 的目录包。Frontmatter 必须包含 `name` 和 `description`；`name` 需与目录名一致，且遵循平台字符/长度限制；`description` 不超过 1024 字符。IDE 支持本地项目级/个人级 Skill、ZIP 导入、技能市场和斜杠命令调用；官方也明确支持 `npx skills add ... -a codearts-agent` 快捷安装。完整命令见 [INSTALL.md](../INSTALL.md)。

### IDE 安装

- 项目级：`.codeartsdoer/skills/prd-design-assistant/`
- 个人级：`%USERPROFILE%/.codeartsdoer/skills/prd-design-assistant/`

安装步骤：

1. 从 GitHub Actions 的 `prd-document-export-artifacts` 下载 `prd-design-assistant-codearts-agent.zip`。
2. 打开 CodeArts Agent IDE，进入「设置 → 技能与规则 → 全部已安装」。
3. 在「项目级」或「个人级」页签中，使用技能菜单的「导入」，选择 ZIP 包。
4. 完成安全检测并添加；在技能列表中确认 PRD Design Assistant 已安装且启用。
5. 在聊天框中使用 `/prd-design-assistant` 选择技能，或明确要求“使用 PRD Design Assistant”；确认响应识别出 Skill 版本 1.9.0。

CodeArts Agent 官方文档说明每次仅支持上传一个 ZIP，包内可包含一个或多个 Skill 文件夹，ZIP 总大小不得超过 5 MB。当前打包器仅打包一个 Skill，并在 CI 中检查包大小限制。

### CLI 安装

CodeArts CLI 的目录规则：

- 项目级：`.codeartsdoer/skills/prd-design-assistant/`
- 个人级：`~/.codeartsdoer/skills/prd-design-assistant/`

可在 CLI 中按当前版本支持的 Skill 发现机制安装目录包；如果使用官方 `npx skills` 安装器，应按 CodeArts Agent 官方 IDE 文档使用 `-a codearts-agent` 适配器并选择 Project 或 Global 作用域。不要把 IDE 的 `%USERPROFILE%` 路径写成 CLI 的跨平台通用路径。

### 脚本执行和文件导出

- CodeArts Agent 的工具集包括文件阅读、编辑和终端等能力；自定义 Agent 可关联 Skill 与工具集。是否可调用终端、访问工作区或安装依赖，仍由当前 Agent 配置和安全策略决定。
- 优先在项目工作区执行导出器，确认终端当前目录、Skill 目录与 PRD 主稿的真实路径；不要假设 IDE、CLI、云端 Agent 的文件系统共享。
- 执行前检查 `python --version` 和 `python -m pip show python-docx mistune beautifulsoup4 reportlab`。
- 仅在用户授权且当前安全策略允许时安装 `requirements-export.txt`；导出后检查文件存在、可打开、PDF 中文可检索以及多格式内容一致。
- CodeArts Agent 支持手动审批、AI 自动审批、完全访问等安全策略配置；本 Skill 不要求开启完全访问。优先按最小权限授权测试工作区的读写与必要终端命令。
- 如果终端工具不可用，仍可完成文本需求设计，但不得声称已生成 DOCX/PDF/HTML 文件。

### 验收

1. IDE 导入 ZIP 后，在「技能与规则」中确认项目级或个人级安装状态为已启用。
2. 使用 `/prd-design-assistant` 调用并核对版本、核心流程和三轮协议。
3. 要求读取 `references/three-round-interaction.md`，确认 Skill 资源按需可访问。
4. 按 RT-02 执行三轮需求设计，检查第三轮反馈后直接修订，不增加第四轮。
5. 授权测试目录读写和必要终端权限，按 RT-03 至 RT-06 执行 DOCX/PDF/HTML 导出与回读校验。
6. 记录 CodeArts Agent 版本（IDE/CLI）、模型 ID、Skill commit、项目/个人作用域、安全策略、终端/Python 权限和产物证据。

## 6. 国内模型适配

WorkBuddy 是宿主，DeepSeek、混元、GLM、Kimi、MiniMax 等是可选模型。WorkBuddy 的模型配置与可用模型会随客户端版本、套餐、企业管理员策略和区域变化，也可能支持自定义模型；不要将仓库中的模型名称清单视为实时可用列表，具体以客户端实际展示为准。

模型选择建议（不是能力保证）：

| 任务 | 建议选择 | 重点验收 |
|---|---|---|
| 复杂需求分析、冲突识别、跨轮状态保持 | 当前可用的高推理模型 | 不臆造规则，准确吸收三轮反馈 |
| 常规 PRD、短需求和局部变更 | 当前可用的快速推理模型 | 不省略关键问题与质量门禁 |
| 原型、截图和图表辅助理解 | 当前明确带视觉能力的模型 | 识别结果必须与文字证据区分 |
| 长文档、多文件输入 | 当前上下文窗口足够的模型 | 不遗漏来源、不把摘要当正文 |

对多步骤需求设计，优先在 WorkBuddy 选择「均衡」或「极致」模式，并按模型实际支持情况调整思考强度；「快速」模式仅建议用于简单、明确的任务。模型能力必须通过本仓库的相同测试输入实测，不以模型宣传标签代替验收。尤其需要测试：三轮轮次状态、事实状态（CONFIRMED / UNKNOWN / CONFLICT / PROPOSED）、问题影响分析、第三轮直接修订、工具调用和真实文件产物。

### WorkBuddy 自定义模型与数据边界

WorkBuddy 官方支持通过模型配置界面添加、编辑和删除自定义模型。配置中的 API Key 保存在本地模型配置文件；使用自定义模型时，对话输入会被转发给所配置的第三方模型，数据处理规则由对应模型服务商决定。接入前应核对服务协议、隐私政策、数据驻留要求和费用；不要把敏感需求材料发送到未经组织批准的模型服务。自定义模型还应确认工具调用、图片输入和推理模式等能力标记与真实服务相符。

### DeepSeek 的两种使用方式

1. **在 WorkBuddy 中选择 DeepSeek 模型**：WorkBuddy 仍负责 Skill 加载、文件访问和工具执行；DeepSeek 模型负责推理。需要同时验证模型调用工具的能力和 WorkBuddy 实际授权。
2. **通过 DeepSeek API 接入其他 Agent Host**：DeepSeek API 支持 Tool Calls，但 API 本身不提供本地文件访问、Shell、Python 运行时或 Skill 生命周期管理。必须由外层 Agent Host 实现工具注册、工具执行、结果回传和文件权限。

不要将“模型支持 Tool Calls”误写成“模型可以直接执行本地脚本”。

## 7. 通用宿主能力检查表

每个新宿主都按以下项目验收：

| 能力 | 最低要求 | 不具备时的处理 |
|---|---|---|
| Skill 发现与加载 | 能加载完整 Skill 包和 Frontmatter | 不得宣称已启用 |
| 引用资料读取 | 能读取 references/ 和 templates/ | 只执行已加载部分并披露缺失 |
| 项目文件读取 | 能读取用户指定的 Markdown / 附件正文 | 无法读取时按来源门禁处理 |
| Shell / Python | 能执行仓库导出器 | 交付 Markdown，不伪造 DOCX/PDF/HTML |
| 依赖安装 | 能安装或复用导出依赖 | 不擅自修改系统环境；说明阻碍 |
| 文件写入 | 能在授权目录创建并读取回验产物 | 不报告未验证的文件 |
| 多轮会话状态 | 能维持三轮反馈和决策台账 | 每轮显式复述状态；丢失时暂停并校准 |
| 工具调用 | 模型与宿主能完成工具调用闭环 | 仅提供命令建议，不声称已执行 |

## 8. 其他国内 Agent 宿主

新增宿主前，先确认它支持哪一种机制：

- **原生 Skill**：按其 Skill 文件结构和元数据要求打包，不改动核心需求设计规则。
- **项目规则 / Agent Rules**：将 SKILL.md 作为主指令，并确保引用资料可被加载；不要将整个参考资料拼接到提示词导致上下文膨胀。
- **MCP**：仅用于宿主需要连接外部服务或工具时；本 Skill 的本地文档导出不需要为了“适配”而额外建设 MCP Server。
- **纯模型 API**：必须在外层补齐 Agent 编排、文件系统、命令执行和工具回传能力，否则只能提供文本需求设计，不能宣称具备完整文件交付能力。

所有新增宿主都必须通过 tests/runtime/README.md 的统一用例，并记录宿主版本、模型标识、权限、Skill commit 和产物证据。

## 9. 官方参考

- WorkBuddy 技能基础结构与脚本规范：https://open.workbuddy.cn/docs/skill
- WorkBuddy 技能安装与管理：https://www.workbuddy.ai/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills
- WorkBuddy 模型配置、内置/自定义模型及数据流向：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Model
- WorkBuddy 连接器与 CLI runtime（仅适用于对应 Connector 场景）：https://open.workbuddy.cn/docs/connector
- DeepSeek Harness Skill Filesystem：https://github.com/deepseek-ai/deepseek-harness/tree/master/packages/skill/skill-filesystem
- DeepSeek Harness Skills 子系统与本地发现目录：https://deepseek-harness.github.io/deepseek-harness/reference/subsystems/skills
- CodeBuddy Code Skills：https://www.codebuddy.ai/docs/zh/cli/skills
- CodeBuddy IDE Skills：https://www.codebuddy.ai/docs/ide/Features/Skills
- 华为云 CodeArts Agent IDE Skills：https://support.huaweicloud.com/usermanual-codeartsagent/codeartsagent_ug_0024.html
- 华为云 CodeArts Agent 桌面端/网页端 Skills：https://support.huaweicloud.com/usermanual-codeartsdesktop/desktop_0014.html
- 华为云 CodeArts CLI Skills：https://support.huaweicloud.com/usermanual-cli/codeartsagent_cli_0019.html
- DeepSeek Tool Calls：https://api-docs.deepseek.com/zh-cn/guides/tool_calls/
