# Command: sync-methodology

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

## 用户说法

- `/run sync-methodology`
- 更新方法论
- 同步模板方法论
- 派生项目同步模板
- 已同步但没做后续
- 补完同步后流程
- 同步后续接

## 适用场景

派生项目或领域模板需要同步 `ai-project-template` 的最新通用方法论文件，并在同步后完成边界验证、同步后整理、文档体系审计、项目验证建议和同步报告留痕；若旧流程已完成同步提交但后续闭环缺失，本命令也用于从边界验证开始补完后续。

不适用：领域派生项目同步领域 overlay 时，应读取对应领域模板维护的 L2→L3 场景剧本（L2-to-L3 playbook）和领域同步脚本；不要让领域 L3 直接跨层同步母模板。

## 必读文件

- `ai/index.md`
- `git-guide.md` §5
- `ai/prompts/maintainers/12-sync-template.md`（执行细节唯一权威源：预检两阶段契约、SOP 步骤、A13 收尾门禁语义）
- `template-docs/templates/derived-sync-report-template.md`（A13 判据矩阵字段与填写格式范式）
- 其余 `ai/` 规则文件不要求预读：同步任务的读取面按 `ai/index.md` 路由表「派生项目下行同步」最小必读集执行（含 `ai/rules-core.md` 全文硬规则门禁与 `ai/session-rules.md` §3.3 / §3.4）；规则改造 / 同步机制变更类任务仍走完整规则回退包（`ai/rules-core.md` §3 口径）。
- `scripts/sync-template.ps1`
- `scripts/check-derived-sync.ps1`
- `_governance/ai-records/project-registry/README.md` 与 `_governance/ai-records/project-registry/registry.md`（仅当从模板仓发起“同步至派生项目 / 同步 N 个派生”时读取）

## 执行流程（高层骨架）

> **单一权威源声明**：预检两阶段契约（A 阶段身份与安全事实 / B 阶段同步能力，失败域隔离，逐项输出 `pass / fail / not-checked`）、SOP 步骤级细节（版本读取、dry-run 口径、workflow 检查、提案收口规则）、A13 判据矩阵的字段与状态语义，一律以 `ai/prompts/maintainers/12-sync-template.md` 与 `template-docs/templates/derived-sync-report-template.md` 为准；本文件只保留角色 / 模式分诊与闭环环节顺序，不复制契约段落与矩阵表（来源：回流 issue #590 双写去重）。

1. **角色 / 模式分诊**：判断当前仓库角色——普通派生项目根目录 → 常规 A13 同步流程；领域模板根目录 → 领域模板角色口径（`--domain-template` 保留领域版本空间）；领域派生项目同步领域标准件 → 停止跨层操作，转对应领域模板的 L2→L3 场景剧本；`ai-project-template` 模板仓且用户要求「同步至派生项目」→ 进入模板仓发起模式，先读 registry 解析目标项目与本地路径，不得先全盘递归找目录。
2. **预检**：模板仓发起模式下对每个目标项目按预检两阶段契约做预检（细节见 Prompt）；A 阶段任一关键项失败或冲突即停，仅报告、不进入 dry-run。
3. **模式判定与计划**：按 `git-guide.md` §5 与 Prompt 判断旧项目首次同步 / v1.6.8+ 后续同步 / 同步后续接模式；先输出标准闭环计划（后续接模式明确跳过 dry-run / commit，从 `check-derived-sync` 开始），用户确认后执行。
4. **同步执行**：按 Prompt SOP 执行同步命令——普通派生项目优先 `--preserve-project-version` 保留项目自身 `VERSION`；领域模板改用 `--domain-template`；同步后续接模式不重新执行同步命令。
5. **同步后闭环**（环节顺序，细节见 Prompt）：`check-derived-sync` 边界验证（不用 `check-template` 验收派生项目）→ workflow 检查 → `post-sync-cleanup`（先出整理审计与迁移计划，实际移动前再确认）→ `docs-system-audit` 同步后审计模式 → 项目验证建议（无法运行的验证项如实记录，不写成已通过）→ 同步运行记录留痕（`_governance/sync-records/template-sync/YYYY-MM-DD-sync-template-vX.Y.Z.md`）→ 提案回流收口与归档建议 → 模板仓发起模式回写 registry point-in-time 字段（registry 不替代派生仓同步提交 / PR / `TEMPLATE-BASE.md` / 运行记录）。
6. **A13 收尾门禁**：结束前必须输出 A13 完成判据矩阵（字段为 `A13 步骤 / 证据 / 状态 / 若非完成，原因 / 下一步`；字段要求与填写格式见 `derived-sync-report-template.md` §A13，状态语义与收尾门禁规则见 Prompt「收尾门禁」节）。矩阵仍存在 `轻量执行 / 未执行 / 失败 / 部分完成` 或无法判断项时，最终回答不得称「A13 完整闭环完成」，只能称「同步主链完成，A13 闭环尚有剩余项」并列出补完路径。

## 写入风险

会修改派生项目内的模板方法论文件；执行 dry-run 之外的写入动作前必须确认。

## 续接要求

同步是多步骤闭环任务；开始后应按 `ai/session-rules.md` 记录当前同步阶段、已执行命令和下一步。同步完成后，应把边界验证结果、整理 / 审计摘要、提案回流收口结论、项目验证建议、运行记录路径、回流提案判断和后续动作写入续接文件。
