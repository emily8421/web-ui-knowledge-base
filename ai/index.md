# AI 规则入口与任务路由

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

进入项目后，先读取本文件和 `ai/rules-core.md`，再按任务类型读取对应规则包。规则读取必须覆盖即将执行的动作；若无法判断任务类型或规则覆盖范围，回退读取“完整规则回退包”。

## 1. 启动必读

- ai/rules-core.md
- ai/session-rules.md

## 2. 快速续接例外

快速续接例外：当用户只要求“读取续接点 / 继续上次 / 恢复上下文 / resume”，且没有要求继续执行远端 issue / PR、同步、合并、关闭、清理、分析、设计、编码或写入任务时，先按 `ai/session-rules.md` §3.1 快速续接模式做最小本地只读恢复即可，不需要展开任务规则包。快速摘要输出后，只要用户要求继续执行具体任务，必须回到本文件完成规则路由读取；无法判断时读取完整规则回退包。

## 3. 任务路由表

| 任务类型 | 触发示例 | 必读规则包 |
|---|---|---|
| 快速续接 | 读取续接点 / resume，且不继续执行任务 | `ai/session-rules.md` §1 / §3.1；`ai/commands/resume.md` |
| 命令路由 | 用户使用 `/run ...` 或明显命令意图 | `ai/commands/README.md`、对应命令文件、命令文件列出的权威文档 / Prompt / 脚本说明 |
| PR / CI / Git 收尾 | 闭环 PR、看 checks、修 CI、amend / push / merge closure、registry 登记 / handoff 刷新等纯治理记录写入 | `template-docs/profiles/remote-ci-sop-profile.md`（权威入口，按其 §2 最小必读集分诊）；发版 / 版本判定类收尾另读 `ai/implementation-lifecycle-rules.md`（§7.1 回写职责）与 `ai/project-rules.md`；涉及 Git 流程时读取 `git-guide.md` 相关章节；registry 登记 / handoff 刷新等纯治理记录写入（无本地代码改动、非发版）可只读 `ai/session-rules.md` §1 / §3 / §4 与 `ai/project-rules.md` §6 |
| 编码 / 修 bug / Sprint 执行 | 实现任务、修缺陷、执行当前 Sprint | `ai/global-rules.md`、`ai/implementation-lifecycle-rules.md`、`ai/project-rules.md`、`ai/commands/run-dev-task.md` 或 `ai/commands/fix-bug.md` |
| 文档 / 需求 / 设计 / 计划 | 生成或审计 docs、精修单文档、阶段规划、同步代码事实到文档 | `ai/global-rules.md`（回流 / 提案评估场景可只读 §9 / §10）、`ai/document-lifecycle-rules.md`（评估 / 回测场景可只读 §2 / §7.1）、相关 `ai/doc-standards/`（评估 / 回测场景可只读 03 §3 §4、09 §3 §4）、`ai/implementation-lifecycle-rules.md`、`ai/project-rules.md` |
| UI 探索 / 原型 / 交互设计 | UI brief、需求探索原型、实现前原型、前端交互设计 | `ai/document-lifecycle-rules.md`、相关 `ai/doc-standards/`、`ai/commands/ui-prototype-exploration.md`、`ai/project-rules.md` |
| 模板维护 / 规则改造 / 同步机制 | 修改 `ai/` 规则、入口镜像、同步清单、自检脚本、模板发布 | **规则改造 / 自检脚本 / 模板发布**：完整规则回退包、`MAINTAINERS.md`（仅模板仓存在，v1.70.0 起不下行）、`CONTRIBUTING.md`、`template-sync.json`、相关脚本；**C1 triage（提案收件箱评估，不含实施）**：`ai/prompts/maintainers/11-template-proposal-summary.md`、`_governance/_proposals/README.md`「提案正文章节」与「远端 issue 本地镜像」节、`CONTRIBUTING.md` §1-§5（拍板后进入实施即回规则改造口径，读完整回退包）；**派生项目下行同步**：`ai/prompts/maintainers/12-sync-template.md`（全文）、`git-guide.md §5`、`ai/session-rules.md §3.2 / §3.3 / §3.4 / §4 / §5 / §6`、`ai/rules-core.md`（全文，硬规则门禁）；留痕时读 `template-docs/templates/derived-sync-report-template.md`；同步提交后按 `ai/session-rules.md` §3.2 对**本次被同步改写的规则文件做 diff 定向重读**（替代同步前整读回退包） |
| 领域路线仓（仓库存在 ai/domain-rules.md 或根级 domain/） | 在领域模板 / 领域派生项目内执行任务 | 对应通用任务包 + 领域规则层——L2 领域模板仓读 ai/domain-rules.md 种子，L3 领域派生项目读 domain/scenarios.md 剧本 + `ai/project-rules.md` 领域实例（advisory：普通直连仓不含上述领域文件，本行不触发；三层布局 / 领域规则分层 / 生命周期见 `template-docs/profiles/domain-templates.md` §5 / §6 / §2.0） |

> **章节级标注语义**：必读规则包列中「（<场景>可只读 §x / §y）」为章节级标注——标注场景下按所列章节读取即为合规读取，无需整文件加载；任务需要标注外内容、或场景不符时仍按整文件读取（保守方向兜底）。未标注条目行为不变（整文件）。本会话已按规则路由读取、之后未被修改的规则文件，按 `ai/session-rules.md` §3.2 复用，不因任务切换重复整读。章节编号以各规则文件当前版本为准，规则章节改编号时同步更新标注。

## 4. 完整规则回退包

以下情况必须读取完整规则回退包：任务类型不明确；规则文件 / 入口文件被修改或同步；跨仓库 / 跨角色后规则来源不确定；续接记录与 Git 事实冲突；即将执行的动作不在已读规则覆盖范围内。

- ai/rules-core.md
- ai/global-rules.md
- ai/document-lifecycle-rules.md
- ai/implementation-lifecycle-rules.md
- ai/session-rules.md
- ai/commands/README.md
- ai/project-rules.md

> 规则增多需要拆分时，优先在本文件维护任务路由和完整回退包；AGENTS.md / CLAUDE.md / .cursor/rules/project-rules.mdc 只保留入口说明，不复制完整清单。
