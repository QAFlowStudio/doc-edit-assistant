# 安装指南（官方规范与快捷安装）

本文档按各宿主官方文档整理，适用于 **PRD Design Assistant v1.9.0**。核对日期：2026-12-16。

> 安装方式分为两类：**官方原生方式**是宿主文档明确支持的安装/发现机制；**Git 快捷命令**只是把仓库复制到官方支持的 Skill 目录，不代表宿主提供了 Git 安装器。不要把第三方 `npx skills` 安装器描述为所有平台的官方安装方式。

## 快速选择

| 宿主 | 官方支持的安装标准 | 快捷安装 | 作用范围 |
|---|---|---|---|
| Codex | `.agents/skills/<skill-name>/SKILL.md`；内置 Skill Installer | Codex 内置 `$skill-installer`，或 Git clone | 项目级 / 用户级 |
| Claude Code | `.claude/skills/<skill-name>/SKILL.md` | Git clone 到官方目录 | 项目级 / 用户级 |
| WorkBuddy | 本地 Skill ZIP 上传；技能市场 | 生成专用 ZIP 后在技能页导入 | 默认个人级；也可按官方项目目录机制 |
| DeepSeek Harness | `.dsh/skills/`、`.agents/skills/`；用户级 DSH/Agents 根目录 | Git clone 到官方扫描目录 | 项目级 / 用户级 |
| CodeBuddy Code | `.codebuddy/skills/<skill-name>/SKILL.md` | Git clone 到官方目录 | 项目级 / 用户级 |
| Huawei CodeArts Agent | 原生目录；官方 `npx skills add -a codearts-agent`；IDE ZIP 导入 | 官方 npx 命令 | Project / Global；IDE 可 ZIP 导入 |

所有目录安装均须保证目标目录的第一层直接包含 `SKILL.md`，不能形成 `.../prd-design-assistant/prd-design-assistant/SKILL.md` 的重复嵌套。

## 1. Codex

**官方规范**

- 项目级：`.agents/skills/prd-design-assistant/`。
- 用户级：`$HOME/.agents/skills/prd-design-assistant/`。
- Codex 官方文档还提供内置系统 Skill Installer，可从其他 GitHub 仓库/目录安装 Skill。
- Skill 至少包含 `SKILL.md`，Frontmatter 必须有 `name` 和 `description`；可选资源包括 `scripts/`、`references/`、`assets/`。

**快捷安装（推荐：Codex 内置安装器）**

在 Codex 对话中调用：

```text
$skill-installer
```

然后要求它安装以下 GitHub Skill：

```text
https://github.com/QAFlowStudio/prd-design-assistant/tree/main
```

**快捷安装（Git，项目级）**

在目标项目根目录执行：

```bash
mkdir -p .agents/skills
git clone --depth 1 https://github.com/QAFlowStudio/prd-design-assistant.git .agents/skills/prd-design-assistant
```

用户级安装时，将目标目录替换为 `"$HOME/.agents/skills/prd-design-assistant"`。

**验证**

在 Codex 中运行 `/skills` 查看技能，或在任务中明确写“使用 prd-design-assistant”。如果新安装/更新后没有出现，重启 Codex 再检查。

官方文档：[OpenAI - Build skills](https://learn.chatgpt.com/docs/build-skills)。

## 2. Claude Code

**官方规范**

- 项目级：`.claude/skills/prd-design-assistant/`。
- 用户级：`$HOME/.claude/skills/prd-design-assistant/`。
- 每个 Skill 是独立目录，入口文件为 `SKILL.md`；Claude Code 会自动发现自定义 Skill。它不要求通过 API 上传。

**快捷安装（项目级）**

```bash
mkdir -p .claude/skills
git clone --depth 1 https://github.com/QAFlowStudio/prd-design-assistant.git .claude/skills/prd-design-assistant
```

用户级安装时，将目标目录替换为 `"$HOME/.claude/skills/prd-design-assistant"`。

**验证**

启动或重新启动 Claude Code，在会话中输入 `/prd-design-assistant`，确认技能可被选择和加载。

说明：上述 Git 命令是向 Claude Code 官方目录安装文件的快捷方式，不是 Anthropic 提供的独立 Skill 安装 CLI。不要把插件市场的 `claude plugin install` 命令当成直接安装裸 Skill 的命令。

官方文档：[Anthropic - Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)。

## 3. WorkBuddy

**官方规范**

- 官方支持在技能页面通过 **Add Skill / Upload Skill** 上传本地 Skill 包；也支持从技能市场一键安装。
- 上传后会执行安全检查；风险较高的内容需要用户确认。
- 上传/创建的技能默认保存到用户配置目录，可跨项目调用；仅当前项目使用的技能可放入工作目录下的项目 Skill 目录。
- 官方文档没有把 `npx skills add` 或通用 Git 命令列为 WorkBuddy 的标准导入方式。

**快捷安装：生成 ZIP**

从仓库根目录执行：

```bash
python scripts/package_workbuddy_skill.py --output dist/prd-design-assistant-workbuddy.zip
```

然后在 WorkBuddy 中：

1. 打开 **Skills / 技能** 页面，选择 **Add Skill → Upload Skill**。
2. 选择 `dist/prd-design-assistant-workbuddy.zip`。
3. 完成平台安全检查；确认技能已安装并启用。
4. 新建会话，明确要求使用 PRD Design Assistant。

也可以从 GitHub Actions 最近一次成功的 **Validate Skill** 工作流下载 `prd-document-export-artifacts`，解压后取出 `prd-design-assistant-workbuddy.zip`。

**验证**

要求 WorkBuddy 说明已加载的 Skill 名称和版本，并执行一项小型 PRD 任务。导出 Word/PDF/HTML 前，还要确认当前会话具有工作区读写、Python/Bash 和依赖访问权限。

官方文档：[WorkBuddy - Skills](https://www.workbuddy.ai/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills)。

## 4. DeepSeek Harness

**官方规范**

本地 Skill Provider 扫描以下目录：

| 范围 | 官方扫描目录 |
|---|---|
| 项目级（优先） | `<projectRoot>/.dsh/skills/` |
| 项目级兼容目录 | `<projectRoot>/.agents/skills/` |
| 用户级 | `<dshHome>/skills/`，默认通常为 `~/.dsh/skills/` |
| 用户级兼容目录 | `<agentsHome>/skills/`，默认通常为 `~/.agents/skills/` |

DeepSeek Harness 是 Agent Harness/运行框架，不是 DeepSeek 模型。目录发现还依赖当前部署启用了本地 Skill Provider。

**快捷安装（项目级，推荐）**

```bash
mkdir -p .dsh/skills
git clone --depth 1 https://github.com/QAFlowStudio/prd-design-assistant.git .dsh/skills/prd-design-assistant
```

也可安装到项目级兼容目录 `.agents/skills/`，或按表格安装到用户级目录。

**验证**

在当前 Harness 会话查看 Skill catalog，确认出现 `prd-design-assistant`；再要求模型读取 `references/three-round-interaction.md`，验证相对资源可访问。若目录存在但未发现，检查当前 preset/composition 是否启用了本地 Skill Provider。

说明：官方文档确认目录发现机制，但没有把上述 Git clone 命令定义为 Harness 专属安装 CLI。

官方文档：[DeepSeek Harness - Skills](https://deepseek-harness.github.io/deepseek-harness/reference/subsystems/skills)。

## 5. CodeBuddy Code

**官方规范**

- 项目级：`.codebuddy/skills/prd-design-assistant/`。
- 用户级：`$HOME/.codebuddy/skills/prd-design-assistant/`。
- Skill 目录内必须有 `SKILL.md`；CodeBuddy 支持 YAML Frontmatter、工具白名单和 `/skills` 查看技能。
- 项目级 Skill 优先于用户级同名 Skill。

**快捷安装（项目级）**

```bash
mkdir -p .codebuddy/skills
git clone --depth 1 https://github.com/QAFlowStudio/prd-design-assistant.git .codebuddy/skills/prd-design-assistant
```

用户级安装时，将目标目录替换为 `"$HOME/.codebuddy/skills/prd-design-assistant"`。

**验证**

在 CodeBuddy Code 中运行 `/skills`，检查 Project skills 或 User skills 中是否出现 `prd-design-assistant`；再输入一个 PRD 设计任务，确认 Skill 被触发。导出任务还需要按最小权限原则授权必要的 Read/Write/Bash 能力。

说明：CodeBuddy 官方文档定义了原生目录和发现方式；本指南的 Git clone 是目录快捷部署，不宣称为 CodeBuddy 官方安装器。

官方文档：[CodeBuddy Code - Skills](https://www.codebuddy.ai/docs/zh/cli/skills)。

## 6. Huawei CodeArts Agent（码道）

**官方规范**

- Skill 目录必须包含根级 `SKILL.md`，Frontmatter 必须包含 `name` 和 `description`。
- `name` 仅允许小写字母、数字和连字符，长度 1–64，且必须与 Skill 目录名一致；`description` 不超过 1024 字符。
- IDE 项目级：`.codeartsdoer/skills/prd-design-assistant/`。
- IDE 个人级：`%USERPROFILE%/.codeartsdoer/skills/prd-design-assistant/`。
- 官方支持 `npx skills add ... -a codearts-agent`，交互时选择 Project 或 Global。
- IDE 也支持 ZIP 导入；一次上传一个 ZIP，ZIP 总大小不得超过 5 MB。

**快捷安装（官方 npx 命令）**

先确认 Node.js/npm 已安装：

```bash
npx -v
```

在项目目录执行：

```bash
npx skills add https://github.com/QAFlowStudio/prd-design-assistant --skill prd-design-assistant -a codearts-agent
```

按提示选择 **Project**（仅当前项目）或 **Global**（个人级）。成功后应显示 `Installed 1 skill`。

**IDE ZIP 导入**

从 GitHub Actions 最近一次成功的 **Validate Skill** 工作流下载 `prd-document-export-artifacts`，解压后取出 `prd-design-assistant-codearts-agent.zip`。进入 **设置 → 技能与规则 → 全部已安装 → 项目级/个人级 → 导入**，上传 ZIP 并完成安全检测。仓库打包器会检查 ZIP 不超过 5 MB。

**验证**

在 CodeArts Agent IDE 中确认技能已启用，然后通过 `/prd-design-assistant` 调用。CLI 通过 npx 安装后，检查对应项目/个人技能目录，并在会话中要求显式使用该 Skill。

官方文档：[华为云码道 CodeArts Agent - 技能用户指南（IDE）](https://support.huaweicloud.com/usermanual-codeartsagent/codeartsagent_ug_0024.html)。

## Windows PowerShell 快捷命令

以上 Git 目录安装命令也可在 Windows PowerShell 中执行。以 Codex 项目级安装为例：

```powershell
New-Item -ItemType Directory -Force .agents/skills | Out-Null
git clone --depth 1 https://github.com/QAFlowStudio/prd-design-assistant.git .agents/skills/prd-design-assistant
```

将目标目录分别替换为对应平台的项目级目录即可；个人级安装将其替换为 `$HOME\<平台目录>\skills\prd-design-assistant`。WorkBuddy ZIP 导入和 CodeArts npx 安装不需要 Git 目录安装。

## 更新与卸载

通过 Git clone 安装的 Skill：

```bash
# 更新
git -C .agents/skills/prd-design-assistant pull --ff-only

# 卸载（先确认目标目录确实是本 Skill）
rm -rf .agents/skills/prd-design-assistant
```

将命令中的目录替换为实际宿主安装路径。WorkBuddy 请在技能管理页面更新/卸载；CodeArts Agent 可通过技能管理页面更新/卸载，npx 安装的目录包也可按实际作用域管理。

## 导出依赖（可选）

只做需求分析和 Markdown 输出，不需要安装导出依赖。需要生成 DOCX/PDF/HTML 时，在宿主实际可执行的 Python 环境中运行：

```bash
python -m pip install -r requirements-export.txt
```

然后执行：

```bash
python scripts/export_prd.py 需求主稿.md --style internet --formats docx,pdf,html --out-dir dist
```

安装 Skill 不代表宿主自动具备 Python、Shell、文件系统或依赖安装权限；请按各宿主的权限策略授权，并验证真实产物。

## 官方规范核对清单

- [ ] ZIP/目录根级有且仅有预期的 `prd-design-assistant/SKILL.md` 入口，不重复嵌套。
- [ ] Frontmatter 的 `name` 与目录名一致，包含 `description`。
- [ ] `references/`、`templates/`、`scripts/` 等资源完整保留。
- [ ] 作用域明确：项目级还是用户/个人级。
- [ ] 安装后在宿主界面或 Skill catalog 中确认已发现/启用。
- [ ] 用真实任务验证 Skill 可加载；导出能力另行验证。
- [ ] 不将 CI 包结构测试误报为真实宿主安装验收。
