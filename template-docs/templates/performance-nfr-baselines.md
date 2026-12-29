# 性能 NFR 分层基线建议（Performance NFR Baselines）

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

> 定位：按项目档位递进的性能需求**基线建议**，供需求评审 / SRS 生成时引用与留档。它不另立验证门、不引入机器检查——判据矩阵 D5（`ai/doc-standards/stage-exit-baseline.md`）管 L3 档的性能 / 容量要求（原文不动）；本文件补 L0-L2 档的最小递进钩子。具体数字是基线建议，项目按形态在 `ai/project-rules.md` 或 `docs/05-tech-spec.md` 细化调整；不得省略所在档位的机制性要求（退场条件登记 / 规模假设声明）。
>
> 来源：LUMEN-DEMO 派生回流（issue #699，已去项目化）——真实事故链：Demo 期「全量加载 + 内存扫描」实现历经存储迁移、真实数据导入（规模 ×100）、使用频率跃迁三次演化，每步均通过当时的正确性验证，最终生产环境单查询 10s、页面卡死；复盘五处缺口同根因：性能需求从未量化，且没有机制在「数据规模 / 使用频率跃迁」时触发复评。

## 1. 分层基线表

| 档位 | 基线 |
|---|---|
| Demo（L0） | ①不设量化 SLO；②降级 / 临时路径必须登记量化「退场触发条件」（数据量阈值或延迟阈值，写入任务卡 / 技术方案——细化判据红线 5「留替换条件」为可判定阈值）；③验收记录一次主链路延迟基线数字（非门禁，留档对照） |
| MVP（L1） | ①核心交互路径 P95 目标（基线建议：服务端 < 1s、端到端 < 2s，项目可调）；②数据规模假设声明（设计上限：文档数 / 行数 / 并发，写入 SRS 或技术方案）；③该规模下验收实测；④批量导入类任务验收单加「导入后核心查询延迟复测」一行 |
| 产品（L3） | 全链 SLO（P50 / P95 / P99）+ 容量压测 + 慢查询监控告警 + 性能回归基准（与判据矩阵 D5 一致，不新增） |

## 2. 机制挂钩（引用方索引）

- 需求评审 / 输入评审：`ai/prompts/docs/01-review-inputs.md` §3 愿景缺口矩阵「性能 / 容量基线档位」维度。
- SRS 生成：`ai/prompts/docs/00-generate-or-complete-docs.md` 需求层「性能需求缺省检查」。
- 批量导入验收：`ai/implementation-lifecycle-rules.md` §7.1 回写职责表「批量导入 / 数据迁移类任务」行；执行速查见 `template-docs/templates/release-closing-checklist-template.md` §2 按需件表。
- 升档触发（建议 + 默认）：数据规模接近声明上限、使用频率显著跃迁、或新增批量导入通道时，应重新对照本表确认档位是否需要上调；跃迁事件（如首次真实数据导入）本身就是复评触发点。

## 3. 力度

建议 + 默认，不引入 check-template 断言或 CI 门禁（基线是「引用与留档」性质，与「无自检门禁、避免过度治理」口径一致）；判据矩阵 L0-L3 各档判据与验证门数量均不变。
