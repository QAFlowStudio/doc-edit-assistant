# 宿主环境与国内模型兼容指南

## 1. 适配原则：模型与宿主分离

本 Skill 的核心需求分析、三轮交互、模板路由和质量门禁与模型厂商无关。运行时由宿主（Agent Host）提供，模型只负责理解、推理和决定是否调用工具。

- **宿主能力**决定 Skill 是否能被发现、读取项目文件、调用脚本、安装依赖和保存交付文件。
- **模型能力**影响中文理解、长上下文、复杂推理、工具调用可靠性和多轮状态保持。
- **模型名称不等于宿主能力**。仅接入 DeepSeek API，不会自动获得本地文件系统、Shell 或 Python 执行权限。

因此，兼容性必须按“宿主 × 模型 × 权限 × 运行环境”记录，不能简单声明“支持某模型”。

## 2. WorkBuddy 适配（首个国内宿主）

WorkBuddy 官方 Skill 规范支持 Markdown + YAML Frontmatter，并允许 Skill 包包含 references/、scripts/ 和 templates/。Skill 中可通过 @references/xxx.md 引用补充资料，脚本通过 Bash 工具执行。

### 安装

1. 在仓库 Releases / CI 产物中取得 prd-design-assistant-workbuddy.zip，或从源码根目录按本指南打包。
2. 打开 WorkBuddy，进入「专家 → 技能 → 添加技能 → 上传技能」，选择 ZIP 技能包。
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

## 3. 国内模型适配

WorkBuddy 是宿主，DeepSeek、混元、GLM、Kimi、MiniMax 等是可选模型。WorkBuddy 官方模型配置页当前列举了 Hy4、GLM-5.4/5.3/5.2、MiniMax-M4、Kimi-K3.1-Pro/K3、DeepSeek-V4.1-Flash、DeepSeek-V4-Pro 等示例，也支持通过自定义模型配置接入第三方模型；具体可用项随版本、套餐、企业管理员策略和区域变化，以客户端实际展示为准。

模型选择建议（不是能力保证）：

| 任务 | 建议选择 | 重点验收 |
|---|---|---|
| 复杂需求分析、冲突识别、跨轮状态保持 | 当前可用的高推理模型，例如 DeepSeek-V4-Pro、GLM-5.3 等 | 不臆造规则，准确吸收三轮反馈 |
| 常规 PRD、短需求和局部变更 | 响应较快的推理模型，例如 DeepSeek-V4.1-Flash | 不省略关键问题与质量门禁 |
| 原型、截图和图表辅助理解 | 当前明确带视觉能力的模型 | 识别结果必须与文字证据区分 |
| 长文档、多文件输入 | 当前上下文窗口足够的模型 | 不遗漏来源、不把摘要当正文 |

对多步骤需求设计，优先在 WorkBuddy 选择「均衡」或「极致」模式，并按模型实际支持情况调整思考强度；「快速」模式仅建议用于简单、明确的任务。模型能力必须通过本仓库的相同测试输入实测，不以模型宣传标签代替验收。尤其需要测试：三轮轮次状态、事实状态（CONFIRMED / UNKNOWN / CONFLICT / PROPOSED）、问题影响分析、第三轮直接修订、工具调用和真实文件产物。

### WorkBuddy 自定义模型与数据边界\n\nWorkBuddy 官方支持通过模型配置界面添加、编辑和删除自定义模型。配置中的 API Key 保存在本地模型配置文件；使用自定义模型时，对话输入会被转发给所配置的第三方模型，数据处理规则由对应模型服务商决定。接入前应核对服务协议、隐私政策、数据驻留要求和费用；不要把敏感需求材料发送到未经组织批准的模型服务。自定义模型还应确认工具调用、图片输入和推理模式等能力标记与真实服务相符。\n\n### DeepSeek 的两种使用方式

1. **在 WorkBuddy 中选择 DeepSeek 模型**：WorkBuddy 仍负责 Skill 加载、文件访问和工具执行；DeepSeek 模型负责推理。需要同时验证模型调用工具的能力和 WorkBuddy 实际授权。
2. **通过 DeepSeek API 接入其他 Agent Host**：DeepSeek API 支持 Tool Calls，但 API 本身不提供本地文件访问、Shell、Python 运行时或 Skill 生命周期管理。必须由外层 Agent Host 实现工具注册、工具执行、结果回传和文件权限。

不要将“模型支持 Tool Calls”误写成“模型可以直接执行本地脚本”。

## 4. 通用宿主能力检查表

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

## 5. 其他国内 Agent 宿主

新增宿主前，先确认它支持哪一种机制：

- **原生 Skill**：按其 Skill 文件结构和元数据要求打包，不改动核心需求设计规则。
- **项目规则 / Agent Rules**：将 SKILL.md 作为主指令，并确保引用资料可被加载；不要将整个参考资料拼接到提示词导致上下文膨胀。
- **MCP**：仅用于宿主需要连接外部服务或工具时；本 Skill 的本地文档导出不需要为了“适配”而额外建设 MCP Server。
- **纯模型 API**：必须在外层补齐 Agent 编排、文件系统、命令执行和工具回传能力，否则只能提供文本需求设计，不能宣称具备完整文件交付能力。

所有新增宿主都必须通过 tests/runtime/README.md 的统一用例，并记录宿主版本、模型标识、权限、Skill commit 和产物证据。

## 6. 官方参考

- WorkBuddy 技能基础结构与脚本规范：https://open.workbuddy.cn/docs/skill
- WorkBuddy 技能安装与管理：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market
- WorkBuddy 模型配置、内置/自定义模型及数据流向：https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Model
- WorkBuddy 连接器与 CLI runtime（仅适用于对应 Connector 场景）：https://open.workbuddy.cn/docs/connector
- DeepSeek Tool Calls：https://api-docs.deepseek.com/zh-cn/guides/tool_calls/
