---
name: kb-viewer
description: >-
  知识库只读总览查看器与 AI 机器可读索引的生成与打开。当用户说「重建查看器」「重建索引」
  「刷新总览页」「打开知识库总览」「看看现在收录了什么」「知识库概览」，或知识内容变更后
  需要同步重建 knowledge/viewer.html 与 knowledge/index.json 时使用。
  产出单文件静态 HTML（零依赖、零构建链、file:// 直接打开）+ index.json（派生项目 AI 的
  目录卡）；界面纯只读——评审 / 晋升 / 核验等状态变更走 kb-ops，不在此技能内发生。
---

# 知识库查看器技能（kb-viewer）

> 项目自有文件：位于 `.claude/skills/`，不在 `template-sync.json` 同步清单内。
> 产物 `knowledge/viewer.html`（人读总览页）与 `knowledge/index.json`（AI 机器可读索引）均为
> 生成物（随知识内容变更重建，不单独计版本，见 project-rules §2.4），不是知识记录，
> 也不是 Web 应用交付物（project-rules §1 禁止项括注豁免，§2 例外有案）。

## 1. 用户说法

- 「重建查看器」「刷新总览页」「重建 viewer」
- 「打开知识库总览」「看看现在收录了什么」「知识库概览」
- 显式调用：`/kb-viewer [--check]`

## 2. 适用场景

- **用**：从 `knowledge/` 的 Markdown 记录重建只读总览页；查看收录清单 / 候选队列 / 来源健康度。
- **不用**：
  - 收集新来源（走 collect-source / K1）、设计沉淀（走 design-deposit / K6）
  - 评审 / 晋升 / 链接核验等状态变更（走 kb-ops；查看器纯只读，没有任何状态变更入口）
  - 单条记录修正（直接改对应 md，改完重建即可）

## 3. 执行流程

1. 跑脚本（`--check` 只解析不写盘，先看统计与告警）：

   ```bash
   PYTHONUTF8=1 python .claude/skills/kb-viewer/scripts/build_viewer.py --check
   PYTHONUTF8=1 python .claude/skills/kb-viewer/scripts/build_viewer.py
   ```

2. 向用户汇报：统计（SRC / CASE / PAT-VIS / PAT-INT / PRN / candidate 合计）、data_as_of、解析告警逐条解释；确认 `knowledge/viewer.html` 与 `knowledge/index.json` 双产物均已写入。
3. 提示用户浏览器打开 `knowledge/viewer.html`（file:// 直接打开，无服务端）。
4. 若为知识内容变更后的重建：两份产物与该次内容变更同 commit 入库（绝不单独提交产物）。

## 4. 界面板块（全只读）

总览（一句话总账 + 进货渠道分类地图 + 「现在最能用的」+ 场景标签区）· 来源渠道（9 列全量 +
类型 / 上限 / 生命周期 / 核验筛选 + 行展开详情）· 拆解笔记（卡片 + 排除 / 待复核徽标，批次文件
宽容解析）· 设计规律 · 候选队列（kb-ops「列候选」的可视化，最老优先）·
健康度（计数矩阵 / 核验逾期 >30 天高亮 / 最老未评审 Top5 / 最久未核验 Top5 / 解析告警面板）。
顶栏**全库搜索框**（跨三类记录，结果分组，点击跳转对应板块并预填筛选）+ 顶部统计条。

`knowledge/index.json` 是 AI 消费入口：usage 声明 + 全部条目的 ID / 标题 / 等级 / 状态 /
场景标签 / 文件指针；派生项目 AI 先读索引定位、再按 file 字段精读，不逐文件扫描。

## 5. 写入边界

- 唯一写入路径：`knowledge/viewer.html` + `knowledge/index.json`（均为生成产物）。脚本本身与知识记录不受本技能改写。
- `--check` 零写入。解析告警是给人工看的信号，不自动改任何知识记录。
- 产物不含易变时间戳（data_as_of 取 sources.md「最后核验」最大值），无内容变更的重建不产生伪 diff；
  逾期 / 最老列表由页面 JS 按打开时刻计算，不烧进产物。

## 6. 续接要求

- 解析告警出现新条目时，handoff 记录告警内容与可疑文件；不基于告警直接改知识记录。
- 产物重建失败（非零退出）时按失败即停：保留上一版 viewer.html，报告退出码与告警，不提交半成品。
