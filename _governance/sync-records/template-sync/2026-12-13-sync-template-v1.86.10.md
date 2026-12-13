# 派生同步运行记录：v1.82.0 → v1.86.10（2026-12-13）

## 基本信息

- 项目：web-ui-knowledge-base（普通派生项目）
- 同步日期：2026-12-13
- 同步前模板版本：v1.82.0（TEMPLATE-BASE.md，2026-11-30 同步）
- 目标模板版本：v1.86.10（母模板仓 `VERSION` 实读）
- 项目自身版本（`VERSION`）：v0.2.6（保持不变）
- 继承版本记录：`TEMPLATE-BASE.md` 存在；Lineage type: ordinary derived project；本次更新到 v1.86.10（Synced at 2026-12-13）
- 同步分支：`chore/sync-template-v1.86.10`
- 实际同步提交：`3d1b2be`（单提交分支；squash 合并后 main HEAD = `572f1ee sync template v1.86.10 from ai-project-template (#10)`，PR #10）
- 操作入口：自然语言「同步模板」→ 按 `ai/index.md` 路由「派生项目下行同步」最小必读集执行
- AI 工具 / CLI：Claude Code（Claude Fable 5 / glm-5.3-flash 底座）

## 执行命令

- dry-run：`powershell -NoProfile -File scripts/sync-template.ps1 --dry-run`（输出重定向 log，EXIT=0，37 delta）
- commit：`powershell -NoProfile -File scripts/sync-template.ps1 --commit --preserve-project-version`（EXIT=0）
- 版本保留标志：`--preserve-project-version`（与 TEMPLATE-BASE.md Lineage type 一致；双版本模式自动启用）
- check-derived-sync：`powershell -NoProfile -File scripts/check-derived-sync.ps1 3d1b2be`（✅ 37 文件全清单内合规；双版本模式跳过 README↔VERSION 检查，TEMPLATE-BASE 版本验证通过）
- PowerShell fallback：未触发
- post-sync-cleanup：轻量执行（残留检查 + 版本指针核对，未跑完整 15 prompt）
- docs-system-audit：轻量执行（对照本次刷新的 02-srs / 术语集 / UI 交付基线抽查，未跑完整 16 prompt）
- 项目验证：`git diff --check` pass；CI project-check pass（PR #10，run 49052954191）；项目无测试 / lint 入口

### 命令真实性记录

| 步骤 | 实际命令 / 动作 | 退出结果 | 是否完整执行 | 是否等价替代 | 是否生成独立报告 | 备注 |
|---|---|---|---|---|---|---|
| dry-run 预览 | `sync-template.ps1 --dry-run`（log 重定向） | EXIT=0，37 delta / 0 skip | 是 | 否 | 不适用 | 禁触 grep 零命中 |
| commit / 同步 | `sync-template.ps1 --commit --preserve-project-version` | EXIT=0，提交 3d1b2be | 是 | 否 | 不适用 | 单提交分支 |
| check-derived-sync | `check-derived-sync.ps1 3d1b2be` | ✅ 通过 | 是 | 否 | 不适用 | 推送前对纯同步提交验证并留痕（本记录） |
| post-sync-cleanup | 残留检查 + 版本指针 + workflow 检查（只读批） | 无残留；README.md:41 指针滞留发现 | 轻量执行 | 是 | 否（摘要见本记录） | 完整 15 prompt 未跑 |
| docs-system-audit | glossary 悬空引用 grep + 02-srs 概述章抽查（只读批） | 无缺口 | 轻量执行 | 是 | 否（摘要见本记录） | 完整 16 prompt 未跑 |
| 项目验证 | `git diff --check` + CI project-check | 均 pass | 是 | 否 | 不适用 | CI 为准 |

## A13 完成判据矩阵

| A13 步骤 | 证据 | 状态 | 若非完成，原因 | 下一步 |
|---|---|---|---|---|
| 标准闭环计划 | 会话开头声明 | 完成 | — | — |
| dry-run 预览 | EXIT=0 + 37 delta 全清单内 + 禁触零命中 | 完成 | — | — |
| commit + 边界验证 | 提交 3d1b2be + check-derived-sync ✅ | 完成 | — | — |
| post-sync-cleanup | 残留零；workflow 正常；README 指针滞留 1 项 | 轻量执行 | 只读抽查 | 指针修正随本次收尾提交 |
| docs-system-audit | 悬空引用零命中；条件项不触发 | 轻量执行 | 只读抽查 | 无必办回梳 |
| 提案回流收口 | 收件箱空 + `_remote-issues/` 空 | 完成 | — | — |
| 同步报告留痕 | 本记录 | 完成 | — | — |
| registry 回写登记 | 未执行 | 部分完成 | 模板仓侧维护者任务 | 累计四轮欠账（v1.77.3 / v1.79.5 / v1.82.0 / v1.86.10），下次模板仓维护窗口 |

> 结论口径：**同步主链完成，A13 闭环尚有剩余项**（registry 回写待模板仓侧补登）。

## 同步结果

- 是否成功：是（PR #10 squash 合并为 `572f1ee`，CI project-check pass）
- 新增 / 修改的方法论文件：37 个（含新增 `ai/prompts/maintainers/19-registry-writeback.md`、`ai/prompts/review/25-semantic-review.md`、`template-docs/templates/cdp-probe-pitfalls.md`、`template-docs/templates/release-closing-checklist-template.md`）
- `VERSION` / `CHANGELOG.md` 是否保持项目自身版本：是（v0.2.6 不变）
- `TEMPLATE-BASE.md` 是否更新继承版本：是（v1.86.10，Synced at 2026-12-13）
- 项目专属文件是否被误改：否（根 README / `ai/project-rules.md` / `docs/00-09` / 业务文件零触及）
- 是否新增 / 刷新 `ai/doc-standards/00-09`：刷新 3 件（02-srs / frontend-interaction / ui-prototype-strategy；README no-diff）
- 是否残留旧 `docs/_scaffold/`：否

## 同步跨度采用清单

- 跨度确定：TEMPLATE-BASE.md 旧继承 v1.82.0（排除）→ v1.86.10（包含），共 24 个版本（2026-12-01 ～ 2026-12-11）；实读 `upstream/CHANGELOG.md` 与预期一致。

| 版本 | 条目概要 | 桶 | 存量影响 | 动作 | 负责环节 | 状态 |
|---|---|---|---|---|---|---|
| v1.86.10 | fixture 实测纪律（impl §6）+ staging 第 0 步枚举（session §4.2/4.3） | ③ | 收尾自检行为改变 | 按新口径执行 | 下次任务 | 已生效（本次收尾按第 0 步枚举执行） |
| v1.86.9 | check-github-context 退出语义分级 + worktree 识别 | ④ | 预检脚本随件 | — | — | 随件生效 |
| v1.86.8 | prompt 19 第 0 步先查后呈报 | ④ | 维护者任务 | — | — | 前瞻 |
| v1.86.7 | 收口清单 +2 行（UI 手册节 / 构建冒烟）+ §7.1 回写职责 +2 行 | ③ | 版本收口核对项 | 下次收口使用 | 下次任务 | 前瞻 |
| v1.86.6 | 新增 prompt 19 + launcher 菜单条目 + files_all 167→168 | ① | 文件随同步落地 | 零项目侧迁移 | cleanup | 已覆盖 |
| v1.86.5 | check-github-context Blocking/Advisory 分组输出 | ④ | 脚本随件 | — | — | 随件生效 |
| v1.86.4 | 阶段授权卡 + 一步一汇报收窄 + handoff 锚点语义 | ③ | 确认粒度改变 | 本任务已按卡执行 | 下次任务 | 已生效 |
| v1.86.3 | 补丁传参风险特征一致性边界（rules-core §4） | ③ | 多行写入通道选择 | — | 下次任务 | 前瞻 |
| v1.86.2 | 伴生工具仓裁剪声明 + 视觉自检最小清单 | ② | 本项目无 UI 交付物 | 条件不触发 | docs-system-audit | 已核对（不适用） |
| v1.86.1 | `.ai/` 白名单 +archive 目录 + 禁用词检索 + 六问扩展 + 候选锚点 | ③ | 归档目录准入 | `.gitignore` +2 行（本地维护义务） | cleanup | 已生效（随收尾提交） |
| v1.86.0 | 新增 prompt 25 语义评审（四来源反问 / 断言可兑现） | ① | 文件随同步落地 | 零迁移 | cleanup | 已覆盖 |
| v1.85.3 | 三评审命令第 0 步「评审范围确认门」 | ③ | 评审入口行为改变 | — | 下次任务 | 前瞻 |
| v1.85.2 | hotspot/pitfall staging 自动执行（入库仍人工） | ③ | 收尾自检行为改变 | 本次已执行 staging | 下次任务 | 已生效 |
| v1.85.1 | 术语集分区组织 / 辅助区 / 迁移映射惯例 | ② | 项目未启用 glossary | 不适用 | docs-system-audit | 已核对（不适用） |
| v1.85.0 | 新增 cdp-probe-pitfalls 判读卡 | ① | 文件随同步落地（按需启用） | 零迁移 | cleanup | 已覆盖 |
| v1.84.0 | 新增 release-closing-checklist 速查卡 | ① | 文件随同步落地（按需启用） | 零迁移 | cleanup | 已覆盖 |
| v1.83.7 | rules-core §4 补丁 / 多行传参失败分流 | ③ | 写入失败处置 | — | 下次任务 | 前瞻 |
| v1.83.6 | 成功退出 + 辅助警告分流（rules-core §4 / session §3.1/3.3） | ③ | 失败域判定 | — | 下次任务 | 前瞻 |
| v1.83.5 | prompt 19/16 同会话增量读取指针 | ③ | 读取复用 | — | 下次任务 | 前瞻 |
| v1.83.4 | handoff rollup 自动执行 + 登记合并纪律 + 覆盖面 | ③ | 续接维护行为改变 | 本次已按新口径维护 handoff | 下次任务 | 已生效 |
| v1.83.3 | TOOL-STATUS-001 观察层计数口径修正 | ④ | 模板仓专用 | — | — | 不适用 |
| v1.83.2 | 发版三件套措辞（模板仓语义） | ④ | 模板仓专用 | — | — | 不适用 |
| v1.83.1 | status-dashboard 工具（模板仓专用不下行） | ④ | 模板仓专用 | — | — | 不适用 |
| v1.83.0 | glossary 机制（§7.2 + 白名单可选 + 02-srs 定义 + prompts 触发） | ② | 项目未启用；docs 白名单文档已随同步刷新 | 渐进适用，无必办 | docs-system-audit | 已核对（无悬空引用） |

桶分布：① 4 ｜ ② 3 ｜ ③ 12 ｜ ④ 5；待确认条目：0

执行反馈（3 行）：

1. 桶分类够用；②/③ 边界按「有无受影响 docs」判定清晰，无歧义。
2. 耗时：跨度 changelog 约 31KB 全读 + 规则文件 diff 定向重读约 8KB；首次分段读取截断丢尾需补读一次（hotspot 已记录）。
3. 不做清单会漏掉的项：v1.85.2 / v1.83.4 staging 与 rollup 自动执行直接改变本次收尾行为；v1.86.1 +archive 白名单对应 `.gitignore` 本地维护义务（该文件不下行，易漏）。

## 同步后整理摘要

- 是否执行 `/run post-sync-cleanup`：轻量执行（只读审计批）
- README / `ai/project-rules.md` / docs 分区是否需整理：README.md:41 版本指针滞留（写死 v0.1.1，实际 v0.2.6）→ 本次随收尾提交改写为纯指针，消除漂移面；`ai/project-rules.md` 无当前版本复制，无需整理
- 已处理项：README 指针修正（本收尾提交）；`.gitignore` 补 `*-archive/` 两行（本收尾提交）
- 待确认项：无
- 建议回写 / 后续迁移任务：无

## 文档体系审计摘要

- 是否执行 `/run docs-system-audit` 同步后审计模式：轻量执行（只读抽查）
- 规范基线缺口：无
- 可接受兼容差异：项目未启用 `docs/glossary.md`（可选机制，v1.83.0/v1.85.1 条件项不触发；未启用维持 §10 泛化检查）
- 项目事实风险：无
- 回梳计划摘要：无必办项

## 项目验证建议

- 建议运行：`git diff --check`（已 pass）；CI project-check（已 pass）；文档链接核验可按 K4/K5 例行节奏另行执行
- 已执行验证与结果：见「命令真实性记录」
- 未验证项与原因：无（项目无测试 / lint / build 入口，CI 即验证门）

## 遇到的问题

- Git / gh / 网络：无（直连 GitHub 正常，未触发代理与 fallback）
- 同步脚本问题：无
- Prompt / 快捷命令理解问题：无
- 小插曲：changelog 跨度分段读取首次截断丢尾（head -120），补读一次；非脚本缺陷
- 派生项目专属冲突：无

## 可优化点归纳

| 问题 | 是否项目专属 | 是否建议回流模板 | 建议提案 |
|---|---|---|---|
| README 版本指针复制版本号导致漂移 | 是（项目件写法） | 否（SOP 已有纯指针建议，本次已执行） | 无 |
| changelog 跨度分段读取截断 | 是（会话读取手法） | 否（SOP 已允许 MINOR-only 策略，属执行选择） | 无 |

## 已生成的回流提案

- 本次无模板回流提案

## 提案回流收口

- 扫描范围：`_governance/_proposals/`（空，仅 README）、`_governance/_proposals/_remote-issues/`（空）、`.ai/session-handoff.md`、最近同步运行记录
- 已确认被模板采纳或已有决议的提案：无待处理
- 已归档：历史 #503 已于 v1.77.3 轮归档（见 `3aa0e8c`）
- 仍需保留：无
- 无法判断 / 待确认：无

| 本地提案 | 模板 issue / PR | 远端状态 | 关闭原因 / 处理结果 | 本地动作建议 |
|---|---|---|---|---|
| （无） | — | — | 收件箱空 | — |

## 后续动作

- 是否需要 `/run post-sync-cleanup`：否（轻量审计已完成，无迁移项）
- 是否需要 `/run docs-system-audit`：否（无缺口；下次文档任务按新规范基线自然执行）
- 是否需要按审计结果回梳 docs：否
- 是否需要补项目验证入口：否
- 是否需要人工清理旧目录：否
- 是否需要同步回模板仓库：是——母仓 registry 回写四轮欠账（v1.77.3 / v1.79.5 / v1.82.0 / v1.86.10），下次模板仓维护窗口按 `ai/prompts/maintainers/19-registry-writeback.md` 执行（角色切换声明前置）
