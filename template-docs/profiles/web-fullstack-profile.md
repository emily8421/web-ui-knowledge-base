# Web Fullstack Profile + Walking Skeleton Gate

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

本文件定义复杂 Web / 全栈交互项目的轻量结构基线，是通用 System Skeleton Gate（见 `ai/implementation-lifecycle-rules.md` §3）的 **Web 特化扩展**。它不是具体技术栈脚手架，不要求母模板内置业务代码；它用于在派生项目进入首个业务功能 Sprint 前，在通用可运行系统框架（System Skeleton）基础上叠加确认 App Shell、目录边界、纵切验证和文件膨胀阈值等 Web 特化。

## 1. 适用范围

满足以下任一条件时，应在通用 System Skeleton Gate 基础上叠加本 Web App Structure Profile（Web 特化），或在 `ai/project-rules.md` §3 / `docs/05-tech-spec.md` 中写明豁免理由：

- 项目同时启用 `project/frontend/` 与 `project/backend/`，并存在前端调用后端 API。
- 交付物为 Demo / MVP / 产品，需要浏览器点击演示或人工走查。
- 前端包含多页面、多视图、多角色、多状态、表单、列表、搜索 / 问答、看板、管理后台或数据密集界面。
- Sprint 修改范围包含页面、组件、路由 / 视图切换、API client、状态管理或桌面端 / WebView 集成。
- 首个前端实现可能把多个业务能力堆进单个主应用文件或全局样式文件。

## 2. 非目标

- 不规定 React / Vue / Svelte / Next.js / FastAPI / Spring 等具体技术栈。
- 不要求一次生成完整产品目录或全部页面。
- 不替代 `docs/design/frontend-interaction.md`、UI 原型策略、`docs/08-dev-plan.md` 或 `docs/09-verification.md`。
- 不把示例目录写成所有项目的强制结构；项目可裁剪，但必须保留职责边界与验证入口。

## 3. Gate 通过条件

首个 Web 业务功能 Sprint 前，至少应完成以下检查：

| Gate | 最低要求 | 证据位置 |
|---|---|---|
| WSG-001 App Shell | 全局布局、导航 / 视图入口、加载 / 空态 / 错误态入口明确 | `docs/04-architecture.md` / `docs/design/frontend-interaction.md` |
| WSG-002 目录边界 | 页面、feature、组件、API client、state / hooks、样式 token、后端 API / service / model / tests 位置明确 | `docs/05-tech-spec.md` |
| WSG-003 Vertical Slice | 至少一个前端视图 → API client → 后端接口 → service / mock / persistence → smoke 验证路径 | `docs/08-dev-plan.md` / `docs/09-verification.md` |
| WSG-004 文件膨胀阈值 | 主应用文件、全局样式、单个页面 / service 超阈值时先拆分，不继续堆功能 | `docs/05-tech-spec.md` / `docs/08-dev-plan.md` |
| WSG-005 验证入口 | 前端构建 / lint、后端测试、API smoke、浏览器 smoke、关键 viewport / 权限路径有最小命令或人工步骤 | `docs/09-verification.md` |
| WSG-006 UI 链路对齐 | UI brief、experience brief、frontend-interaction、UI 原型策略与实现 Sprint 的关系明确 | `docs/design/*` / `docs/08-dev-plan.md` |

> 浏览器 smoke / CDP 探针**运行后**的假信号判读（隐藏 DOM 副本吞 focus、无头 Enter 不触发原生激活、重渲染焦点丢失与 disabled 快照、computed 声明 ≠ 生效值）见 `template-docs/templates/cdp-probe-pitfalls.md`；探针编写前设计核对仍以 WSG-005 验证入口与 `docs/09-verification.md` 为准。

## 4. 推荐目录边界（可裁剪）

```text
project/
├─ project/frontend/
│  └─ src/
│     ├─ app/          # App Shell、路由、全局 providers
│     ├─ pages/        # 页面 / 视图入口
│     ├─ features/     # 业务功能纵切
│     ├─ components/   # 可复用 UI 组件
│     ├─ api/          # API client，与 docs/07 API-ID 对齐
│     ├─ state/        # store / hooks / query keys
│     └─ styles/       # design tokens、布局变量、主题
├─ project/backend/
│  ├─ api/             # 路由 / controller，与 docs/07 API-ID 对齐
│  ├─ service/         # 业务服务
│  ├─ model/           # schema / DTO / domain model
│  ├─ repository/      # persistence / external gateway，可按项目裁剪
│  └─ project/tests/           # service / API / smoke tests
└─ project/tests/
   ├─ smoke/           # API / browser smoke
   └─ e2e/             # 可选端到端路径
```

项目可用其他命名，但应能回答：入口在哪里、业务纵切在哪里、API client 如何追溯到 `docs/07-api-spec.md`、状态与样式是否可复用、测试和 smoke 如何运行。

**目录树 → 划分依据映射**（上面的树不是随意推荐，每层都对应 `ai/global-rules.md` §5 的某条依据；换目录结构时先问依据是否仍成立）：

| 推荐目录 | 对应依据 | 映射说明 |
|---|---|---|
| `frontend/` 与 `backend/` 顶层分开 | 依据 1 部署 / 运行时边界 | 前后端构建产物、技术栈、发布节奏不同，各为独立部署单元 |
| `api/ service/ model/ repository/` | 依据 2 架构分层 | 传输 / 业务 / 数据访问 / 领域模型关注点分离，依赖单向向下 |
| `features/` 业务功能纵切 | 依据 3 业务特性纵切 | 同一功能改动聚合一处，不按技术角色横切散落 |
| `api/`（前端 client）+ `docs/07` API-ID 对齐 | 依据 4 契约单源 | 前后端共同认可的接口定义单一事实源，双端派生防漂移 |
| `tests/ smoke/ e2e/` 独立于源码 | 依据 5 开发生命周期 | 测试与源码变更原因、受众不同，分开存放 |

§4 末尾四问（入口 / 纵切 / API client 追溯 / 状态样式可复用）即依据 2/3/4/5 的提问式速查；派生项目按此口径在 `docs/05-tech-spec.md` 登记「本项目目录 → 依据映射表」。

## 5. 文件治理三层体系（职责表 → 结构检查 → 阈值信号）

文件膨胀治理按三层理解（规范与约束成对）：

```text
L1 职责表（源头规范，写之前）—— §5.1：每类文件「只准放 / 不准放 / 超出职责去哪」，写之前先查表
L2 结构检查（过程约束，提交时）—— §5.2：按内容拦分层违规（import 方向 / 禁止调用），不看行数
L3 阈值信号（兜底，事后）—— §5.3：行数超标 = 职责混居的可疑信号，处置入口 = 对照 §5.1 职责表拆分
```

行数是职责混居的**间接代理指标**：一个严格按职责写的文件行数自然落在阈值内；因果倒置（拿行数当「写得对不对」的判断器）永远只能事后补救。三层的关系：L1 告诉你往哪写，L2 在提交时拦明显放错的，L3 是漏网后的报警器。

### 5.1 文件职责表（L1，写之前）

每类文件一张三列小表（去项目化骨架，派生项目按本项目技术栈实例化并登记 `docs/05-tech-spec.md`）：

| 文件类型 | 只准放 | 不准放 | 超出职责去哪 |
|---|---|---|---|
| 传输层（api / controller / router） | 路由声明、参数解析校验、调业务层、异常→HTTP 映射 | 业务规则、SQL/ORM 调用、领域计算 | 业务进 service；持久化进 repository |
| 业务层（service / use case） | 业务规则、编排持久层、领域异常、跨模块协调 | web 框架 import（豁免须登记）、HTTP 语义、SQL | 传输关注点进 api 层 |
| 持久层（repository / gateway） | 接口契约、SQL/ORM 实现、事务边界 | 业务规则、web 框架 import | 业务判断回 service |
| 前端 API client 层 | 类型定义、单出口调用封装、契约派生产物 | UI 逻辑、状态管理 | UI 进 features；跨组件状态进状态层 |
| 前端 feature 域 | 该域 UI 组件、域 hooks、域内状态 | 跨域状态 setter、别域 UI 引用 | 跨域协调经回调交应用壳编排 |
| 样式文件 | 该视图布局与组件样式、token 引用 | 字面色值 / 未登记 token | 通用值进 tokens 单源 |
| 测试 / 冒烟 | 按域命名的测试、夹具 | 业务实现、重复夹具 | 公共夹具进共享支持件 |

职责表回答「放哪个文件、文件里放什么」；目录划分依据（`ai/global-rules.md` §5）回答「放哪个目录」——两级粒度互补，判断口径一脉相承（「这行代码因为什么而变？」）。

#### 主应用文件职责边界与业务下沉

主应用文件是职责表的一行特例（聚合文件），单列展开。主应用文件（前端 `App.*` / `src/app/*`、后端 `main` 入口、同等聚合文件）只承担：

§5 阈值回答「何时该拆」；本节回答「主应用文件只该放什么、新功能往哪里去」，从源头避免膨胀。主应用文件（前端 `App.*` / `src/app/*`、后端 `main` 入口、同等聚合文件）只承担：

- **组合各域 hook / service**——装配业务模块，不实现业务逻辑；
- **跨域 orchestration**——一次性协调多域（如统一 refresh、初始化顺序）；
- **cross-cutting wrapper**——全局忙碌 / 错误 / 通知 / 登录失效等横切装配；
- **render / 启动装配**——路由、providers、布局、入口挂载。

不承担具体业务的状态机、数据加载副作用、事件处理实现、领域计算——这些下沉到域 hook（如 `useSearch` / `useDocuments`）或独立模块 / service。新功能以「最少改动胶水式」在主文件直接加 `useState` / handler / `useEffect` 仅限临时探索或极小改动；进入正式 Sprint 前必须抽到域 hook / 模块。

软上限提醒（配合 §5 行数）：主应用文件内 `useState` / 等价状态 **~10–15 个**、事件 handler **~10–15 个**；超限按业务域抽 hook 或回调聚合。

跨域边界：业务 hook **不持有跨域 setter**；需联动其他域时经回调（如 `onDocumentsChanged`、`onAuthError`）交回主文件做 orchestration，避免循环依赖与跨域闭包过期。一次性 set 多域 state 的跨域 refresh 可留在主文件，但应显式标注 orchestration 职责。

> 与 §5 一致为治理提醒，非硬性；派生项目可在 `ai/project-rules.md` §3 / `docs/05-tech-spec.md` 覆盖或写明豁免。

### 5.2 结构检查（L2，提交时）

按**内容**拦分层违规（import 方向 / 禁止调用），不看行数——把 §5.1 职责表里「不准放」列中可机器判定的条目变成提交时约束：

- 检查项示例（基线三条，派生项目按栈增删）：业务层（service）不 import web 框架（FastAPI 项目规范源见 issue #334 §2.1 第 1 条；豁免清单显式登记 + 豁免失效自动检测）；传输层（api）不 import ORM；持久层 / 模型层不 import web 框架。
- 实现零门槛：~80 行 Node 脚本或等价 grep 脚本 + CI 一个 step，不强制引入新依赖（import-linter 等工具列备选不列必选）。
- 落地方式：模板只描述机制与收益，**不内置检查脚本**（超出本 profile「结构基线非脚手架」定位，§8 边界）；脚本由派生项目自建，按 `ai/implementation-lifecycle-rules.md` §6.2 声明适用检查。

### 5.3 阈值信号（L3，兜底）

| 文件类型 | 症状信号阈值（约定值） | 处置（先对照 §5.1 职责表） |
|---|---:|---|
| `App.*` / 主应用入口 | 300 行 | 对照主应用职责边界拆 App Shell、routes、providers、layout |
| 页面 / 视图文件 | 250 行 | 对照职责表拆 feature、panel、form、table、state hook |
| 全局 CSS / 样式文件 | 300 行 | 对照样式行拆 tokens、layout、components、page styles |
| 后端 service / controller | 250 行 | 对照职责表拆 service、repository / gateway、schema、error handling |
| 单个测试文件 | 300 行 | 对照测试行拆 smoke、contract、edge cases |

250/300 为**约定值**（历史引入的整数惯例）而非推导值，行业参照系差异大；数字本身不变（向后兼容既有派生项目基线）。处置入口 = 对照 §5.1 职责表拆分（多个变更原因混居是病因，行数只是症状），不是机械砍行数；超标时 AI 应先提出拆分计划，并把风险写入 `08/09` 或任务单。

### 5.4 棘轮参考实现（可选接入）

在 §5.3 阈值信号之上加一道机器约束——拦「新增超限文件」与「既有超限文件继续膨胀」，棘轮只进不退：

1. **阈值声明单源**：路径模式 → 阈值 → 理由 → 处置入口的规则表放一份机器可读声明文件，检查脚本与项目文档表都从它派生；规则内嵌脚本 + 文档表另行维护必然漂移。
2. **超限基线 + reason 必填**：既有超限文件登记进基线文件；基线条目必须含「为何超限」的理由字段，检查脚本校验非空（缺理由 = 失败）——「登记」不是免责，是把债务写成可审计的欠条。
3. **登记标准**：拆分优先（超限先对照 §5.1 职责表拆分，登记是例外）；登记须理由 + 批次锚点；cap 只升不降；文件降至阈值内可摘除条目（随批登记）。
4. **形态与力度**：脚本骨架由派生项目按栈自实现（模板不给跨语言通用脚本），结构要点与登记标准全文见 `template-docs/templates/file-size-ratchet-playbook.md`；本节为参考实现说明，不强制接入、不引入 check-template 断言——项目在 `docs/05-tech-spec.md` 或同等技术规格文档声明是否接入及理由。

（来源：派生项目回流 issue #712——L3 层只有「何时该拆」的信号、无「不许继续膨胀」的机器约束；来源项目接入实战约 4 个月，38 条超限登记全部被机器约束钉住、零静默膨胀。与 v1.84.0 三层体系（回流 issue #374）为谱系承接：彼批落地 L1 职责表 / L2 结构检查 / L3 信号表，「阈值棘轮」措辞收窄为「阈值信号」，机器约束留待本节补全）

## 6. Sprint 0 / System Skeleton（Web 特化）建议

复杂 Web 项目可在首个业务 Sprint 前加入一个很小的 Sprint 0：

- 目标：跑通一个无业务或最小业务的 vertical slice。
- 修改范围：只建立 App Shell、目录边界、一个示例 API / mock、一个 smoke 路径。
- 验收：前端页面可打开，API / mock 可调用，状态 / 错误 / 空态入口存在，`09` 有 smoke 记录。
- 禁止：不得在 Sprint 0 顺手实现完整业务、权限系统、复杂组件库或真实生产部署。

## 7. 与 UI 探索链路的关系

UI Brief / UI Exploration / frontend experience brief / frontend-interaction / UI 原型策略回答“用户要什么体验、页面如何呈现、状态如何被确认”。Web App Structure Profile 回答“代码结构如何支撑这些体验、首个纵切如何可验证、后续功能如何不堆到少数文件”。两者互补，不能互相替代。

UI 产出评审另有体系规范之外的判定维度——「默认生成痕迹」（反 AI 味）：新 UI / 交互设计产出前逐条对照 `ai/doc-standards/ui-anti-slop-baseline.md` 五信号族并在任务卡留一行对照结论；触碰既有 UI 的编码批顺带对照其中 ②③④⑤ 族（advisory，无 CI 断言；来源：派生项目回流 issue #729）。

## 8. 与 scaffold 实验的关系

本 Profile 只定义结构基线和 Gate，不在母模板内生成真实 Web App scaffold。若需要验证 `template-docs/web-app/`、`new-project --profile web-app` 或领域模板是否值得推进，先按 `template-docs/profiles/web-app-scaffold-experiment.md` 在真实项目或独立实验仓记录候选结构、Walking Skeleton 验证、文件膨胀观察和推广结论。

## 9. 代码层一致性基线（Web 形态）

§5 / §5.1 管「文件结构与膨胀」，本节管「Web 全栈代码层契约」——只要项目形态是 Web / 全栈就应成立的错误响应、前后端类型、HTTP 出口与契约测试基线，避免 AI 自主编码时每个端点 / 模块各写各的、漂移成「同一项目像 N 个人写的」。跨形态通用基本功（命名意图 / 失败可见 / import 卫生 / 对外信息最小化等）见 `ai/global-rules.md §2.1` L0 基线，本节不重复；具体语言 / 框架写法（FastAPI / React 等）由项目在 `docs/05-tech-spec.md` / `ai/project-rules.md §5` 落地。本节为治理提醒 + 落地口径，非硬性 Gate。

### 9.1 错误与响应契约

- **机器可读的错误标识**：错误响应须带结构化业务标识（命名常量 / Enum）；HTTP 状态码单独承载。同一字段不得既是业务标识又是 HTTP 码——否则消费者无法稳定分流。客户端按业务标识分流（认证失效 → 登出、降级标识 → 降级提示），**不得靠匹配错误文案判断状态**（文案一改即崩）。
- **兜底异常 envelope**：注册通用异常处理器返回项目统一的响应结构（示例 `{code, status_code, msg, data}`，仅作示例、不作唯一结构；项目也可用 RFC Problem Details、GraphQL error 等稳定协议）。生产环境**不得回传堆栈 / 内部路径 / 原始异常文本**（复用 L0-7 对外信息最小化，见 `ai/global-rules.md §2.1`）。
- **结构化客户端错误**：前端 HTTP 客户端对错误响应抛**结构化错误（含业务标识）**供调用方分流，而非裸 `Error(msg)` 丢弃标识。

### 9.2 传输边界

- **统一 API client / transport 层**：前端调用后端原则上经统一 API 客户端模块，便于统一处理认证、超时、错误与观测；禁止在 hook / 组件内裸 `fetch` 直连后端。

### 9.3 类型与契约同步

- **机器可校验的契约同步**：前后端共享的 API 契约须有机器可检查的同步或兼容性校验。选定一个机器可读契约源（OpenAPI / `response_model` / GraphQL schema / protobuf / 共享 IDL 均可），前端类型经 codegen 生成或入库基线比对，禁止无守护的长期手工双写任其漂移。
- **类型形态先声明**：client 层对多端点联合响应形状、容器输入类型的静态类型形态，在实现方案声明阶段写明；窄化技巧在回调形态可能失效（如 `'x' in result` 在联合 unwrap 的 `.then` 回调中），必填属性接口不可赋值给索引签名容器。

### 9.4 工程化护栏

- **真实协议边界回归**：全局异常处理、错误响应序列化、状态码映射必须经**真实 HTTP / 框架客户端路径**（如 `TestClient`）的回归测试，不能只直接调用端点函数——否则序列化层在异常路径无守护。
- **测试分层与质量门**：unit / integration 分目录或 marker 区分；**CI 必须跑测试**（口径见 L0-8 可测试性，`ai/global-rules.md §2.1`）。具体 test / type / lint / build 质量门按项目形态裁剪、说明适用 / 不适用项，不强制固定工具组合（裁剪口径见 `ai/implementation-lifecycle-rules.md §6`）。

> 与 §5 / §5.1 一致，本节为治理提醒，非硬性；派生项目可在 `ai/project-rules.md §5` / `docs/05-tech-spec.md` 覆盖或写明豁免。

## 10. UI 组件库与样式承载声明

组件库选型（引入某组件库，或明确自绘）与 UI 原型策略同级，属 web 项目的结构性决策；模板在探索期有默认 UI 基线推荐（`ai/doc-standards/ui-prototype-strategy.md`）、结构期有 token 单源约束（§4 / §5.1），本节补实现期的声明与核查口径：

- **声明项**：引入哪个组件库（或明确自绘）须声明，落 `ai/project-rules.md` §2（技术栈约束）与 `docs/05-tech-spec.md` 依赖登记节；「明确自绘」同样要声明，避免无意识散装样式。
- **兼容性核查**：引入前核对前端框架 major 版本与组件库官方支持矩阵；需要补丁包的一并确认登记（典型盲区：新框架 major + 组件库既有 major 需官方补丁包，`latest` 依赖习惯下安装时才暴露）。
- **版本锁定**：组件库及其补丁包锁定版本，不随 `latest` / 浮动 tag；升级为独立决策。
- **承载声明**：写明主题接入点（token 单源 → 组件库主题种子映射）与自绘 / 组件库边界划分（哪些界面用组件库、哪些自绘）；主题值不与 §4 `styles/` token 单源双写，样式文件职责以 §5.1 为准。
- **承载方式默认判据**：拿不准某类界面交给组件库还是自绘时，按三层结构取默认——**视觉自己写（token 归 token），行为优先买现成（headless / unstyled 库），深水区用专项库**。普通静态组件与简单交互（按钮 / 卡片 / 列表 / tab / 徽标）自绘（token 一致性可控）；浮层 / 下拉 / modal / 外点与 Esc 关闭 / 焦点陷阱 / 键盘导航等「看不见的行为」默认引 headless 库不手写（手写最易漏边界且无障碍难验证）；富文本编辑 / 虚拟化长列表 / 拖拽排序 / 日期选择等深水区用专项库；整包组件库与 token 单源双写冲突，默认排除、采用须论证。判断口诀：画得出来的自己写，看不见的行为买现成；豁免须给理由（语义特殊 / 已收敛范式 / 无标准库对应）并随承载声明一并登记。无头库选型参考维度：生态与 AI 语料规模（直接对应 AI 生成质量）、unstyled 与 token 体系零冲突、组件 vs hooks 形态替换成本、配套标准件同系可得。
- **受控弹层可访问性核对**：headless 库的焦点归还 / `aria-modal` / 外点与 Esc 关闭三类行为，在受控用法（自管 open 状态、不用库 Trigger、portal 组合）下可能失效或与库声明不符——采用受控弹层时逐项实证（打开焦点落弹层内 / 关闭焦点归还触发元 / `aria-modal` 在场），并配一条浏览器探针断言钉住（假信号判读见 `template-docs/templates/cdp-probe-pitfalls.md`）；「由库内置」类迁移注记写入代码注释或文档前先实证（一次 dist grep 或对照官方文档）。开发态 StrictMode 双调可能使焦点行为 dev / prod 不一致，实证以 prod 构建为准。
- 选型结论的知识沉淀载体（`REC-*` 配方）见 `template-docs/ui-knowledge/README.md` §4.3。

> 与 §9 一致，本节为治理提醒（advisory），非硬性 Gate，不引入自检断言；派生项目可在 `ai/project-rules.md §5` / `docs/05-tech-spec.md` 覆盖或写明豁免。
