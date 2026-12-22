# Geogre

George 的第一个仓库。

## 用法

```bash
uv sync
uv run python -m unittest discover -s tests
uv run ruff check .
uv run ruff format --check .
```

## 结构

- `src/main.py` 入口
- `tests/test_main.py` 测试
- `pyproject.toml` uv + ruff 配置
- `.pre-commit-config.yaml` 提交前检查

# rev 待发布前按 ruff 最新版核对，不凭记忆定版。
