# DOMAIN-TEMPLATES（领域模板可选中间层）

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

## 0. 定位声明（先读这段）

本文件说明「领域模板（domain template）」作为**可选中间层**的方法论定位。它不改变模板主线治理。

- **主线治理仍为两层**：母模板（`ai-project-template`）↔ 派生项目。绝大多数项目**直连母模板**，不经过领域模板。
- **三层是可选增强**：只有当**多类同类项目需要共享一组领域标准件**时，才在母模板与具体项目之间插入一层领域模板。
- **领域模板层：机制已实证、自动化待评估**：三层继承机制的设计源头 `_governance/_proposals/TEMPLATE-UPGRADE-domain-template-inheritance.md` 状态为部分落地——Batch 2（建仓 + scaffold MVP）**已落地**（agent-system-template 实仓：2026-07 建仓、2026-09-10 完成 v1.75.0 根级 `domain/` 迁移、`--domain-template` 同步至母仓 v1.86.10，registry 实查；本句 2026-12-28 订正）；Batch 3 多级同步自动化与 Batch 4 仍**未落地**；Batch 3 的版本保留机制（C-004）已于 v1.47.0 落地（见 §6 / §8）。本文件先固化方法论定位，其余机制产物随后续 Batch 补齐。
- **现有派生项目无需迁移**：本文件不要求任何已存在的两层派生项目改变形态。
- **非强制**：没有任何项目必须经过领域模板。

> 简言之：读到「领域模板」时，请把它理解为「**需要时才插入的可选层**」，而不是「两层模型被推翻」。

## 1. 三层模型

```text
母模板 ai-project-template（base template，通用方法论）
  │
  ├─ 默认主路径（直连）──→ 普通派生项目
  │                        web / CLI / 数据管道 / 研究原型
  │                        （现有派生项目均为这条路径）
  │
  └─ 可选增强（领域层）──→ 领域模板（如 agent-system-template）
                            │   继承母模板通用方法论 + 叠加领域标准件
                            └──→ 领域派生项目（如某 agent 业务系统）
```

两层模型（母模板 → 派生项目）是默认主路径，三层模型（母模板 → 领域模板 → 项目）是它在「需要共享领域标准件」时的可选扩展。两层是三层的「直接派生」特例，二者不冲突。

**本文使用的术语**（glossary 仅收录「领域模板」一条并指向本文件，其余在此定义）：

| 术语 | 定义 |
|---|---|
| 母模板 / base template | `ai-project-template` 自身，提供跨项目通用方法论，不承担任何领域的全部细节。 |
| 领域模板 / domain template | 继承母模板通用方法论、再叠加某一类系统专用标准件的可复用模板（如面向 agent 系统的 `agent-system-template`）。 |
| 普通派生项目 | 直连母模板派生的项目（web / CLI / 数据 / 研究原型等通用项目）。 |
| 领域派生项目 | 从某个领域模板派生、填入业务事实的具体项目。 |
| `TEMPLATE-BASE.md` | 领域模板的溯源文件，记录继承自母模板的 base version 与来源（**当前为约定，产物尚未生成，见 §5**）。 |

## 2. 何时该用领域模板（判定标准）

### 2.0 领域层生命周期总览（一页图）

领域层全生命周期一条线看全（各阶段入口 / 出口判据见其责任文件）：

```text
普通派生（直连 L1，积累实例）
   └─ 同方向预期多项目 → 候选观察登记（本节台账表；例证 = 项目名 + 形态一句话 + 日期）
        └─ 例证 3-5 例 → 正式 TEMPLATE-UPGRADE 提案，过本节三条件
             ├─ 不达标 → 维持观察 / 形态 profile 兜底（§5.5 形态与领域判分）
             └─ 达标 → A20 建 L2（母模板结构 + domain/ + ai/domain-rules.md）
                  └─ L2 演进（自有 VERSION / CHANGELOG / scaffold / 自检）
                       ├─ L3 派生（读 L2 的 domain/scenarios.md 剧本；L3 = L2 结构 + 项目产出）
                       └─ 回流分级（§4 touch-set 判据）
```

**判分线（形态先行、领域后置）**：web-fullstack-profile 等形态 profile 随 files_all 下发全部项目，够用不建领域模板（§5.5）；只有三条件达标才建仓。Agent 类已建 L2（agent-system-template）；Web / App / 工具类在观察台账（本节表）。

**阶段责任文件指针**：判定与候选观察 = 本节；建仓操作 = `template-docs/scenario-guides.md` A20 + `/run domain-template-lab`；同步与回流 = §4 / §5.5；领域规则基线 = `ai/doc-standards/domain-rules.md`。

只有**同时**满足以下条件，才考虑插入领域模板层；否则直连母模板：

1. **服务多个同类项目**：预期有多个同类系统会复用同一套规范（不是单个项目）。
2. **需要自己的版本 / scaffold / 自检**：该领域的标准件需要独立演进、独立版本化、独立完整性自检。
3. **需要共享一组领域标准件**：存在母模板不应承担、但该领域多个项目都需要的内容。

典型例子：agent 类系统需要 **tool 权限矩阵、memory / state 模型、trace / replay、agent eval、human-in-the-loop** 等标准件——这些若塞进母模板，会增加所有非 agent 项目的负担（见 inheritance 提案 §1）。因此适合作为 `agent-system-template` 领域模板。

反例：单个 web 应用、单个 CLI 工具、单个数据脚本——**直连母模板**即可，不必为此建领域模板。

Web App scaffold 也不自动等于领域模板。复杂 Web / 全栈交互项目先使用 `template-docs/profiles/web-fullstack-profile.md` 与 `template-docs/profiles/web-app-scaffold-experiment.md` 做普通项目或独立实验仓验证；只有当多个同类 Web 项目共享领域标准件、独立版本和自检需求时，才进入领域模板评估。

**候选观察（三条件前的例证积累档位）**：未达上述三条件的领域方向，可先经提案收件箱登记「候选观察」，随真实项目积累例证；例证须「项目名 + 形态一句话 + 登记日期」齐备方计入计数（仅代号占位不计入）。积累 3-5 例后，另起正式 TEMPLATE-UPGRADE 提案按三条件评估。观察登记不构成任何评估结论，不建仓库、不改两层主线与同步语义。

**候选观察台账**（计数规则同上段；2026-12-28 起表格化登记）：

| 领域方向 | 状态 | 登记日期 | 例证清单（项目名 + 形态一句话 + 日期） | 计数 |
|---|---|---|---|---|
| Agent 类 | 已建 L2（agent-system-template） | —（先于候选观察机制） | agent 类系统；L3 实例 my-agent（v0.3.0 派生，同步试点随下次真实需求——2026-12-28 拍板） | — |
| Web 类系统 | 观察中 | 2026-09-09（来源提案 issue #451） | zhiyan-digital-cs-platform（数字客服平台：管理后台 + 客户 H5 双端，2026-09-09）；flowkit / lumen 为代号位，形态细节待补 | 1 实证 + 2 代号位 |
| App 类（移动端） | 观察中 | 2026-12-28（维护者拍板登记，无承诺语义） | （暂无例证） | 0 |
| 工具类（CLI） | 观察中 | 2026-12-28（维护者拍板登记，无承诺语义） | （暂无例证） | 0 |

## 3. 三层职责边界

完整定义见 `_governance/_proposals/TEMPLATE-UPGRADE-domain-template-inheritance.md` §4.1 / §4.2 / §4.3，本节为结论摘要，不复制正文：

| 层 | 职责 | 不承担 |
|---|---|---|
| 母模板 | 跨项目通用能力：文档链路 `docs/00-09`、AI 行为规范 `ai/`、会话续接、提案 / 版本治理、通用验证、模板同步与自检 | 任何领域的全部细节（如 agent memory 模型、工具权限矩阵） |
| 领域模板 | 继承母模板通用方法论 + 叠加该领域专用标准件；可维护自己的版本 / CHANGELOG / 领域 scaffold / 自检 | fork 母模板规则后长期漂移；不应把业务事实写进自身 |
| 领域派生项目 | 填入业务事实：业务需求、真实工具 / 数据 / 账号权限 / 部署环境、领域知识、验收用例 | 不得把业务事实回写母模板或领域模板；只有可通用改进才经提案回流 |

## 4. 同步 / 继承关系

领域模板在同步链路上有**双重身份**：

| 相对谁 | 身份 | 说明 |
|---|---|---|
| 相对母模板 | **下游**（接收方） | 领域模板通过 `scripts/sync-template.sh` 从母模板吸收通用方法论更新，与普通派生项目相同 |
| 相对领域派生项目 | **上游**（同步源） | 领域派生项目从领域模板同步方法论 + 领域标准件 |

回流因此是**两级**：领域派生项目的可通用经验 → 先回流领域模板（领域部分）；领域模板沉淀的、可跨领域的通用经验 → 再回流母模板。回流仍走 `ai/commands/submit-proposal.md` / `submit-feedback.md`（跨仓库开 issue，免 fork）。

**回流分级判据（touch-set，2026-12-28）**：以同步清单为客观分界——改动涉及 `template-sync.json` 任一清单（files_all / files_domain / files_ordinary）内文件 → 属母模板通用层，L2 提炼去项目化后经提案通道上浮 L1（头部标来源标识）；仅涉 `domain/*`、`ai/domain-rules.md`、`domain-template-sync.json` 等 L2 自有件 → L2 自治吸收，不上浮。判断依据 = 机器事实源（同步清单）；提案须注明触碰文件清单供 triage 复核。

### 4.1 领域派生项目场景剧本

每个领域模板必须维护自己的 **L2→L3 场景剧本入口（L2-to-L3 playbook）**，例如：

```text
domain/scenarios.md
```

母模板提供通用骨架 `template-docs/maintainer/domain-derived-scenarios-template.md`，领域模板可复制为上面的入口后再填入领域事实、领域脚本和领域自检项。母模板仍只提供三层边界、初始化要求和检查口径；不承载 agent / OCR / IoT 等具体领域派生项目的创建、同步、整理、自检、回流和发布后下游同步细节。领域派生项目应从对应领域模板读取该剧本，而不是要求母模板脚本直接处理领域 overlay。

该剧本最少覆盖：

1. 适用性判断：什么时候直连母模板、什么时候走本领域模板、什么时候不适用。
2. 创建领域派生项目：过渡期组合流程、成熟期 profile / 领域脚本、初始化后必填事实。
3. 同步领域模板更新：dry-run / commit、覆盖范围、copy-if-missing、永不覆盖项。
4. 初始化后整理与领域自检：领域 docs / rules / checklist 填写顺序、advisory / gate 强度。
5. 领域派生项目日常开发：哪些母模板 A 场景照常适用、哪些任务必须读取领域 overlay。
6. L3→L2 回流：领域专属经验回流 L2；跨领域通用经验由 L2 提炼后回流 L1。
7. 领域模板发布后的下游同步：L2 版本发布、领域 L3 同步、运行记录和验证摘要。

> **当前脚本能力边界（重要）**：`scripts/sync-template.sh` 与 `scripts/check-derived-sync.sh` 按「模板侧 ↔ 派生侧」**两端**校验。自 v1.47.0 起，领域模板作为母模板下游 sync 时可用 `sync-template.* --domain-template`（或仓库存在领域版 `TEMPLATE-BASE.md` 时自动启用）保留领域模板自身 `VERSION`/`CHANGELOG`，并维护领域版 `TEMPLATE-BASE.md`（见 §6）；自 v1.58.0 起，同步脚本会把母模板 `CHANGELOG.md` / `CHANGELOG-PLAIN.md` 映射到派生侧 `upstream/CHANGELOG.md` / `upstream/CHANGELOG-PLAIN.md`，作为只读继承参考。**多级同步自动化（领域模板作为领域派生项目上游的中间同步节点链路）仍属 inheritance 提案 Batch 3，尚未落地**；在它落地前，领域模板的上下游同步沿用两端流程，不引入多级自动化。

**L2→L3 下行同步（过渡期标准流程，2026-12-28 成文）**：多级自动化落地前，领域派生项目从 L2 接收领域 overlay 按此两端流程执行——

- 前置：L2 仓 `domain-template-sync.json` 为唯一下发清单（机器事实源）；L3 持有领域派生 lineage 的 `TEMPLATE-BASE.md`。
- 流程：L3 侧建同步分支 → 按清单覆盖同步（`domain/` 为 L2→L3 覆盖同步区，L3 不得直改）→ 校验（`check-derived-sync` 领域分支如适配）→ PR 评审合并 → 运行记录留痕。
- 边界：L1 不直接触碰 L3、L3 不直连 L1（跨层回流按 §4 touch-set 分级）；本流程不预建自动化脚本，自动化评估仍归 inheritance 提案 Batch 3。
- 首轮实战：my-agent 试点（2026-12-28 拍板：随下次真实需求执行；试点后按实况把本条升级为经验证 SOP）。

## 5. 三层布局模式（v1.75.0 定型）

> 来源提案 `_governance/_proposals/TEMPLATE-UPGRADE-domain-layout.md`（2026-09-10，C-001~C-005 全按 AI 建议裁决）。布局原则：三层各归其位——L1 纯通用、L2 = 母模板结构 + 唯一领域目录、L3 = L2 同步结构 + 项目产出；根目录保持简洁，链路看目录即可辨认。

### 5.1 L2 领域模板标准布局

```text
<domain>-template/                ← L2 领域模板仓
├─ ai/  template-docs/  scripts/  docs/ ...   ← 母模板同步结构，原样不动
├─ ai/domain-rules.md             ← 领域规则种子（唯一例外于 domain/，见本节末）
├─ domain/                        ← ★ 唯一领域目录（L2 自有，L1 同步永不触碰）
│  ├─ README.md                   ← 领域定位 + 导览 + 与 TEMPLATE-BASE scope 对应
│  ├─ standards/                  ← 领域标准件（如 agent：tool 权限矩阵 / memory / eval / trace / HITL 骨架）
│  ├─ scenarios.md                ← L2→L3 场景剧本（从 §4.1 骨架实例化）
│  ├─ scaffold/                   ← 领域派生项目生成件 / checklist
│  └─ checks/                     ← 领域自检（成熟后启用）
├─ TEMPLATE-BASE.md               ← 领域版溯源（Domain standards scope ↔ domain/ 内容对应）
└─ VERSION / CHANGELOG ...        ← 领域自有（--domain-template 已保留）
```

规则：

- `domain/` 是**保留名**（登记于 `ai/global-rules.md` §5 根级命名空间）：L2 与领域派生项目专属可选目录，母模板与普通派生项目不使用。
- `domain/` 与 `ai/domain-rules.md` 归 L2 自有：不进母模板同步清单，受 `scripts/check-derived-sync.sh` + `.ps1` 保护（v1.75.0 起保护清单含 `domain/*`）。
- 必须根级，不得并入 `template-docs/<domain>/`——L2 仓内 `template-docs/` 是母模板覆盖同步区，领域自有内容放覆盖区会混淆所有权。
- `ai/domain-rules.md` 是 `domain/` 的唯一例外领域件：规则文件必须活在 `ai/` 规则层才能被 AI 入口路由（v1.60.0 机制），按 `ai/doc-standards/domain-rules.md` 基线生成。

### 5.2 L3 领域派生项目标准布局

```text
<project>/                        ← L3
├─ ai/  template-docs/  scripts/ ...   ← 通用方法论（母模板经 L2 下行）
├─ domain/                        ← L2→L3 覆盖同步区（标准件 + 剧本 + scaffold，随 L2 同步清单下行）
├─ docs/  project/  tasks/        ← 项目产出（自有）
└─ ai/project-rules.md            ← 项目事实种子（含领域规则的项目化实例）
```

- L3 **不设** `ai/domain-rules.md` 种子：规则分层为通用 / 领域专属 / 项目专属三层，领域规则到 L3 落入 `ai/project-rules.md` 项目化，不产生第三份领域规则文件。
- L3 的 `domain/` 相对 L2 是覆盖同步区，不得直改；领域件的项目化改写走项目自有文档（`docs/`、`ai/project-rules.md`）。

### 5.3 L1 母模板布局与边界

- 母模板根目录**不出现任何领域目录**；领域机制件按功能归位（规范基线在 `ai/doc-standards/`、命令与 prompt 在 `ai/commands/` + `ai/prompts/maintainers/`、机制在 scripts / `template-sync.json`），并统一登记于 §5.4 索引表。
- 新增领域机制件必须登记进 §5.4 索引表（文档约定，不加自检断言——避免过度治理）。

### 5.4 母模板领域机制件索引表

| 文件 / 位置 | 角色 | 下行 |
|---|---|---|
| `template-docs/profiles/domain-templates.md`（本文件） | 方法论定位 + 布局模式（§5）+ 索引表 | files_all |
| `template-docs/maintainer/domain-derived-scenarios-template.md` | L2→L3 剧本骨架（领域无关） | files_domain |
| `ai/doc-standards/domain-rules.md` | 领域规则基线（任何领域通用的种子规范） | files_domain |
| `ai/commands/domain-template-lab.md` + `ai/prompts/maintainers/23-domain-template-lab.md` | AI 实验入口 | files_all |
| `scripts/sync-template.*` / `check-derived-sync.*` 内 `--domain-template` / `files_domain` 分支 | 同步机制本体 | 脚本随清单 |
| `_governance/ai-records/project-registry/` Type / Upstream 字段 | 谱系索引（维护者侧） | 不下行 |

### 5.5 多领域扩展语义（一仓一领域）

- **扩展单元是仓库，不是目录**：一个领域 = 一个独立 L2 仓；`domain/` 语义为「本仓的那个领域」。领域数量增长 = L2 仓数量增长，仓内结构不随领域数量变化。
- **领域身份三标识**：仓库名（如 `agent-system-template`）、registry `Type` / `Upstream` 字段、`TEMPLATE-BASE.md` 的 `Domain standards scope`。目录名统一是可识别模式的来源（类比各仓 `docs/` 内容不同但目录名统一）。
- **L1 不随领域数量膨胀**：§5.4 机制件全部领域无关参数化（基线管「任何领域的种子长什么样」、剧本骨架管通用环节、机制按仓识别角色）；各领域标准件永不进 L1。
- **形态（profile）与领域（domain）判分**：`web-fullstack-profile` 等形态 profile 管工程形态通用约束，随 files_all 下行给全部项目；只有满足 §2 三条件才建领域模板。多数「Web 项目」走母模板 + 形态 profile；Web 类领域模板面向「Web 产品线族群」。
- **跨领域项目**：单继承是当前边界——L3 只有一个直接上游，选主领域 L2（标准件更重者），另一边靠形态 profile 兜住通用约束；「多领域叠加 / 多重继承」不设计，待真实第 2 例出现再评估。
- **领域间共享标准**：不做 L2↔L2 横向同步（横向依赖是漂移之源）；共享信号即「跨领域通用」，走两级回流上浮（L2 提炼 → 提案 → L1 收编，各 L2 下次同步获得）。链路严格单向：L1 → L2 → L3，回流只向上。

## 6. `TEMPLATE-BASE.md` 约定

领域模板应在仓库根维护一个 `TEMPLATE-BASE.md` 溯源文件，至少记录：

- 继承自哪个母模板（仓库名 + 远端）。
- 继承时的母模板 base version（对应母模板 `VERSION`）。
- 本领域模板叠加的标准件范围。

> **状态：机制已落地（v1.47.0，C-004；v1.57.4 补齐 `CHANGELOG-PLAIN.md` 归属；v1.58.0 补 `upstream/` 继承参考）**。普通派生项目由 `scripts/new-project.sh` / `scripts/sync-template.* --preserve-project-version` 生成**精简版** `TEMPLATE-BASE.md`（`Lineage type: ordinary derived project`，只记母模板继承版本）；领域模板由 `scripts/sync-template.* --domain-template` 生成 / 维护**领域版** `TEMPLATE-BASE.md`（`Lineage type: domain template`，额外记 `Domain standards scope` 领域标准件范围；首次生成留 TODO 占位由维护者填，后续 sync 保留）。普通派生项目和领域模板的根 `VERSION`、`CHANGELOG.md`、`CHANGELOG-PLAIN.md` 均归自身所有，模板同步不覆盖；母模板继承版本号见 `TEMPLATE-BASE.md`，母模板发布说明参考见同步生成的 `upstream/CHANGELOG.md` / `upstream/CHANGELOG-PLAIN.md`。`check-derived-sync.*` 按 `Lineage type` 识别角色，领域版额外校验 `Domain standards scope`，并校验 upstream changelog 继承参考对。两条线互不混用：不得把普通派生精简版套用到领域模板，反之亦然；`--preserve-project-version` 与 `--domain-template` 互斥。

> **领域 rules 层（v1.60.0）**：领域模板仓额外维护 `ai/domain-rules.md` 种子（领域通用但跨项目的标准件骨架，如 agent 系统的工具权限矩阵 / memory 模型 / eval / trace / HITL），按同步下来的 `ai/doc-standards/domain-rules.md` 规范基线（走 `template-sync.json` 的 `files_domain` 组，仅领域路线接收）生成。`ai/domain-rules.md` 不进 `template-sync.json`、不同步、受 `scripts/check-derived-sync.sh` + `.ps1` 保护，由领域仓自行治理。普通派生项目不接收 `ai/doc-standards/domain-rules.md`，也不生成 `ai/domain-rules.md`。规则分层原则见 `ai/global-rules.md` §5。

## 7. 操作入口（怎么创建领域模板）

创建领域模板的**操作步骤**见 `template-docs/scenario-guides.md` **A20「领域模板派生」**（含：判定是否为领域模板、内置 vs 独立仓、Phase 0 预检、创建命令、初始化待办）。本文件只讲方法论定位，不复制 A20 的操作步骤。

AI 可执行实验入口为 `/run domain-template-lab`（见 `ai/commands/domain-template-lab.md` 与 `ai/prompts/maintainers/23-domain-template-lab.md`）。该入口只服务领域模板独立试验线：AI 自动判定当前仓库是母模板、派生领域模板、领域派生项目还是普通派生项目，先输出计划和写入范围，用户确认后才在目标领域模板仓库生成实验资产。

边界：`domain-template-lab` 不接入 `git-guide.md` §5 的普通派生项目同步主路径，不修改母模板 `sync-template` 语义，不让领域派生项目直接同步母模板。母模板只提供实验启动器和方法论边界；领域 scaffold、领域同步清单、领域自检、L2→L3 场景剧本和领域回流 SOP 应在独立领域模板仓库内试验。

## 8. 状态与演进

本文件对应 inheritance 提案的落地节奏：

| Batch | 内容 | 状态 |
|---|---|---|
| Batch 0 | Web 类领域模板候选观察登记（例证积累中，见 §2 候选观察） | 已登记（2026-09-09，提案 issue #451）；不建仓库、不改三层主线与同步语义 |
| Batch 1 | 三层继承机制设计 + **方法论文档化（本文件）** | ✅ 本文件落地；机制产物待后续 |
| Batch 2 | 创建独立 `agent-system-template` 仓库 + 领域 scaffold MVP + `TEMPLATE-BASE.md` | ✅ 已落地（agent-system-template 实证：2026-07 建仓 / 2026-09-10 v1.75.0 布局迁移 / `--domain-template` 同步至 v1.86.10；2026-12-28 状态订正） |
| Batch 3 | 领域模板自检、同步链路、多级同步自动化评估 | 部分落地：版本保留机制（C-004）已于 v1.47.0 落地——`sync-template.* --domain-template` 保留领域模板 `VERSION`/`CHANGELOG` 并维护领域版 `TEMPLATE-BASE.md`，`check-derived-sync.*` 识别领域角色；母模板已提供 `domain-template-lab` AI 实验入口；多级同步自动化与具体领域资产仍待独立仓库试验 |
| Batch 4 | `new-project --profile <domain>` / 领域模板发布回流 SOP | 待办（需至少一个真实项目试用后再评估） |

领域模板层在至少一个真实项目试用、Batch 2-3 落地成熟后，再评估是否提升主线地位（如写进 `template-methodology.md` §5）。当前以本可选增强文档为准。

> 布局模式（`domain/` 保留名、三层布局、多领域扩展语义、母模板机制件索引表）已于 v1.75.0 经 `_governance/_proposals/TEMPLATE-UPGRADE-domain-layout.md` 落地，见 §5。
