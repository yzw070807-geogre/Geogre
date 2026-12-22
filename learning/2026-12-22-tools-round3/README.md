# Tools round 3 (2026-12-22 night)

20 new tools installed and verified by running. Selection: GitHub
trending + stars weighted, gated on recent commits, open issues,
license, size, and Reddit/HN firsthand feedback. Exercises in
`exercises.py` (16 checks), tests 3 passed, ruff clean.
Size added: lab-venv +99 MB, bin +56 MB.

## Installed

| Tool | Stars | License | Verified result |
|---|---|---|---|
| trafilatura 2.4.0 | 7,364 | Apache-2.0 | HTML -> markdown 424 chars, nav stripped |
| ffmpeg-normalize 1.46.7 | 1,554 | MIT | -30 dB sine -> RMS -15.3 dBFS (EBU R128) |
| pypinyin 0.56.0 | 5,406 | MIT | 重庆银行行长 -> chong qing yin hang hang zhang |
| soundfile 0.14.0 | 881 | BSD-3 | WAV write/read roundtrip in normalize exercise |
| feedparser 6.0.14 | 2,472 | BSD-2 | 2 RSS entries parsed |
| pretty_midi 0.2.11 | 1,066 | MIT | 4 notes MIDI roundtrip |
| cn2an 0.5.24 | 768 | MIT | 一千二百三十四 <-> 1234 |
| optuna 5.1.0 | 15,250 | MIT | 60 trials, best 0.0025 at (1.96,-1.02), true (2,-1) |
| lightgbm 4.7.0 | 19,111 | MIT | test RMSE 0.693 vs mean baseline 3.512 |
| pulp 4.3.1 + HiGHS | 2,504 | MIT | MILP optimum 26 at a=2 b=4 |
| bt 1.4.1 + ffn | 3,061 | MIT | 60/40 monthly rebalance backtest runs (synthetic) |
| sqlglot 30.41.0 | 9,891 | MIT | postgres->duckdb transpile, bad SQL raises |
| sqlite-utils 4.4 | 2,293 | Apache-2.0 | insert + FTS; Chinese substring search fails (no segmentation) |
| py-spy 0.4.4 | 15,701 | MIT | flamegraph 196 samples, busy() identified |
| psutil 7.2.2 | 11,364 | BSD-3 | cpu/mem readout |
| git-filter-repo 2.47.0 | 13,661 | MIT | version check; history-secret cleanup insurance |
| reportlab 5.1.0 | n/a (mirror) | BSD | PDF generated 1,365 bytes |
| lychee 0.24.2 | 4,233 | MIT/Apache | link check: 1 OK, missing local file flagged |
| miller 6.25.0 | 10,076 | BSD-2 | CSV stats mean 20 sum 60 |
| scc 4.1.0 | 8,953 | MIT | code stats on exercise dir: 248 code lines |

Already present as transitive deps, exercised but not new:
cvxpy 1.10.0 / clarabel / highspy (QP optimum 0.500 verified).

## Pitfalls found by running

- PuLP v4 changed API: `LpVariable(...)` and `LpStatus` are gone;
  use `prob.add_variable(...)` and `result.status_str`. Old tutorials break.
- SQLite FTS does not segment Chinese: searching 字幕 in 字幕服务
  returns 0 rows; full-token search works.
- trafilatura keeps nav text on tiny synthetic pages; longer
  article body needed before boilerplate stripping kicks in.
- Pillow pinned <12 during install: unpinned resolution would have
  upgraded Pillow 11.3 -> 13.0, risking moviepy breakage.
- LightGBM: do not load untrusted model files (SHAP advisory <=4.7.0).
- Optuna + LightGBM on backtests = overfit machine without
  walk-forward / holdout discipline. Research only, never trades.

## Rejected / deferred

- moderngl 2,375 stars MIT: installed, headless context fails in
  this VM (no libEGL, no display), uninstalled same round.
- ortools 14,657 stars: would downgrade protobuf 7.37 -> <6.34.
- xgboost 29,131 stars: 57.6 MB wheel + nvidia-nccl ~336 MB, no GPU.
- pandas-ta original: repo 404, supply-chain risk; ta: stale
  since 2023, silent PSAR error on pandas 3.
- lingua: wheel ~170 MB. pygame-ce: LGPL + 464 issues.
- opencc/zhconv: dormant 4-5 years. ffmpeg-python: dormant 4+ years
  despite 11k stars. pydub/imageio/music21: overlap or heavy.
- bandit: overlaps ruff S rules. csvkit: heavy, covered.
  visidata: interactive TUI, agent cannot use it. tiktoken:
  OpenAI tokenizer, misleading for Muse token counts.
- memray deferred: HN report of hundred-GB output on long runs.
- Trending agent harnesses/skills (OpenClaw, HyperFrames, VoiceStudio,
  GPT-SoVITS): overlap Muse itself or heavy model stacks, not installed.

## Community feedback (firsthand)

- trafilatura HN: robust on old/non-English HTML, beats newspaper3k;
  also strips comment sections: https://news.ycombinator.com/item?id=37124424
- optuna HN: local self-hosted TPE + SQL storage, not a W&B replacement:
  https://news.ycombinator.com/item?id=39950929
- sqlite-utils / miller HN: CSV/JSON -> SQLite and CSV transforms:
  https://news.ycombinator.com/item?id=29735392
- py-spy HN Show HN: found a 3x speedup point:
  https://news.ycombinator.com/item?id=17927200
- git-filter-repo HN: faster and safer than filter-branch:
  https://news.ycombinator.com/item?id=37792097
- Reddit: targeted searches for most candidates returned no
  firsthand threads; recorded honestly, no blog posts passed off
  as community evidence.
