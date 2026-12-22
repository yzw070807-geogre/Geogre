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
- `learning/` 学习练习与笔记（每轮一个目录，代码能跑、结果有数字）

## 学习记录

- `learning/2026-12-22-tools-round/` Z3 推理、SymPy 符号推导、three.js 参数化场景、just 命令链、Piper 本地中文 TTS；含选型审查与拒绝清单
- `learning/2026-12-22-tools-round2/` yt-dlp、auto-editor、pysubs2、DuckDB、ruptures、arch、Hypothesis、mido、hyperfine、fd、ShellCheck；11 个工具实跑验证与拒绝清单
- `learning/2026-12-22-tools-round3/` trafilatura、ffmpeg-normalize、pypinyin、optuna、lightgbm、pulp、bt、sqlglot、sqlite-utils、py-spy、lychee、miller、scc 等 20 个工具实跑验证与拒绝清单
