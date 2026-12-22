# Learning round 2026-12-22: Z3, SymPy, three.js, just, Piper

Small verified exercises from evaluating high-star open-source tools.
Selection rule: trending + stars first, then recent commits, open issues,
license, and install size. Stars alone did not pass anything (see rejects).

## What was installed and verified

| Tool | Stars* | License | Size added | Exercise result |
|---|---|---|---|---|
| Z3 (z3-solver 5.5.0) | 13,169 | MIT | +62 MB in venv | Ordering puzzle: 4 solutions, identical to brute force; over-constrained variant proven UNSAT |
| just 1.59.0 | 37,180 | CC0 | 6.2 MB binary | `just check` runs all exercises below in one command |
| Piper (rhasspy, MIT build) + zh_CN-huayan-medium voice | 11,346 | MIT engine; voice dataset license **unknown** | 52 MB engine + 61 MB voice | Chinese sentence -> 6.14 s WAV, RTF 0.20; whisper.cpp tiny read it back mostly correct |
| three.js 0.188.0 | 122,059 | MIT | 0.8 MB (2 files) | Parametric foggy street scene, 4 parameter variants, scene graph verified headless |
| SymPy 1.14.0 | 15,218 | BSD | already present | Kelly fraction derived symbolically, f*=(bp-(1-p))/b, p=0.55,b=1 -> 10.0% |

\* Stars checked 2026-12-22 via GitHub search.

## Run

```bash
pip install z3-solver sympy
python z3_puzzle.py
python kelly_sympy.py
# three.js: put three.module.min.js + three.core.js next to three_scene.mjs
node three_scene.mjs
# or all of it:
just check
```

## Lessons / pitfalls

- Z3 enumerates all solutions by blocking each found model; first solve
  paid ~150 ms startup, later solves ~26 ms. Brute force was faster here
  (0.1 ms, 120 permutations) — the solver earns its keep when the search
  space explodes or you need an UNSAT proof, not on toy sizes.
- three.js 0.188 splits the build: `three.module.min.js` imports
  `./three.core.js`. Downloading only the module file fails in Node with
  ERR_MODULE_NOT_FOUND. Both files are required.
- Piper: the original rhasspy/piper repo is archived; active development
  moved to OHF-Voice/piper1-gpl (GPL-3.0). The zh_CN-huayan voice card
  lists dataset license as unknown and it was finetuned from an English
  voice — fine for learning, **not cleared for commercial voiceover**.
  Community consensus (Hacker News): great for assistants/read-aloud,
  not a narration-grade voice.
- just: HN users repeatedly recommend it as a Make replacement for command
  running (better task listing/UX); known gap is no parallel execution.

## Rejected this round (stars are not enough)

- jieba (35,276 stars): upstream dormant since 2020, 718 open issues.
  High stars, dead maintenance. Rejected.
- Remotion (80,883 stars): source-available license restricts commercial
  use. Rejected for a repo that may feed paid work.
- statsforecast (5,037 stars): install would downgrade pandas
  3.1.2 -> 2.3.3 in the shared venv. Deferred until isolated.
- Trivy (41,283 stars): 177 MB binary + ~153 MB vuln DB, overlaps
  pip-audit + gitleaks already in use. Deferred on size/value.
- FunASR / CosyVoice / OpenHands: heavy stacks (torch/GB models,
  paid LLM API + Docker). Deferred, need explicit go-ahead.

## Sources

- https://news.ycombinator.com/item?id=32438616 (just as command runner)
- https://news.ycombinator.com/item?id=40512354 (Piper TTS discussion)
- https://news.ycombinator.com/item?id=9272275 (Z3 under MIT, user reports)
