# 19 Registry 回写补登（同步轮外 · 模板仓维护者）

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

**用途**：某派生仓的下行同步 PR 已合并、但母仓 registry 登记未即时回写（对账 `check-registry-drift` 报 DRIFT，或 A13 完成判据矩阵标了「部分完成」）时，在模板仓按本 prompt 做单仓补登。管的是**同步轮之外**的事后补登；同步轮内的回写继续走 `12-sync-template.md` 步骤 6，本 prompt 不接管。

**与其他机制的关系**：`12-sync-template.md` 管「同步轮内」即时回写与「部分完成」门禁；`scripts/check-registry-drift.ps1`（v1.75.7 起，advisory 只读）管「发现漂移」，自述只报不修；本 prompt 固化「发现之后」的处置判据与步骤。三者互补不重复；本 prompt 对 drift 脚本零改动，只报不修的职责边界原样维持。

**边界红线**：

- 本入口是人工维护动作的步骤固化，不是自动化——所有写入仍按会话写入确认逐项点单；点选 ≠ 授权。
- 四项判据任一不满足一律停止，先查明再处置，不得回写。
- 派生仓会话不得直接改母仓文件；补登在模板仓会话执行。
- 不改 `check-registry-drift.ps1`、不改 registry 行结构、不改同步机制与 A13 门禁。

## 使用前确认

- 当前在模板仓；对账工具已报出目标仓 DRIFT，或已知该仓同步 PR 已合并、登记未回写。
- 已按 `ai/index.md` 路由读取本次动作所需规则（写入确认边界见 `ai/rules-core.md` §2、`ai/session-rules.md` §5）。
- 台账权威关系：registry（`_governance/ai-records/project-registry/registry.md`）是模板仓治理记录，不下行；版本字段是 point-in-time 快照，live 以各仓 `VERSION` + `TEMPLATE-BASE.md` 为准。

## 补登步骤

### 第 0 步：输入确认

输入发现先只读、后确认：目标仓名（registry `Project` 列，含 Aliases 对照）与目标版本（应等于该仓 `TEMPLATE-BASE.md` 的 `Current synced template version`）优先由 AI 只读定位，查得后向用户呈报结果与来源，一次确认；查不到、对不上或有歧义时才停下问。不得在未定位时猜测项目归属或版本。

### 第 1 步：只读判据实查（全部满足才进入第 2 步）

1. **PR MERGED**：目标仓同步 PR 状态为 MERGED（`gh pr view <PR号>` 或 `gh pr list --state merged` 定位；无 PR 号时从该仓 git log 同步提交信息 `sync template vX.Y.Z` 反查）。
2. **mergeCommit 吻合**：PR squash SHA 与该仓 main 上同步提交 SHA 一致（`git log --oneline -5` 或 `gh api` 实查）。
3. **TEMPLATE-BASE 一致**：该仓 `TEMPLATE-BASE.md` 的 `Current synced template version` 等于目标版本。
4. **Path status=verified**：registry 该行 `Local path` 可达（目录存在；不可达先查明，不回写）。

任一条不满足的典型处置：PR 未合并 → 该仓同步未收口，停止；该仓本地未切回 main 或工作区不净 → 先由该仓会话收尾，停止；`TEMPLATE-BASE` 版本不一致 → 以该仓实查为准，与用户确认后再定。

### 第 2 步：回写登记（写入前确认）

修改 registry.md 两处，写前向用户说明每处变更摘要（登记是 point-in-time 快照；本写入不改任何仓的实际同步状态）：

1. **登记行**：`Inherited` 更新为目标版本；`Last sync` 更新为本次核实日期；`Notes` 按需追加（同步 PR 号 / 跨度 / Own ver 变化 / 欠账清零说明）。
2. **头部「更新：」注记**：在头部注记段最前追加一段，固定句式（对齐既有回写先例，不自创格式）：

```text
更新：YYYY-MM-DD（<仓名> v<版本> 回写——对账工具实跑 N 仓 DRIFT 补登：该仓同步分支 `<分支名>` 的 PR #N squash `<sha>` MERGED（<UTC 时间> gh 实查，mergeCommit 吻合）+ 收尾 `<sha>` 运行记录入库（如有），工作区切回 main 全净 == origin/main；跨度 vX.Y.Z~vX.Y.Z N 版；Own ver vX.Y.Z 实查不变（或变化说明））
```

### 第 3 步：提交（分支 + PR）

registry.md 在 `_governance/` 下，不在同步清单，本次提交无版本递增。按模板仓纪律切维护分支（建议 `chore/registry-<仓名>-v<版本>`），显式路径 add，commit，push，开 PR；CI 通过后 squash 合并。push、PR、合并逐项确认。

### 第 4 步：复跑对账验证

`powershell -NoProfile -File scripts/check-registry-drift.ps1`：目标仓应转 MATCH，其余仓状态不受影响。命令、退出码与关键摘要记入回复；失败即停，不连续重试。

## 输出格式

补登完成后输出：仓名与目标版本；四判据逐项结果（含证据锚点：PR 链接 / SHA / TEMPLATE-BASE 行 / Path status）；registry 两处变更摘要；PR 链接；复跑对账退出码与输出尾。
