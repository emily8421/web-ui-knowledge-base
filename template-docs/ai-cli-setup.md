# AI-CLI-SETUP

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

本手册只处理两件事：

1. 如何安装和启动 `Claude CLI` / `Codex CLI`
2. 安装完成后，如何与公司中转站 / LeMesh / CC-Switch 的配置顺序衔接

它不替代这些工具各自的官方文档，也不复制公司内网手册中可能频繁变化的代理细节。

## 1. 先建立边界

- `Claude CLI` / `Codex CLI` 的安装与登录：
  以各自官方文档为准。
- 公司中转站、LeMesh、CC-Switch、模型代理：
  以公司内网手册为准。
- 模板这里做的是：
  给出推荐顺序、最小命令和常见边界，避免新手把“安装工具本身”和“接公司代理”混在一起。

## 2. 推荐顺序

1. 先安装基础开发环境：
   `Git for Windows`、`Git Bash`、`PowerShell`，以及按需的 `Node.js` / `Python`
2. 再安装至少一种 AI CLI：
   `Claude CLI` 或 `Codex CLI`
3. 确认 CLI 本体能启动
4. 如果公司要求走中转站，再按内网手册处理 `LeMesh / CC-Switch / 代理配置`
5. 最后再回到项目里运行模板流程

如果你要用公司代理配置 `Claude CLI` 或 `Codex CLI`，建议顺序如下：

1. 按官方文档安装 CLI
2. 确认 `claude --version` 或 `codex --version` 可运行
3. 根据公司手册完成 LeMesh / CC-Switch / 密钥 / 模型代理配置
4. 回到项目目录，开始用模板执行任务

## 3. Claude CLI

### 它适合谁

- 主要在终端里用 Claude 做代码阅读、编辑、任务执行的人
- 团队已经在用 Claude Code / Claude CLI 工作流的人

### 官方安装入口

- 官方文档：
  `https://docs.anthropic.com/en/docs/claude-code/getting-started`

### Windows 上的常见安装方式

推荐按官方文档优先选择以下任一种：

```powershell
winget install Anthropic.ClaudeCode
```

或：

```powershell
irm https://claude.ai/install.ps1 | iex
```

如果你明确要走 npm 路线，也可以参考官方文档中的 npm 安装方式：

```powershell
npm install -g @anthropic-ai/claude-code
```

### 安装后最小验证

```powershell
claude --version
claude
```

### 登录边界

- 如果你只是验证 CLI 本体是否装好，启动到登录提示即可。
- 如果你后续准备走公司中转站 / CC-Switch 路线，不要把公开文档里的 API key / provider 绑定步骤直接当成最终配置方案。
- 先确认 CLI 能装、能启动、命令可用，再切换到公司内网手册处理代理和供应商配置。

### Windows 补充

- 官方文档说明：Windows 原生可运行，Git for Windows 是推荐项。
- 如果 Claude CLI 在 Windows 上找不到 Git Bash，可参考官方文档中的 Git Bash 路径配置方式。

## 4. Codex CLI

### 它适合谁

- 主要在终端里使用 OpenAI / Codex 工作流的人
- 准备直接在命令行里跑代码任务、审查和迭代的人

### 官方安装入口

- 官方文档：
  `https://developers.openai.com/codex/cli`

### 常见安装方式

当前官方公开快速入口可参考：

```powershell
npm install -g @openai/codex
```

### 安装后最小验证

```powershell
codex --version
codex
```

### 登录边界

- 官方文档说明：首次运行 `codex` 时，会提示你使用 ChatGPT 账号或 API key 登录。
- 如果你后续准备走公司中转站 / CC-Switch 路线，不要急着把公开文档里的默认 API key 绑定流程当作最终配置。
- 先确认 Codex CLI 已安装、命令可启动，再切换到公司内网手册处理 LeMesh / CC-Switch / 代理配置。

## 5. 公司中转站 / LeMesh / CC-Switch

如果公司要求通过内部中转站访问模型，先看这份内部手册：

- `http://192.168.30.51:50088/994_wiki/?term=lemesh_ai_model`

根据现有说明，这份手册更适合处理：

- LeMesh 注册与 API 密钥创建
- 分组选择
- CC-Switch 自动导入或手动配置
- 公司中转站 / 模型代理接入

不应把它理解成：

- `Claude CLI` 的官方安装文档
- `Codex CLI` 的官方安装文档

## 6. 写入前确认与权限模式

模板的 `ai/project-rules.md` 要求 AI 在文件写入、批量替换、安装依赖、生成产物、提交代码或改变项目状态前，先列出目的、预计文件、变更摘要、风险和验证方式，并等待用户确认。但这是**项目级行为规则**，不能替代 AI CLI / IDE 的底层权限模型。

建议建立三层防线：

1. **项目规则**：让 AI 遵守 `ai/project-rules.md` §6 和 `ai/implementation-lifecycle-rules.md` 的写入前确认协议。
2. **工具配置**：在 Claude CLI / Claude Code、Codex CLI、Cursor / IDE 插件中优先启用写入前确认、patch 预览、approval / sandbox 或手动 apply 模式；具体名称和配置以各工具当前官方文档为准。
3. **Git 审计**：开始任务前看 `git status --short --branch`；修改后让 AI 输出文件清单，必要时人工审阅 `git diff`。

工具侧建议：

- **Claude CLI / Claude Code**：查看官方权限、approval、allowed tools 或 tool confirmation 配置，优先使用写入前确认或受限工具模式。
- **Codex CLI**：查看本机 Codex 配置，优先选择需要确认的 approval 模式和受限 sandbox，避免在不可信仓库中允许无确认写入。
- **Cursor / IDE 插件**：启用 apply 前 diff 预览、手动确认或仅建议不自动应用；大批量修改前先让 AI 输出文件清单。

不要把这段理解为“模板能硬性拦截所有写入”。硬拦截取决于工具权限；模板提供的是项目期望、配置建议和 Git 审计兜底。

### 常见症状速查（症状 → 可核验证据 → 安全处置）

遇到下列症状时，先按「可核验证据」确认失败域，再按「安全处置」行动；不得凭症状名称直接归因为沙箱故障、工具缺陷或权限缺失。命令构造 / 补丁格式错误属「命令域」，与沙箱 / 权限域分开处理。

| 症状 | 可核验证据 | 安全处置 |
|---|---|---|
| 中文输出乱码但命令退出码为 0 | 输出结构可辨认、仅编码显示异常 | 按编码输出问题处理：显式 UTF-8 重读最小必要文件后再继续（见 `ai/session-rules.md` §3.1），不得把乱码当文件损坏 |
| Git 报用户级 ignore 不可读 / dubious ownership | 报错指向具体文件路径或 worktree 所有者 | 记录已取得事实与权限边界，向用户申请有界授权；不靠全局 `safe.directory` 放行或关闭沙箱静默处理 |
| PowerShell 表达式解析错误、补丁「最后一行必须是 *** End Patch」类报错 | 前置命令是否已报错；CLI 实际接收的参数末行 / 长度是否核验过；是否为 PowerShell 5.1（会剥离内嵌双引号：39 字符测试串到工具侧为 37 字符、双引号数为 0，`""` 双写可保留）或接近 Windows 命令行约 32K 上限（单参数约 40,413 字符时报 Win32「文件名或扩展名太长」，精确阈值未二分） | 归类为命令构造 / 传参问题：停止后续写操作，先排查命令本身。多行 / 含内嵌双引号 / 超长内容改用直接文件写入（UTF-8 无 BOM）或工具支持的文件 / stdin 入口；只有小型纯 ASCII 补丁才继续走原生补丁入口，且最小补丁通过不构成高风险内容的参数验证；未定位根因前不得宣称工具缺陷 |
| 写入「成功」但目标文件无改动 | 目标文件 diff 与 Git 状态实查 | 以目标文件实际改动为准，空跑退出码不得当通过证据；失败即停并报告 |
| 后台 / 分离启动的 dev 服务「随机死」（构建进程 EPIPE、后端失联） | 服务进程属会话作业对象子进程（PPID 链指向会话 / 作业），死亡时点与会话事件相关 | 非沙箱受控后台直跑重启并复验；验证期常驻服务不做分离启动 |
| 启动器注入的环境变量在后台链上不生效 | 进程内 env 实查与注入清单逐键比对 | 受控后台直跑（env 随进程继承）；或逐键核对继承链后再分离 |

会话内起常驻 dev 栈（dev server / 后端 API）默认受控后台直跑；分离 / 后台化启动前先核对「env 继承」与「会话生命周期」两个维度；清理按命令行定位进程树，不按状态文件推断。

### Codex CLI 审批摩擦与命令形态

Codex CLI 的默认 `workspace-write` 沙箱会限制 `.git` 写入与网络访问；Git 收尾任务中的 `git add`、`git commit`、`git push`、`gh` 等命令可能逐条触发升权请求。这是默认安全设计，不是故障。

- 对话确认与工具审批是两件事：前者确认操作意图与范围，后者批准越过沙盒边界；不要把两者合并成逐命令的对话停等。
- 可信、重复且足够窄的命令，可按环境允许的方式复用限定范围的审批；不开放笼统全权限。
- 审批规则按命令前缀保存；带具体提交消息的 `git commit` 规则无法复用于下一任务。优先保留参数无关的宽前缀，不为一次性命令保存规则。
- 需要升权的命令保持单一形态；不要附加 `; exit $LASTEXITCODE`、变量赋值、管道、重定向或 `2>&1`，否则 Codex 不会把命令交给已保存规则匹配。
- PowerShell 调用方式以各脚本头注 usage 为准；注意 `-ExecutionPolicy Bypass` 在部分 AI CLI 的权限分类器下会被拦截，报「禁止运行脚本」类错误时优先改用 `-NoProfile` 或已获批的窄范围审批，不要先失败再补授权。
- 会话开始时一次检查 git、`gh auth status`、PowerShell 执行策略与网络能力，把已知失败前置。

## 7. 安装后进入模板工作

> Keyword for template checks: newbie AI CLI onboarding path.

当 `claude` 或 `codex` 命令已经能启动，并且你位于 `ai-project-template` 模板仓库或派生项目根目录时，不用记具体步骤，直接对 AI 说一个具体场景（如「我想用这个模板新建项目」「帮我准备输入材料」）。AI 会读取 `template-docs/scenario-guides.md`，按场景剧本先给你「做什么 + 为什么」的引导计划，确认后再路由到具体命令执行；也可 `/run scenario`。它会自动判断你是新建项目还是在已有项目里，给出对应步骤（完整场景目录与契约见 `template-docs/scenario-guides.md`）。

## 8. 可复制给 AI 的提示词

### 安装 Claude CLI

```text
请帮我在 Windows 上安装并验证 Claude CLI，但先不要替我配置公司中转站代理。

要求：
1. 优先参考 Claude Code / Claude CLI 官方安装文档。
2. 只完成安装、版本验证和 CLI 能否启动的检查。
3. 如果涉及公司代理、LeMesh、CC-Switch 或供应商配置，先停下并提醒我改看公司内网手册。
4. 输出：
   - 安装命令
   - 验证命令
   - 下一步是否需要看公司中转站手册
```

### 安装 Codex CLI

```text
请帮我在 Windows 上安装并验证 Codex CLI，但先不要替我配置公司中转站代理。

要求：
1. 优先参考 OpenAI / Codex CLI 官方安装文档。
2. 只完成安装、版本验证和 CLI 能否启动的检查。
3. 如果涉及公司代理、LeMesh、CC-Switch 或默认 API key/provider 配置，先停下并提醒我改看公司内网手册。
4. 输出：
   - 安装命令
   - 验证命令
   - 下一步是否需要看公司中转站手册
```

### 接公司中转站

```text
我已经安装好了 Claude CLI / Codex CLI，本机命令可以启动。
现在只需要帮我梳理下一步该如何接公司中转站。

要求：
1. 不重复讲 CLI 安装步骤。
2. 先提醒我查看公司内网手册：
   http://192.168.30.51:50088/994_wiki/?term=lemesh_ai_model
3. 只总结我下一步应该关注的配置类型：
   - LeMesh 注册 / 密钥
   - CC-Switch
   - 模型代理 / 供应商配置
4. 如果具体参数以内网手册为准，就明确说明“以内网手册为准”，不要猜。
```

## 9. 这份文档不做什么

- 不提供公司中转站的镜像参数抄录
- 不提供 `Claude CLI` / `Codex CLI` 的自动安装脚本
- 不保证覆盖未来所有安装方式变化

当官方安装文档或公司内网手册变化时，以它们为准；模板只维护最小入口和推荐顺序。
