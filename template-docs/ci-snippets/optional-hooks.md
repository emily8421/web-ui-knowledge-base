# CI 片段：可选件挂钩（启用可选机制时 CI 需追加的步骤）

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

> **① 这是样例不是门禁**：复制后按项目改写；可选机制本身「选用即管」，不启用则本页不适用。**② 启用即按对应机制的声明要求留痕。** ③ 前提判断先读机制正文，不要凭印象推断「需要构建型 CI 才能挂」（实证：既有 `project-check.yml` 加一步即可，来源项目曾因此误判不启用——回流 issue #587）。

本页记录「启用某个可选机制时，CI 需要追加的步骤」；后续可选机制按同格式登记新条目。

## 1. 图表生成式镜像同步校验

**适用前提**：项目启用了 `ai/document-lifecycle-rules.md` §13「图表生成式镜像」机制（机制正文与启用前提见该节；样例脚本随模板同步到 `template-docs/examples/extract-diagrams.mjs`）。

在既有 `.github/workflows/project-check.yml` 的 whitespace / 底线检查之后追加一步（GitHub runner 自带 Node，零额外依赖）：

```yaml
      - name: Diagram mirror check（图表生成式镜像 --check 校验，§13 启用前提）
        run: node template-docs/examples/extract-diagrams.mjs --check
```

启用前按脚本要求登记 manifest（脚本内说明；manifest 留空则校验空跑，不报错也不拦错）。

## 2. 扩展位

后续可选机制（新生成式镜像 / 抽查脚本等）按同格式登记：机制名 → 适用前提（指向机制正文权威源）→ CI 步骤片段 → 前置登记要求。
