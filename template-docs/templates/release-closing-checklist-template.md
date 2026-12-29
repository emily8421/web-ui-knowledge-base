# 版本收口锚点速查清单（Release Closing Checklist）

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

> 定位：派生项目版本收口（Sprint / 批次发版）的**逐件执行速查卡**——一行一件写明「在哪个文件、插在哪、什么格式、有什么坑」，兼作收口完整性核对器（曾实证检出连续批次漏更新多端壳版本字段）。它不是规则权威源：各件「是否必须做」的权威在 `ai/implementation-lifecycle-rules.md` §7.1（回写职责表）、`ai/doc-standards/*` 与项目自有约定；本清单只消除每批收口重复定位锚点的成本。派生项目可按项目形态增删行；母模板版本以根 `VERSION` / `CHANGELOG.md` 为准，不适用本表。

## 0. 元信息

| 字段 | 值 |
|---|---|
| 适用场景 | 每个版本收口批次（高频批次尤甚——锚点定位是跨批重复成本的主要来源） |
| 用法 | 收口前逐行核对 §1 必做件表；§2 触发条件命中才查；版本判定卡 §3；冲突回填约定 §4 |
| 权威分工 | 「做不做」看 §7.1 回写职责表；「写在哪、什么格式」看本表 |

## 1. 必做件表（每批收口逐件核对）

| # | 件名 | 锚点位置 | 格式样例 | 已知坑 |
|---|---|---|---|---|
| 1 | 版本文件 `VERSION` | 根目录，整文件替换为本次版本号 | `v1.2.3` | bump 与完成包同批提交，不靠事后发现（`implementation-lifecycle-rules` §7.1） |
| 2 | `CHANGELOG.md` 顶部条目 | 文件头部说明段之后、上一版本条目之前 | `## vX.Y.Z（YYYY-MM-DD）` + 摘要段 + 子弹列表 | 存在 `CHANGELOG-PLAIN.md` 时**必须成对同步**（发版三件套）；部分自检只覆盖主文件，PLAIN 漏更曾多批连犯后立案成纪律 |
| 3 | `CHANGELOG-PLAIN.md` 顶部条目 | 与主 CHANGELOG 同位 | 同版本号 + 大白话一段 | 顶部版本必须与 `VERSION` 一致；漏更三件套属同族错误，收口时三件一起过目 |
| 4 | 演进链 / 进度链追加 | 项目演进链或进度链文件的链尾 | 按项目链格式在链尾追加一条 | **单行巨段链禁公共前缀拼接**——在行尾续写，不复制上一行整段改词，防链分叉后难回溯 |
| 5 | 验收记录小节顺延 | `docs/09-verification.md` 验收记录区最后一个小节之后 | 按既有小节编号顺延（如 `### 验收 vX.Y.Z（日期）`） | 小节编号跳号会被文档审计命中；先看上一小节编号再落笔 |
| 6 | 任务卡回填 | 对应 `tasks/task-*.md` 或 `docs/08-dev-plan.md` Sprint 完成包 | 执行记录五要素：实现记录 / 问题 / 偏差决定 / 验证结果 / 残留（`implementation-lifecycle-rules` §4.1） | 收卡自检：「换个一无所知的 AI 只读卡和仓库，能接续吗」 |

## 2. 按需件表（触发条件命中才做）

| 触发条件 | 件 | 锚点位置 |
|---|---|---|
| 契约（DB / API）变更 | `docs/06` / `docs/07` 契约矩阵与迁移 / seed / 回滚记录 | 对应矩阵区尾顺延 |
| schema / 数据结构变更 | schema 声明文件 + 迁移脚本 | 项目 schema / migration 目录 |
| 需求层变更 | `docs/02` / `docs/03` 追溯链与路线图 | 对应 REQ / Phase 矩阵 |
| 体量基线变化 | file-size 类棘轮基线登记（机制见 `web-fullstack-profile.md` §5.4，实操与登记标准见 `file-size-ratchet-playbook.md`） | 项目质量基线文件 |
| 用户入口变化 | README / 阶段指针 / 手册元信息刷新 | 各入口文件的状态 / 版本行 |
| 评估 / 审计落盘 | `docs/research/YYYY-MM-DD-*.md` | research 分区（不占 `00-09` 编号） |
| UI 惯例 / 设计基线变化 | UI 惯例基线对照记录 | 项目设计基线文件 |
| 多端壳版本同步（桌面 / 移动壳类派生常见坑） | 各端壳版本字段（如桌面壳清单里的版本三件套） | 各壳配置 / 清单文件——**漏更一端曾连续多批未被发现** |
| 用户可见 UI / 交互 / 流程改动（增强批 / 实战反馈批 / 交互反馈批同样触发；纯后端契约 / 测试基建 / 治理记录不触发） | 用户 / 团队手册对应节核对：界面词汇变了改章节名、流程变了改正文、截图失真重拍（失真才拍，不强制每批全量重拍） | 项目手册文件对应章节——与「用户入口变化」行并存：那条管手册元信息，本行管内容对应节 |
| 生产构建输入变更（Dockerfile / 构建脚本 COPY 清单、构建期资源引用（如构建期静态资产导入）、依赖打包路径） | 部署构建冒烟核对：跑一次生产镜像构建（或等价生产构建命令）；无容器环境时，逐一核对新增引用是否落在构建上下文 COPY 清单内 | 部署文档构建段 / Dockerfile COPY 清单 |
| 批量导入 / 数据迁移类任务（数据规模跃迁事件） | 导入后核心查询延迟复测：对照性能基线数字实测一次核心查询（无基线时按 `performance-nfr-baselines.md` 档位口径补记） | 验收记录 / `docs/09` 当前版本验收小节（与 `implementation-lifecycle-rules` §7.1 同名行配套） |

## 3. 版本判定速查

- MINOR：新增功能 / 能力（0.x 阶段 Sprint 收口默认 MINOR）；PATCH：纯修复。聚合批次按批次整体判定一次，不逐 commit bump（`ai/doc-standards/project-rules.md` §4 §2.4；回写职责见 `ai/implementation-lifecycle-rules.md` §7.1）。
- 本表只管派生项目版本；母模板自身的 `PATCH / MINOR / MAJOR` 判据见模板仓 `CONTRIBUTING.md` §4，勿混用。

## 4. 维护约定（格式漂移自愈）

新收口批次与表内锚点 / 格式冲突时，以**最新已合并批的实际收口件**为准回填本表（改一行是一行，不批量重写）；发现新坑即补「已知坑」列。本表由使用项目按 §4 约定维护，母模板不对其内容做断言校验（与 rd-data-chain「避免过度治理」同口径）。
