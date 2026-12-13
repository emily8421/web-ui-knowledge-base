# CDP 浏览器探针假信号四则（判读参考卡）

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

> 定位：浏览器 smoke / CDP 探针**运行后**的假信号判读参考——四则高频坑各按「现象 / 判别 / 防御」给出最小口径。它不是探针编写权威：探针与 smoke 的设计要求仍以 `docs/09-verification.md` 验证入口与 `web-fullstack-profile.md` WSG-005 为准（部分派生项目另有「探针编写前三查」类自查实践，属项目侧沉淀，与本卡互补：自查管写前设计，本卡管跑后判读）。每轮探针重跑成本高（起浏览器 + 全量断言，实测单坑可达 15-30k token 量级调试循环），共性原则：**先取证假设，再跑全量断言**。

## ① 隐藏 DOM 副本吞噬焦点

- **现象**：应用存在移动抽屉等隐藏渲染副本时，`querySelector` 首个命中可能是 `display:none` 元素——对其 `focus()` 静默失败（无异常、activeElement 不变），而 `.click()` 仍触发框架 handler，产生「点击生效但焦点从未落上」的假象，导航类断言全盘失真。
- **判别**：断言失败时先查命中元素是否可见（`offsetParent` 为 null / 无 client rects）。
- **防御**：探针元素查询一律加可见性过滤（offsetParent / getClientRects），不只取首个命中。

## ② 无头 CDP 真实键事件不触发 button 原生激活

- **现象**：`Input.dispatchKeyEvent` 送 Enter，keydown 监听可证到达页面，但 button 默认激活不发生。
- **判别**：keydown 到达 + activeElement 未变 + 无 handler 报错，三件同时成立即此坑。
- **防御**：Enter 语义断言降级为 JS `.click()`（与原生激活走同一框架 handler 路径），并在探针注释注明路径等价理由。

## ③ 框架重渲染替换焦点节点 + 提交瞬间 disabled 快照

- **现象**：交互引发重渲染时焦点节点被重建（焦点丢回 body），且新节点可能以 `disabled` 状态渲染一至数帧。
- **判别**：单帧 / 双帧 rAF 后重聚焦仍失败，且目标节点间歇性 disabled。
- **防御**：固定帧数逐帧补聚焦并跳过 disabled 帧；不依赖单帧 rAF 时序。

## ④ computed 样式声明字符串 ≠ 生效值

- **现象**：`background-image` 声明恒在，但 `background-size` 为 0 时实际不渲染——「引导线是否存在」类断言误判。
- **判别**：声明存在 + 视觉 / 布局不生效，对照生效属性实查。
- **防御**：断言以实际生效属性（size / rects / 布局值）为准，不以声明字符串为准。

## 维护约定

框架 / CDP 行为演进可能使本卡过时；派生实锤新坑经 triage 后回流追加（同收口速查卡维护口径）。本卡为判读参考，不设断言、不入门禁（判读语义无法机械化，与反过度治理口径一致）。
