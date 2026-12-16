# Pitfall 汇总：2026-08-31 ～ 2026-12-09

> 本文件为入库的阶段性汇总（提炼自本地 `.ai/pitfalls/` 单条记录，首次创建经用户 2026-12-16 点单确认）；单条原始记录留本地归档（`.ai/pitfalls-archive/`，gitignored）。派生项目自建汇总，非母模板同步件。

## 0. 覆盖边界

- 已覆盖记录（本地 `.ai/pitfalls/`，2026-12-13 staging 时全目录枚举 7/7 纳入，无漏网差额）：
  - `2026-08-31-generated-artifact-value-discipline.md`
  - `2026-08-31-gitbash-tmp-path-native-python.md`
  - `2026-09-19-squash-merge-boundary-check.md`
  - `2026-10-30-migration-crlf-phantom.md`
  - `2026-11-02-fetch-head-clobber.md`
  - `2026-11-30-codex-patch-arguments.md`
  - `2026-12-09-handoff-metadata-stale.md`
- 未覆盖记录：无
- 下一次 rollup 起点：从 2026-12-13 之后起，只统计「汇总状态：未汇总」的本地记录
- 入库状态：已入库（2026-12-16，以 `.ai/pitfalls/pending-summary-draft.md` 为底稿去敏审阅后落盘）

## 1. 汇总范围

7 份记录（2026-08-31 ～ 2026-12-09），全部为 web-ui-knowledge-base 项目内 AI 协作观察；根因分类分布：AI 引入 2、环境 2、流程坑 3。

## 2. 为什么触发 / 为什么此前未触发

- 触发：本地未汇总记录 ≥3（新 staging 口径，v1.85.2 随 v1.86.10 同步生效，2026-12-13 首次执行）。
- 此前未触发：pitfall SUMMARY「默认不建」且旧口径为「提示并询问」，无本地自动提炼时点。

## 3. 重复模式（按根因分类）

- **AI 引入（2）**：
  1. 生成产物引入源数据之外的值 / 错写维度——纪律：值只能来自记录 + 落盘前逐条回溯；
  2. FETCH_HEAD 单值寄存器被后续 fetch 覆写后误读——纪律：多远端 fetch 不跨步骤引用 FETCH_HEAD，用显式 ref 或即取即读。
- **环境（2）**：
  1. git-bash `/tmp` 虚拟路径原生 Python 不识别（规避：`cygpath -w` 先转）；
  2. 机器迁移 + autocrlf 差异产生 CRLF 幻影改动（规避：`git diff` hunk 计数定性）。
- **流程坑（3）**：
  1. squash 合并后 main HEAD 无法通过同步边界校验（处置：校验时点前移，推送前对纯同步提交验证并留痕）——**上游已采纳**：模板 issue #478（已 CLOSED，2026-12-16 入库时核对），口径已入上游 `git-guide.md §5.5`（本仓 v1.86.12 同步件已含同款文字，双重实证）；
  2. Codex patch 多行参数经 PowerShell / bat 包装转发失败（工具输入传输层假设）——**上游已采纳**：v1.83.7 + v1.86.3 已落地 `ai/rules-core.md` §4「工具补丁 / 多行文本传参失败分流」，同族问题已被模板吸收；
  3. handoff checkpoint 更新未同步刷新元数据 / 行动卡——纪律：更新 checkpoint 时三处同刷。

## 4. 已形成的改进建议（区分保留 / 压缩 / 沉淀 / 拆会话）

- **必须保留**：生成产物值溯源纪律；FETCH_HEAD 多 fetch 覆写坑（可通用性最高）。
- **应压缩**：两个环境坑各留一行命令级规避（`cygpath -w` / hunk 计数定性）。
- **已沉淀（上游已采纳，不再作为本地独立建议）**：squash 校验时点口径（#478 → git-guide §5.5）、patch 参数分流（v1.83.7 / v1.86.3 → rules-core §4）。
- **拆会话项**：无。

## 5. 模板回流判断

- 不新提案：#478 已立案并关闭、patch 分流已被 v1.83.7 / v1.86.3 吸收；CRLF 幻影候选（迁移场景预检）维持「待审视」，无新增证据不加码。
- 本汇总不含客户 / 账号 / 本机路径敏感信息，已按去敏口径入库；引用的 issue / 版本号均为模板仓公开信息。
