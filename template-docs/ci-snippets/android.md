# CI 片段：Android（Gradle test + lint）

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

> **① 这是样例不是门禁**：复制后按项目改写，命令与版本以项目实际为准。**② 启用了哪些质量门、豁免了哪些，必须按 `ai/implementation-lifecycle-rules.md` §6.2「适用性裁剪 + 显式声明」在 `ai/project-rules.md` §5 或 `docs/05-tech-spec.md` 声明。** ③ 栈未定的新项目不要照抄，先完成技术选型（见 `docs/04/05` 与 tech-env-evaluation）。

适用于 Android 形态派生项目的 GitHub Actions 工作流片段；前提是项目已按 §6.2 声明质量门（test / lint 适用、instrumented 测试是否纳入按项目资源决定）。

```yaml
# .github/workflows/project-check.yml 追加示例（在既有底线检查之后）
  android-quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up JDK
        uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: '17'   # 与 gradle/libs.versions.toml / build 配置中锁定的 JDK 版本一致，改一处须同步另一处

      - name: Setup Gradle
        uses: gradle/actions/setup-gradle@v4

      - name: Lint
        run: ./gradlew lint

      - name: Unit tests
        run: ./gradlew testDebugUnitTest
```

要点：

- **JDK / SDK 版本锁定衔接**：`java-version` 必须与项目版本声明（`gradle/libs.versions.toml` 的 AGP / JDK 约束、`ai/project-rules.md` §2.5 运行时版本锁定）一致；运行时锁定声明与 CI 校验方式见 `template-docs/env-setup.md`「运行时版本管理」。
- **instrumented 测试**：默认不进 PR 门禁（需模拟器，慢且脆）；需要时另开 `connectedDebugAndroidTest` job 并按 §6.2 在声明中写明适用范围与豁免理由。
- ** lint 变体**：`lintDebug` 只查 debug 变体更快；release 前再跑全变体。
- 质量门「为什么跑 / 怎么写可测代码」的归位口径见 `ai/implementation-lifecycle-rules.md` §6.2，本文件不复述。
