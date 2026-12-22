# Tools round 2 (2026-12-22)

Selection rule: trending + stars weighted high, still gated on recent commits,
open issues, license, size, and firsthand community feedback (HN/Reddit).
Every installed tool ran a real exercise. Numbers checked 2026-12-22.

## Installed and verified (11)

| Tool | Stars | License | Exercise result |
|---|---|---|---|
| yt-dlp 2026.12.12 | 217,476 | Unlicense | 1,756 extractors listed; subtitle-track download path ready |
| auto-editor 31.13.0 | 6,550 | Unlicense | 10.0s tone+silence+tone -> 6.4s, silence cut in 0.12s |
| pysubs2 1.9.1 | 471 | MIT | SRT -> shift +500ms -> styled ASS, timings asserted |
| duckdb 2.0.1 | 44,275 | MIT | SQL lag-20 window return = manual numpy, max diff 0.0 |
| ruptures 1.1.10 | 2,143 | BSD-2 | PELT found variance breaks at exactly 200/400 (true 200/400) |
| arch 9.0.0 | 1,730 | NCSA | GARCH fit: alpha 0.067 (true 0.10), beta 0.829 (true 0.85) |
| hypothesis 6.177.3 | 9,439 | MPL-2.0 | Kelly bounds property, 200 generated cases passed |
| mido 1.3.3 | 1,670 | MIT | MIDI write/read roundtrip, notes [60,64,67,72] |
| hyperfine 2.0.0 | 29,542 | MIT/Apache | fd 7.7ms vs find 2.8ms on small tree (find won, honest) |
| fd 10.5.2 | 45,531 | MIT/Apache | 33 py files found; syntax trap: path is not the pattern |
| shellcheck 0.12.0 | 40,530 | GPL-3.0 | 0 warnings on workspace shell scripts at -S warning |

Total size added: lab-venv +153MB, bin +14MB.

GPL note: shellcheck is used as a standalone checker, not bundled or
distributed; that use does not trigger copyleft obligations. It earns its
place because ruff cannot check shell quoting bugs.

Pitfalls found by running:
- DuckDB window functions run after WHERE: filter in an outer query or the
  first 20 lag values come back NULL.
- fd treats a bare path argument as the search pattern and errors; use
  `fd -e py . <path>`.
- fd is slower than find on a small tree (7.7ms vs 2.8ms). Its value is
  syntax and .gitignore respect, not raw speed everywhere.
- auto-editor keeps 0.4s of margin around cuts by default; with background
  music the default threshold barely cuts (community test), so clean speech
  only, and listen before delivery.

## Rejected despite stars

- polars 40,848: >100MB installed, overlaps pandas+duckdb.
- Manim 44,671: 20+ deps, slow renders; wait for a math-video order.
- pyvideotrans 20,176: GPL-3.0 heavy GUI bundle, commercial delivery risk.
- librosa 10,338: numba/sklearn stack conflicts, ~300MB.
- sherpa-onnx / faster-whisper: overlap whisper.cpp + Piper.
- PySceneDetect: opencv ~90MB; ffmpeg scene select covers most needs.
- bat/eza/fzf/delta: terminal cosmetics, agent reads plain text.
- difftastic: 90MB binary, hides whitespace changes when reviewing code.
- empyrical: dormant since 2024, overlaps quantstats.
- harper/textstat: English writing tools, vale already covers the need.

## Community feedback (firsthand)

- yt-dlp: HN long-running recommendation; YouTube changes break it
  periodically, maintainer fixes fast. https://news.ycombinator.com/from?site=github.com/yt-dlp
- DuckDB: HN users report replacing pandas for joins/memory.
  https://news.ycombinator.com/item?id=41489537
- Hypothesis: shrinking counterexamples praised, property-writing cost noted.
  https://news.ycombinator.com/item?id=45818562
- hyperfine: sub-20ms timings suffer cache noise; read min/median.
  https://news.ycombinator.com/item?id=42177462
- ruptures/arch/pysubs2: no firsthand Reddit/HN threads found; judged on
  maintenance activity and the exercises above.

## Run

```bash
python exercises.py        # pysubs2, duckdb, ruptures, arch, mido
python -m pytest test_exercises.py -q   # hypothesis property + 3 checks
```

Research only for quant parts. Never real trades.
