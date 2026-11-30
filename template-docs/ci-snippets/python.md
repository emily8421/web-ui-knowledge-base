# CI 片段：Python（pytest + ruff）

> Sync notice: This file is maintained by `ai-project-template` and may be overwritten when a derived project syncs template methodology.
> Do not edit it directly in derived projects; propose reusable changes in `_governance/_proposals/` and upstream them to the template repository.

> **① 这是样例不是门禁**：复制后按项目改写，命令与版本以项目实际为准。**② 启用了哪些质量门、豁免了哪些，必须按 `ai/implementation-lifecycle-rules.md` §6.2「适用性裁剪 + 显式声明」在 `ai/project-rules.md` §5 或 `docs/05-tech-spec.md` 声明。** ③ 栈未定的新项目不要照抄，先完成技术选型（见 `docs/04/05` 与 tech-env-evaluation）。

适用于 Python 形态派生项目的 GitHub Actions 工作流片段；含破坏性 DB 测试 guard 的测试侧位置提示（衔接 `ai/implementation-lifecycle-rules.md` §6.1）。

```yaml
# .github/workflows/project-check.yml 追加示例（在既有底线检查之后）
  python-quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'   # 与 pyproject.toml requires-python / ai/project-rules.md §2.5 锁定一致

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -e .[dev]    # 按项目依赖声明文件调整

      - name: Lint
        run: ruff check .

      - name: Unit tests
        run: pytest -m "not integration"
```

要点：

- **破坏性 DB 测试 guard 的测试侧位置**：涉及数据库的集成测试按 `ai/implementation-lifecycle-rules.md` §6.1 落地三重 fail-closed guard，guard 代码放 `project/tests/` 侧（如 `project/tests/db_test_support.py`），**不进生产代码目录**；CI 中集成测试单独 job / 标记（如 `pytest -m integration`）并使用独立测试库（库名 `_test` 后缀），guard 缺位时破坏性测试不得上线。
- **lint / format 分工**：`ruff check` 管静态检查；格式化建议 `ruff format --check` 并纳入同一 job（是否强制按 §6.2 声明）。
- **运行时锁定**：`python-version` 与版本声明文件（`pyproject.toml#requires-python` / `.python-version`）一致；切换工具推荐见 `template-docs/env-setup.md`「运行时版本管理」。
