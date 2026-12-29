# 提案归档说明（_governance/_archive/proposals/）

本目录存放**已完成生命周期**的本地回流提案。归档条件（见 `ai/prompts/maintainers/12-sync-template.md` 步骤 16）：

- 提案已被模板仓库**采纳**（可从模板 `VERSION` / `CHANGELOG` / PR / issue 说明判断处理结果），且对应模板版本已下行同步到本项目；或
- 提案已有明确的「不采纳 / 已替代处理」决议。

仅有模板仓 issue `closed` 不得自动归档；无法判断处理结果的提案保留在 `_governance/_proposals/`。

## 归档索引

| 提案 | 模板 issue | 处理结果 | 归档时间 | 对应模板版本 |
|---|---|---|---|---|
| `TEMPLATE-UPGRADE-ui-knowledge-collection-layer-downstream.md` | [emily8421/ai-project-template#698](https://github.com/emily8421/ai-project-template/issues/698) | 已采纳（完整落地）：模板 v1.86.13 CHANGELOG「Batch 2 并入同版」落地 7 文件（收集层仓进入参考分析 scope）；issue CLOSED（COMPLETED 2026-12-19）；本次 v1.88.4 同步带回内容且锚点实查在位（document-lifecycle §5.2.1、doc-standards、命令 / Prompt 执行层） | 2026-12-29 | v1.86.13（含于本次 v1.88.4 同步） |
| `TEMPLATE-UPGRADE-sync-precheck-origin-freshness.md` | [emily8421/ai-project-template#503](https://github.com/emily8421/ai-project-template/issues/503) | 已采纳（完整落地）：模板 v1.76.1 CHANGELOG 明确落地「同步预检 A 阶段补派生仓自身 origin 新鲜度核验（#503）」；issue CLOSED（COMPLETED）；本轮 v1.77.3 同步预检已按新口径实证执行（fetch + rev-list 0/0） | 2026-11-09 | v1.76.1（含于本次 v1.77.3 同步） |
| `TEMPLATE-UPGRADE-squash-merge-sync-boundary-check.md` | [emily8421/ai-project-template#478](https://github.com/emily8421/ai-project-template/issues/478) | 部分采纳（收窄采纳）：校验时点指引落地（方向 2）；提交信息正则放宽不实施——该容忍已由模板 v1.54.3 先期落地 | 2026-10-30 | v1.75.4（含于本次 v1.75.6 同步） |
| `TEMPLATE-UPGRADE-裁剪执行落地.md` | —（早于本 README 建立，出处详见文件本体） | 已处理 | 2026-08-26 前后 | — |
