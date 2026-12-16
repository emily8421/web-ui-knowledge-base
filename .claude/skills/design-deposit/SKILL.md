---
name: design-deposit
description: >-
  K6「设计沉淀收库」的半自动执行层。当用户说「把 XX 项目的设计沉淀进库」「这次前端设计的
  决策收一下」「设计实证入库」「登记第一方来源 SRC-OWN」「把 LUMEN / zhiyan 的设计沉淀一下」，
  或要求把某个派生项目已做完的前端设计（配色 / 布局 / 交互 / 令牌）按模板登记进知识库时使用。
  产出 sources.md SRC-OWN 登记行 + CASE-own-*.md + 既有模式实证回填；全程 candidate，
  绝不自动升 reviewed。外部网站 / 第三方产品收集走 collect-source（K1），不要用本技能。
---

# 设计沉淀技能（K6 半自动执行层）

> 项目自有文件：位于 `.claude/skills/`，不在 `template-sync.json` 同步清单内，模板同步不覆盖。
> 权威场景剧本是 `knowledge/scenarios.md` K6；写入模板是
> `knowledge/templates/design-deposit-template.md`；与它们冲突时以场景剧本为准。
> Claude Code 环境外仍可按 K6 步骤表手工执行。

## 1. 用户说法

- 「把 XX 项目的设计沉淀进库」「这次前端设计的决策收一下」
- 「设计实证入库」「把 XX 的设计教训记下来」「登记第一方来源 SRC-OWN」
- 显式调用：`/design-deposit <项目名> <主题>`

## 2. 适用场景

- **用**：第一方设计沉淀——派生项目**已做完**的前端设计（定稿 / 试点 / 迭代后），
  把设计决策翻译成可迁移观察 + 既有模式实证。
- **不用**：
  - 外部网站 / 第三方产品收集（走 collect-source / K1：有许可核验与抓取分支）
  - 上游语料仓更新（走 K2：pull → diff → 选择性更新镜像）
  - 知识晋升提名（走 K3：`_proposals/` 提案回流母模板）
  - 纯链接核验 / 单条修正（PATCH 小流程，直接改 `sources.md` 对应列）

## 3. 必读文件

执行前必须读：

1. `knowledge/scenarios.md` K6 —— 场景剧本与完成判据
2. `knowledge/templates/design-deposit-template.md` —— 沉淀模板 + 字段映射 + 红线
3. `knowledge/sources.md` —— 表头字段 + 全表扫描去重（该项目已有 `SRC-OWN-*` 行 → 补充实证子流程）
4. `ai/rules-core.md` §2 —— 写入前确认等硬规则

## 4. 执行流程（D0–D5 阶段门）

```text
D0 输入定位 → [G-A 范围确认] → D1 登记/复用 Source → D2 抽取沉淀草稿
→ D3 定级校验 + 模式回填预案 → [G-B 草稿评审] → D4 落盘准备 → [G-C 提交确认] → D5 写入+校验+提交+收尾
```

### D0 输入定位（自动，只读）

1. 定位源项目的沉淀输入（本机路径不入库，交接时口头补）：
   - `docs/research/*frontend-ui-reference-analysis.md`（RA——引用过本仓哪些 SRC / PAT / CASE ID）
   - 体验 brief / `docs/design/frontend-interaction.md`（定稿设计——注意：这是「意图」，不是「实证」）
   - 设计令牌文件 / 实现代码（「做了什么」的事实源）
2. 去重：读 `sources.md` 全表。该项目已有 `SRC-OWN-*` 行 → 切「补充实证」子流程
   （不加新 SRC 行，在既有行下新增 Case，可顺带刷新「最后核验」列）。

### G-A 范围确认（人工门，必须问）

> 「本次沉淀范围确认：项目 `<项目名>`（SRC-OWN-00N，证据上限 C，单例恒 D）·
> 观察维度 `<1–4 个>` · 输入材料 `<RA / brief / interaction 定稿 / 令牌 / 代码>` ·
> 既有模式回填预判 `<命中 PAT-XXX-… / 预判无命中>`。确认按此执行？
> 需调整范围或观察维度请直接说。」

用户未答复前不进入 D1。

### D1 登记 / 复用 Source（自动）

- `sources.md` 加 `SRC-OWN-00N` 行（附录 A 模板）；补充实证子流程则只改既有行「最后核验」列。
- 许可列固定写法：「本族群自有实现，文本观察与令牌值可入仓；设计稿 / 截图 / 品牌资产不入库」。
- 「链接核验」列首次登记即「已核验：可访问」（自有仓）；「最后核验」记当日。

### D2 抽取沉淀草稿（自动，聊天内零 Write）

按模板产出草稿三件套（全部在对话内，零 Write 调用）：

1. `sources.md` 新行（或补充实证子流程的既有行变更说明）
2. `CASE-own-<项目>-<主题>.md` 全文（模板 §1 四小节 + §2–§4）
3. 模式回填预案：命中哪个 PAT / PRN、往其「适用条件 / 证据边界」追加什么实证记录

关键纪律——**设计意图 ≠ 实证结果**：interaction 定稿写的是「打算」，
Case 只记「做了什么 + 观察到什么」（实现中被调整的令牌以实现为准并注明）。

### D3 定级校验（自动规则，硬约束）

| 记录 | 上限 | 规则 |
|---|---|---|
| 单项目实证 Case | **D** | 恒为 D；不因第一方可直核放宽（SOP §4 同一口径） |
| 自有实现来源行 | C | 证据上限列 |
| 单案例提炼的候选模式 | D | 立 C 级需 ≥2 案例一致；OWN 的价值走模式回填与跨项目复用，不走 Case 升级 |
| D 级表述 | — | 只作发散；不得写成成熟交互经验或可用性证据 |

用户要求越级 → 拒绝并引 `knowledge/SOP-collect.md` §4，可把分歧记入 Case「排除记录」。

### G-B 草稿评审（人工门，必须问）

> 「沉淀草稿三件套 + 自查表已出。请重点过目：
> 1) **实证结果属实吗**——模式回填结论、问题规避是否与你的实际体验一致；
> 2) 排除记录有无遗漏；
> 3) 等级（本条 D，只作发散）是否认可；
> 4) 状态默认保持 candidate 待统一评审；如需现在升 reviewed 请逐条明确说明——我不会自动升级。」

自查表（复用 collect-source 附录 F 适用项，逐条 ✓ / ✗ / ⚠，✗ 项先改完再审）：
F3 措辞合规 / F4 结构完整 / F6 等级封顶 / F7 转出克制 / F8 引用克制，
外加 K6 专项：**意图与实证是否分离**（定稿的「打算」没有冒充实测结论）。

### D4 落盘准备（自动）

按 `ai/project-rules.md` §6 列出：预计文件清单（含每文件变更摘要）· 风险 · 验证方式 ·
建议 commit message · 版本决定（单条沉淀 = PATCH；≥2 条或成批 = MINOR，见 project-rules §2.4）。

### G-C 提交确认（人工门，必须问）

> 「确认落盘并提交？将写入：<文件清单>。commit：<信息>。push 另行确认。」

### D5 写入 + 校验 + 提交 + 收尾（自动）

1. Write 全部文件（UTF-8 无 BOM；正文用 Write 工具，不用 bash echo 重定向）
2. `powershell -ExecutionPolicy Bypass -File scripts/check-markdown-clean.ps1 knowledge` —— 必须通过
3. `git add <显式路径>`（**绝不 `-A`**）
4. commit；push 单独确认后执行，看 GitHub Project Check 绿
5. 模式回填单独 commit（`knowledge: PAT-VIS-xxx 回填 <项目> 实证`）——回填与沉淀分属两类变更，留痕分开
6. 重建查看器：`PYTHONUTF8=1 python .claude/skills/kb-viewer/scripts/build_viewer.py`（技能已建时）
7. 更新 `.ai/session-handoff.md`（本地文件，不提交）
8. 对照 K6 完成判据汇报：sources.md 有 OWN 行 · Case 含实证段 + 排除记录 ·
   既有模式回填已落（或明确无命中）· 用户已评审 · CI 绿

**草稿模式**：任一时刻用户说「先只出草稿」→ 在 G-B 后直接收尾（写 handoff 不写库）。

## 5. 写入风险

- D0–D3 **默认零 Write**（全部产出在对话内）；G-C 批准前不写任何文件。
- 写入范围仅限：`knowledge/sources.md`、`knowledge/cases/CASE-own-*.md`、
  `knowledge/patterns-*.md` / `knowledge/principles.md`（仅模式回填追加实证记录）、
  `VERSION` / `CHANGELOG.md`（版本号随入库批次）、`.ai/session-handoff.md`（本地）。
- 红线（对齐模板附 2，重申）：截图 / 设计稿 / 品牌资产即使第一方也不入库；
  决定不回写（采纳 / 排除决定留源项目 RA）；源项目本机路径不入库。
- 乱码防线：脚本调用带 `PYTHONUTF8=1`；写文件一律 Write 工具；`check-markdown-clean.ps1` 兜底。

## 6. 续接要求

- 中断于 G-A–G-B：更新 `.ai/session-handoff.md`（本地）记录：目标项目、当前阶段门、
  草稿三件套位置（对话内）、待确认项。
- 中断于 D5（已写未提交）：记录已写入文件清单与未完成的 commit / push 状态。
- 完整跑完：handoff 记录 commit 哈希与 K6 完成判据核对结果。

---

## 附录 A：SRC-OWN 登记行模板

```markdown
| `SRC-OWN-00N` | 自有实现 \ <维度> | <项目名>（<owner>/<repo>），本族群 | <repo URL，或「内部仓（路径口头补）」> | C | 本族群自有实现，文本观察与令牌值可入仓；设计稿 / 截图 / 品牌资产不入库 | YYYY-MM-DD（首次登记，自有仓可访问） | candidate | 已核验：可访问 |
```

> 维度取值示例：视觉布局 / 交互流程 / 组件表单 / 知识库工作台 / 客服工作台（与既有登记行维度词一致）。
