# TEMPLATE-UPGRADE：UI 知识两仓分工补「下行引用」方向（收集层仓进入参考分析 scope）

> 来源：web-ui-knowledge-base（emily8421/web-ui-knowledge-base）派生项目回流
> 状态：已归档——已采纳（模板 v1.86.13 CHANGELOG「Batch 2 并入同版」落地 7 文件，issue #698 CLOSED COMPLETED 2026-12-19）；本项目 v1.88.4 同步（2026-12-29）已带回内容且锚点实查在位
> 目标版本：v1.86.13（已落地）
> Release impact：patch
> Release strategy：单 PR 合入；命令 / 提示词层的执行层追加列为可选 Batch 2，由维护者裁决是否并入同版

## 1. 动机（去项目化）

`template-docs/ui-knowledge/README.md` §9.1 已定义「核心层 ↔ 项目族群自建的收集层仓库」两仓分工与向上回流通道（回流内容 / 回流边界 / 上浮通道三件事），并明确收集层仓「建不建、建在哪里由项目族群自行决定，不在模板同步范围」。但两仓分工目前只有向上方向：**收集层仓收录的 reviewed 候选池对下游不可见**。

具体缺口：派生项目做前端参考分析时，现行规则的 scope 读取只指向核心层四件（ui-knowledge README / visual-patterns / interaction-patterns / source-registry）；当项目所属族群建了收集层仓并已积累收录，规则层面没有任何一条让 AI 去查它。结果是：AI 在无项目参考时退回 `ai/document-lifecycle-rules.md` §5.2.1 与 `ai/doc-standards/ui-prototype-strategy.md` §5 的「行业惯例基线」按通用惯例做设计——恰是知识层机制要避免的行为（有已收录、已评审的设计参考却不查询，输出与主流脱节的设计）。

本提案补一个**可选的下行引用规则**：项目声明了族群收集层仓时，参考分析的 scope 读取包含该仓，并遵守与核心层一致的引用与证据纪律。不改变「建不建由项目族群决定」的自由——未声明收集层仓的项目行为零变化。

### 1.1 与既有规则的关系（去重）

| 既有规则 | 关系标签 | 说明 |
|---|---|---|
| ui-knowledge README §9.1「回流内容 / 回流边界 / 上浮通道」 | 互补不重复 | 已有向上回流三件事；本提案补向下引用方向，引用纪律复用其证据体系，不另立 |
| ui-knowledge README §4.3（REC 条目由收集层仓承接） | 指向 | 不改变 REC 承接口径，仅让收集层仓既有记录可被下游引用 |
| `ai/document-lifecycle-rules.md` §5.2.1 主链与 UI-G 门 | 互补不重复 | 不新增阶段 / Gate，只在知识来源指针句扩一个可选读取对象 |
| `ai/commands/ui-prototype-exploration.md` + `ai/prompts/docs/22-ui-prototype-exploration.md` | 机制不同 | 执行层本轮不改（Batch 2 候选）；必读已指向 README，规则经其传导 |
| `ai/doc-standards/ui-prototype-strategy.md` §5 默认基线表 | 对象不同 | 基线表管「无参考时给什么」，本提案管「有收集层仓时先查什么」；新注是基线表的前置分支 |
| `ai/doc-standards/frontend-interaction.md` §5 checklist | 同型 | 单行 checklist 项，v1.86.12 已有「§5 单行 = patch」先例 |
| `ai/doc-standards/project-rules.md` §4 字段规范 | 互补不重复 | 新增可选声明字段，不加必填检查项 |
| `template-docs/capability-packages.md` 知识治理机制（MECH-KNOW） | 合并入 | 引用与登记复用既有知识治理生命周期，无新机制 |

## 2. 拟改（5 处，均为已在 `template-sync.json` 清单内的既有文件，内容级修改）

### 2.1 `template-docs/ui-knowledge/README.md` §9.1

「项目回流三件事」（回流内容 / 回流边界 / 上浮通道）后追加第 4 项「**下行引用**」：

> 项目族群自建收集层仓并在派生项目 `ai/project-rules.md` §2 声明后，该族群内派生项目的参考分析（UI-G-002 前的 scope 读取）范围除本目录（核心层）外，含该收集层仓：引用其记录 ID 与证据等级，遵守与本文件一致的证据纪律（D 级只作发散等）。查询方式：本地克隆 + `git pull` 刷新后读其 `knowledge/index.json`（机器可读索引）定位，按 file 字段精读对应记录；无本地克隆时以 GitHub raw / `gh api` 按需抓单文件兜底。收集层仓不在模板同步范围，模板只约定引用与查询纪律，不约定其内部结构。

### 2.2 `ai/document-lifecycle-rules.md` §5.2.1「前端参考分析」知识来源指针段

追加半句：「项目声明了族群收集层仓时（声明位置见项目 project-rules §2），scope 读取含该仓。」

### 2.3 `ai/doc-standards/ui-prototype-strategy.md` §5 默认基线表

表后加注：「项目声明了族群收集层仓时，基线应先以该仓命中记录（含证据等级与适用边界）为依据；行业惯例基线仅在其无命中或未建仓 / 未声明时使用。」——基线表管「无参考时给什么」，本注管「有收集层仓时先查什么」，二者为前置分支关系。

### 2.4 `ai/doc-standards/frontend-interaction.md` §5 审计 checklist

追加 1 行（与 v1.86.12「§5 单行清单项 = patch」同型）：

> - 项目声明了族群收集层仓时，参考分析是否已将其纳入 scope 读取并引用命中记录 ID（未建仓 / 未声明则本项不适用）。

### 2.5 `ai/doc-standards/project-rules.md` §4 §2

增加可选声明字段的规范：「族群收集层仓声明」——无则写「无」；有则记仓名（owner/repo）、收录范围、消费入口、**本机克隆路径**（机器私有路径，口头补，不入库——与各族群既有「上游语料本地克隆」惯例同口径）与使用纪律。**不进初始化必填检查清单**（保持可选，向后兼容）。

### 2.6 消费通道机制（「怎么查」的可执行流程与取舍依据）

规则落地后派生项目 AI 的实际查询路径，按优先级（随 §2.1 文字落入 README，本节为提案内的取舍说明）：

1. **本地克隆为主通道**：派生项目 AI 到声明登记的本机克隆路径执行 `git pull --ff-only` 刷新后，读取 `knowledge/index.json`（条目 ID / 标题 / 等级 / 状态 / 场景标签 / 文件指针）定位，再按 file 字段精读对应记录。同族群共享一份克隆即可，不每仓各克隆；pull 失败（网络 / 冲突）时用本地既有副本继续，并在产物中标注「快照可能滞后」。
2. **远端兜底**：无本地克隆、路径不可达时，用 GitHub raw / `gh api` 按需抓单文件（先 `knowledge/index.json`，再目标记录文件）；不整仓下载。
3. **不做数据库 / 查询服务**：收集层仓为纯文档仓（零运行时），知识条目为 Markdown 文本，AI 对结构化文件的「索引 + 按需精读」消费优于 API 查询；包 / API 分发仅当出现程序化消费方（如设计令牌 JSON）时另行评估。
4. **不用 submodule / 版本钉定**：收集层仓是持续更新的参考材料而非构建依赖——钉版本会造成高频更新噪音；主流知识库 / 手册类仓均为独立 clone + pull 消费，无 submodule 先例。

依据：设计系统知识内容（Ant Design / GOV.UK / Material 文档）均为仓内 Markdown 直读，下游消费 = clone + pull；包分发（npm 令牌包等）只用于程序化消费的结构化产物；AI 知识供给的效率排序为本地文件读 ≫ 远端网络读（延迟 / 可靠性 / 沙箱限制）。

### Batch 2（可选，维护者裁决）

`ai/commands/ui-prototype-exploration.md` 与 `ai/prompts/docs/22-ui-prototype-exploration.md` 的 scope 读取语句追加「及项目声明的族群收集层仓」。规则经 §2.1 落地后已可传导至执行层，故列为可选；若维护者认为执行层需要显式提及，可并入同版。

## 3. 版本影响

- 预判 **patch**：5 处全部是既有同步文件的**内容级**修改，`template-sync.json` 不动（零新增文件条目）；消费通道机制随 §2.1 文字同仓落地，不新增文件。
- 直接先例：v1.86.12 对 frontend-interaction §5 追加 1 行 checklist 记 patch。
- 新增的 project-rules 声明字段为可选字段，不进初始化必填清单、不强制，对未声明收集层仓的派生项目行为零变化（向后兼容）。
- 升 minor 的触发条件（留维护者裁决）：① 声明字段定为 UI 类项目必填（进初始化必填检查清单）；② 新增独立模板文件（如收集层声明专用骨架）；③ 决定把 Batch 2 并入同版且涉及新文件。

## 4. 影响面

- 下行同步覆盖 5 个已在各派生仓清单内的文件；未声明收集层仓的派生项目行为不变。
- 无脚本、无 CI、无自检断言变更；`check-template.sh` 现有断言不受影响（ui-knowledge 结构断言只守核心层四件的内容结构，本提案仅在 README §9.1 追加一节文字）。

## 5. 验证方式

- 模板仓 PR 内跑 e2e 回归（`check-template.sh` / `e2e-sync-check.sh` 按发版口径取舍）。
- 派生仓下次下行同步后 diff 核对 5 处落地。
- 行为验证：在任一已声明收集层仓的 UI 型派生项目跑一次 ui-prototype-exploration，确认参考分析 scope 读取覆盖收集层仓，且 UI-G-002 产物引用其记录 ID 与证据分级矩阵。

## 6. 来源仓先行落地（参考事实，非本提案改动内容）

来源派生仓已完成收集层仓的供给侧建设，可作维护者评估「收集层仓实际可用性」的参考：第一方设计沉淀通道（K6 场景 + 沉淀模板 + 独立技能 + `SRC-OWN-*` 自有实现来源前缀）、只读总览查看器（单文件静态 HTML 生成）、既有四类记录与 A–D 证据分级模型。详情见来源仓仓库；此节仅陈述事实，不构成本提案的改动内容。
