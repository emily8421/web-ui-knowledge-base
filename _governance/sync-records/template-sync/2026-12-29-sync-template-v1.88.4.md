# 派生同步运行记录：v1.86.12 → v1.88.4（2026-12-29）

## 基本信息

- 项目：web-ui-knowledge-base（emily8421/web-ui-knowledge-base，普通派生）
- 同步日期：2026-12-29
- 同步前模板版本：v1.86.12（TEMPLATE-BASE.md，2026-12-16 同步）
- 目标模板版本：v1.88.4（模板仓 main `VERSION` 实读）
- 项目自身版本（`VERSION`）：v0.3.4（同步后保持不变）
- 继承版本记录（`TEMPLATE-BASE.md`）：存在；Lineage type：ordinary derived project；同步后 Current synced template version: v1.88.4
- 同步分支：`chore/sync-template-v1.88.4`（已随 squash 合并删除）
- 实际同步提交：分支提交 `c2d2b20 sync template v1.88.4 from ai-project-template`；squash 合并后 main HEAD `773b38f`（PR #17，MERGED 2026-12-29T06:57:58Z）
- 操作入口：`/run sync-methodology`（自然语言「同步模板」触发）
- AI 工具 / CLI：Claude Code（模型 GLM，会话授权口径「标准闭环到 PR」）

## 执行命令

- dry-run：`powershell -NoProfile -File scripts/sync-template.ps1 --dry-run > sync-dry-run.log 2>&1` → EXIT=0，22 delta 全在同步清单内
- commit：`powershell -NoProfile -File scripts/sync-template.ps1 --commit --preserve-project-version > sync-commit.log 2>&1` → EXIT=0
- 版本保留标志：`--preserve-project-version`（与 TEMPLATE-BASE.md Lineage type 一致；脚本亦自动识别双版本模式）
- check-derived-sync：`powershell -NoProfile -File scripts/check-derived-sync.ps1`（对纯同步提交 c2d2b20，HEAD 即同步提交，省略参数；推送前执行，结果 ✅ 通过）→ `sync-boundary-check.log`
- PowerShell fallback：未触发
- squash 合并：`gh pr merge 17 --squash --subject "sync template v1.88.4 from ai-project-template" --delete-branch`（PR 标题由单提交分支 `--fill` 生成，格式天然合规）
- post-sync-cleanup：轻量执行（只读抽查，见整理摘要）
- docs-system-audit：轻量执行（同步后规则锚点抽查，见审计摘要）
- 项目验证：CI `project-check.yml` pass（PR checks 4s：`git diff --check` + 同步提交触发 `check-derived-sync HEAD`）

### 命令真实性记录

| 步骤 | 实际命令 / 动作 | 退出结果 | 是否完整执行 | 是否等价替代 | 是否生成独立报告 | 备注 |
|---|---|---|---|---|---|---|
| dry-run 预览 | `sync-template.ps1 --dry-run`（log 落盘 + grep 摘要，git-guide §5.8 口径） | EXIT=0，22 delta（全清单内），越界 grep 零命中 | 是 | 否 | 不适用 | CRLF 噪音按预期不判失败 |
| commit / 同步 | `sync-template.ps1 --commit --preserve-project-version` | EXIT=0，c2d2b20，22 files +317/-13 | 是 | 否 | 不适用 | VERSION/CHANGELOG 保持 v0.3.4 |
| check-derived-sync | `check-derived-sync.ps1`（推送前对纯同步提交） | ✅ 派生项目同步边界检查通过 | 是 | 否 | 不适用 | squash 合并伪影风险已按「推送前留痕为权威对照」口径规避 |
| post-sync-cleanup | 只读抽查：docs/_scaffold、workflow、版本指针 | 三项全净 | 轻量执行 | 是 | 否（并入本记录） | 未跑完整 `/run post-sync-cleanup` |
| docs-system-audit | 只读锚点抽查：§5.2 评审分层、收集层仓指针、NFR 条目 | 抽查均在位 | 轻量执行 | 是 | 否（并入本记录） | 未跑完整 PLM 链路回溯 |
| 项目验证 | PR CI project-check + 人工建议 | pass | 是 | 否 | 不适用 | 完整文档自检入口本仓未建 |
| 提案回流收口 | `_governance/_proposals/` 扫描 + `gh issue view 698` | #698 CLOSED + 已采纳判定 | 是 | 否 | 不适用 | 见下方决策矩阵 |

## A13 完成判据矩阵

| A13 步骤 | 证据 | 状态 | 若非完成，原因 | 下一步 |
|---|---|---|---|---|
| 标准闭环计划 | 计划输出并获用户「标准闭环到 PR」授权 | 完成 | - | - |
| 同步预检 | origin 0/0；目标版本 fetch 实读 v1.88.4；lineage 普通派生；B 阶段脚本齐全 | 完成 | - | - |
| dry-run 预览 | EXIT=0；22 delta 全清单内；越界零命中 | 完成 | - | - |
| commit + 边界验证 | c2d2b20 + check-derived-sync ✅（推送前留痕）+ squash 773b38f MERGED | 完成 | - | - |
| post-sync-cleanup | docs/_scaffold 无残留 / workflow 正常 / 版本指针无滞留 | 轻量执行 | 只读抽查替代完整审计 | 可选后续任务 |
| docs-system-audit | 同步后规则锚点抽查在位 | 轻量执行 | 锚点抽查替代全链路回溯 | 可选后续任务 |
| 提案回流收口 | 决策矩阵（#698 已采纳）+ 本轮完成归档 | 完成 | - | - |
| 同步报告留痕 | 本记录 | 完成 | - | - |
| 母仓 registry 回写 | PR #17 MERGED 证据已取得（mergeCommit 773b38f 吻合） | 部分完成 | 母仓惯例：MERGED 实查证据齐备后回写；本轮合并已完成，回写随母仓 PR 执行 | 母仓 registry 补登（含本记录入库与归档提交引用） |

> 状态说明：`轻量执行`（post-sync-cleanup / docs-system-audit）与 `部分完成`（registry 回写，依赖母仓 PR 时序）在案——本次为「同步主链完成，A13 闭环尚有剩余项（母仓 registry 回写待母仓 PR 合并后终态）」。

## 同步结果

- 是否成功：是（22 files +317/-13）
- 新增 / 修改的方法论文件：新增 `template-docs/templates/file-size-ratchet-playbook.md`、`template-docs/templates/performance-nfr-baselines.md`；修改 20 件（`template-docs/*`、`ai/index.md`、`ai/document-lifecycle-rules.md`、`ai/implementation-lifecycle-rules.md`、`ai/review-guide.md`、`ai/doc-standards/*`、`ai/commands/*`、`ai/prompts/*`、`template-sync.json`、`TEMPLATE-BASE.md`、`upstream/CHANGELOG*`）
- `VERSION` / `CHANGELOG.md` 保持项目自身版本：是（v0.3.4 未动）
- `TEMPLATE-BASE.md` 更新继承版本：是（v1.86.12 → v1.88.4）
- 项目专属文件是否被误改：否（dry-run 与同步提交双重越界 grep 零命中；check-derived-sync 通过）
- 是否新增 / 刷新 `ai/doc-standards/00-09`：刷新（ui-prototype-strategy、frontend-interaction、project-rules 等随 v1.86.13 内容更新）
- 是否残留旧 `docs/_scaffold/`：否

## 同步跨度采用清单（v1.86.12 排除 → v1.88.4 包含，10 版，PATCH 家族归并）

- 跨度确定说明：TEMPLATE-BASE.md 旧继承 v1.86.12（排除）→ fetch 实读 v1.88.4（包含）；实查 upstream/CHANGELOG.md 头 10 版吻合预期。

| 版本 | 条目 | 桶 | 存量影响 | 动作 | 负责环节 | 状态 |
|---|---|---|---|---|---|---|
| v1.86.13 | #698（本仓回流）收集层仓下行引用方向（7 文件） | ③ 行为规则 | 参考分析 scope 读取含收集层仓 | 下次 UI 探索 / 参考分析任务生效 | 下次任务 | 已同步 |
| v1.87.0 | 性能 NFR 分层基线 + 三钩子（#699） | ②③ | 需求评审 / 生成 / 批量导入验收各 +1 行核对 | 纯前瞻 | docs-system-audit（下次点名） | 已同步 |
| v1.87.1 | ai-cli-setup 速查表 dev 栈分离启动纪律（#705） | ③ | 本仓无常驻 dev 栈场景为主 | 一行带过 | — | 已同步 |
| v1.87.2 | web-fullstack §10 受控弹层 a11y（#704） | ③ | 纯前瞻 | 一行带过 | — | 已同步 |
| v1.87.3 / 1.88.1 / 1.88.2 / 1.88.3 | 评审分层 §5.2 家族：Tier 0/1/2、独立成轮、点名通道、可证伪锚点（#713/#719/#722/#725/#726） | ③ 行为规则 | 下次编码批方案呈报按分层执行 | 下次任务生效 | 下次任务 | 已同步 |
| v1.88.0 | file-size-ratchet-playbook 入清单（#712） | ④ advisory 可选接入 | 本仓文档仓暂无接入需求 | 一行带过 | — | 已同步 |
| v1.88.4 | 领域层生命周期连接件 + index 领域条件路由（advisory） | ④ | 本仓无 `domain/` 不触发 | 一行带过 | — | 已同步 |

桶分布：① 0 ｜ ② 1（v1.87.0）｜ ③ 4 ｜ ④ 2；待确认条目：无

执行反馈（3 行）：

1. 桶分类够用，无歧义；③④ 边界按「是否需下次任务执行」判定顺畅。
2. 成本低：一次 114 行 CHANGELOG 跨度段读取即完成分类。
3. 无「不做清单会漏」的项；v1.86.13 的提案收口线索由提案回流收口步骤独立覆盖（双保险生效）。

## 同步后整理摘要

- 是否执行 `/run post-sync-cleanup`：未跑完整流程；轻量只读抽查替代
- README / `ai/project-rules.md` / docs 分区是否需整理：否（版本指针无滞留；project-rules 未被同步触及）
- 已处理项：workflow 核验（project-check.yml 在、template-check.yml 无）；collect-env 核验（`docs/env/local-env.md` 已存在，无需重跑）
- 待确认项：无
- 建议回写 / 后续迁移任务：无

## 文档体系审计摘要

- 是否执行 `/run docs-system-audit` 同步后审计模式：未跑完整流程；同步后锚点抽查替代
- 规范基线缺口：无（抽查的 v1.86.13 / v1.87.x 锚点均在位）
- 可接受兼容差异：无
- 项目事实风险：无
- 回梳计划摘要：暂不需要；下次文档任务可顺带对照新基线

## 项目验证建议

- 建议运行的测试 / lint / 文档检查 / 人工验收：本仓无测试 / lint 入口（知识库 + 静态 viewer）；人工验收建议合并后抽开 `knowledge/viewer.html` 确认无影响（本次变更不含 `knowledge/`）
- 已执行验证与结果：CI project-check.yml pass（含同步提交触发的 check-derived-sync）
- 未验证项与原因：完整 post-sync-cleanup / docs-system-audit 未跑（轻量执行，见上）

## 遇到的问题

- Git / gh / Git Bash / PowerShell / 网络问题：无（直连成功，未触发代理配置）
- `gh issue create` / `submit-proposal` 问题：不适用
- 同步脚本问题：无
- Prompt / 快捷命令理解问题：无
- 文档说明不清：无
- 派生项目专属冲突：无；一处流程取舍——母仓 registry 回写时点：PR 未合并时预写会违背母仓「MERGED 实查证据」惯例，按 A13 门禁诚实标 `部分完成`、合并后补登（非缺陷，是惯例与门禁的正确交互）

## 可优化点归纳

| 问题 | 是否项目专属 | 是否建议回流模板 | 建议提案 |
|---|---|---|---|
| 母仓 registry grep 全文命中过多（67KB 持久化截断） | 否（工具行为） | 否 | 无需 |
| A13 门禁要求 registry 回写 vs 母仓惯例要求 MERGED 后回写，时序天然错位 | 否 | 否（现有「部分完成 + 补登路径」口径已自洽） | 无需 |

## 已生成的回流提案

- 本次无新生成（既有 #698 已收口，见下节）

## 提案回流收口

- 扫描范围：`_governance/_proposals/`（1 件活跃提案）、`.ai/session-handoff.md`、`_governance/sync-records/template-sync/`（近 3 份）、模板仓 issue 链接
- 已确认被模板采纳或已有决议的提案：`TEMPLATE-UPGRADE-ui-knowledge-collection-layer-downstream.md`（#698）
- 已归档到 `_governance/_archive/proposals/` 的本地提案：`TEMPLATE-UPGRADE-ui-knowledge-collection-layer-downstream.md`（本记录同批提交执行归档 + 归档索引登记）
- 仍需保留在 `_governance/_proposals/` 的提案：无
- 无法判断是否已处理的 issue / 提案与待确认项：无

| 本地提案 | 模板 issue / PR | 远端状态 | 关闭原因 / 处理结果 | 本地动作建议 |
|---|---|---|---|---|
| `TEMPLATE-UPGRADE-ui-knowledge-collection-layer-downstream.md` | [emily8421/ai-project-template#698](https://github.com/emily8421/ai-project-template/issues/698) | closed（2026-12-19，COMPLETED） | 已采纳：模板 v1.86.13 CHANGELOG 明确「Batch 2 并入同版」落地 7 文件（用户拍板）；本次 v1.88.4 同步已带回内容且锚点实查在位（`ai/document-lifecycle-rules.md` §5.2.1、`ai/doc-standards/*`、命令 / Prompt 执行层） | 归档（本轮执行） |

## 后续动作

- 是否需要 `/run post-sync-cleanup`：可选（轻量抽查已全净）
- 是否需要 `/run docs-system-audit`：可选（锚点抽查已过）
- 是否需要按审计结果回梳 `docs/00-09` / `docs/design` / `docs/env`：否
- 是否需要补项目验证入口：否（CI 已覆盖边界检查）
- 是否需要人工清理旧目录：否
- 是否需要同步回模板仓库：否（本次无新回流提案；registry 回写见母仓侧任务）
