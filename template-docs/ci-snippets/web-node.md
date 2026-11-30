# CI 片段：Web / Node（npm test + lint + build）

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

> **① 这是样例不是门禁**：复制后按项目改写，命令与版本以项目实际为准。**② 启用了哪些质量门、豁免了哪些，必须按 `ai/implementation-lifecycle-rules.md` §6.2「适用性裁剪 + 显式声明」在 `ai/project-rules.md` §5 或 `docs/05-tech-spec.md` 声明。** ③ 栈未定的新项目不要照抄，先完成技术选型（见 `docs/04/05` 与 tech-env-evaluation）。

适用于 Web / Node 形态派生项目的 GitHub Actions 工作流片段；同时演示 §6.2 裁剪声明的典型写法——**build 已覆盖 type check 时不重复单跑**（下方注释即声明措辞示例）。

```yaml
# .github/workflows/project-check.yml 追加示例（在既有底线检查之后）
  web-quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Node
        uses: actions/setup-node@v4
        with:
          node-version: '22'   # 与 ai/project-rules.md §2.5 锁定的运行时版本一致
          cache: npm

      - name: Install dependencies
        run: npm ci

      - name: Lint
        run: npm run lint

      - name: Unit tests
        run: npm test -- --run

      - name: Build（含 vue-tsc / tsc 类型检查，type 检查由 build 覆盖、不重复单跑——§6.2 裁剪声明示例）
        run: npm run build
```

要点：

- **type check 归位**：若 build 脚本已内嵌 `tsc --noEmit` / `vue-tsc`，CI 不再单跑 type 命令；豁免理由按 §6.2 写进质量门声明（范式：`build 已覆盖类型检查 → 不重复单跑`）。
- **前端交互 / UI 项目**：进入首个前端 Sprint 前，对照 `ai/global-rules.md` §5 的 Web App Structure Profile 触发条件补浏览器 / API smoke（本片段不含，属 Sprint 0 范畴）。
- **运行时锁定**：`node-version` 与 `ai/project-rules.md` §2.5 / 版本声明文件（如 `package.json` 的 `volta` 字段）保持一致；切换工具推荐见 `template-docs/env-setup.md`「运行时版本管理」。
