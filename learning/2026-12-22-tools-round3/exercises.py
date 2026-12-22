"""Tools round 3 exercises: every installed tool verified by running.

Run with the lab venv python. Prints one line per tool with numbers.
Research only for quant parts; never trades.
"""

import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd


def trafilatura_ex() -> str:
    import trafilatura

    body = "".join(
        f"<p>第{i}段正文，讲自动字幕的准确率、交付规格和修改次数，"
        f"每段都给出具体数字和步骤，方便买家判断是否下单。</p>"
        for i in range(1, 9)
    )
    html = f"""<html><head><title>测试标题</title></head><body>
    <nav><ul><li><a href="/">导航菜单首页</a></li>
    <li><a href="/about">关于我们</a></li><li><a href="/login">登录</a></li></ul></nav>
    <article><h1>字幕服务验证</h1>{body}</article>
    <footer><a href="/privacy">隐私政策</a> 页脚版权信息</footer></body></html>"""
    out = trafilatura.extract(html, output_format="markdown") or ""
    assert "自动字幕" in out and "导航菜单" not in out, out
    return f"trafilatura: extracted {len(out)} chars, nav stripped"


def ffmpeg_normalize_ex(tmp: Path) -> str:
    import soundfile as sf

    sr = 44100
    t = np.linspace(0, 2, sr * 2, endpoint=False)
    quiet = (0.03 * np.sin(2 * math.pi * 440 * t)).astype(np.float32)
    src = tmp / "quiet.wav"
    dst = tmp / "loud.wav"
    sf.write(src, quiet, sr)
    exe = Path(sys.executable).parent / "ffmpeg-normalize"
    subprocess.run(
        [str(exe), str(src), "-o", str(dst), "-t", "-16", "-f"],
        check=True,
        capture_output=True,
        text=True,
    )
    data, _ = sf.read(dst)
    rms_db = 20 * math.log10(float(np.sqrt(np.mean(data**2))) + 1e-12)
    assert rms_db > -25, rms_db
    return f"ffmpeg-normalize+soundfile: -30dB sine -> RMS {rms_db:.1f} dBFS"


def pypinyin_ex() -> str:
    from pypinyin import Style, lazy_pinyin

    got = lazy_pinyin("重庆银行行长", style=Style.NORMAL)
    assert got == ["chong", "qing", "yin", "hang", "hang", "zhang"], got
    return f"pypinyin: 重庆银行行长 -> {' '.join(got)} (heteronyms correct)"


def feedparser_ex() -> str:
    import feedparser

    rss = """<?xml version="1.0"?><rss version="2.0"><channel>
    <title>测试源</title><link>https://example.com</link><description>d</description>
    <item><title>第一条</title><link>https://example.com/1</link></item>
    <item><title>第二条</title><link>https://example.com/2</link></item>
    </channel></rss>"""
    feed = feedparser.parse(rss)
    assert len(feed.entries) == 2 and feed.entries[0].title == "第一条"
    return "feedparser: 2 entries parsed from local RSS"


def pretty_midi_ex(tmp: Path) -> str:
    import pretty_midi

    pm = pretty_midi.PrettyMIDI()
    inst = pretty_midi.Instrument(program=0)
    for i, pitch in enumerate([60, 64, 67, 72]):
        inst.notes.append(
            pretty_midi.Note(
                velocity=100, pitch=pitch, start=i * 0.5, end=i * 0.5 + 0.4
            )
        )
    pm.instruments.append(inst)
    path = tmp / "chord.mid"
    pm.write(str(path))
    back = pretty_midi.PrettyMIDI(str(path))
    notes = back.instruments[0].notes
    assert [n.pitch for n in notes] == [60, 64, 67, 72]
    return f"pretty_midi: 4 notes roundtrip, end {back.get_end_time():.1f}s"


def cn2an_ex() -> str:
    import cn2an

    assert cn2an.cn2an("一千二百三十四") == 1234
    assert cn2an.an2cn(1234) == "一千二百三十四"
    return "cn2an: 一千二百三十四 <-> 1234 both ways"


def optuna_ex() -> str:
    import optuna

    optuna.logging.set_verbosity(optuna.logging.WARNING)

    def objective(trial):
        x = trial.suggest_float("x", -5, 5)
        y = trial.suggest_float("y", -5, 5)
        return (x - 2) ** 2 + (y + 1) ** 2

    study = optuna.create_study(sampler=optuna.samplers.TPESampler(seed=42))
    study.optimize(objective, n_trials=60)
    assert study.best_value < 0.05, study.best_value
    p = study.best_params
    return (
        f"optuna: 60 trials best {study.best_value:.4f} "
        f"at x={p['x']:.2f} y={p['y']:.2f} (true 2,-1)"
    )


def lightgbm_ex() -> str:
    import lightgbm as lgb

    rng = np.random.default_rng(42)
    x = rng.normal(size=(800, 4))
    y = 3 * x[:, 0] - 2 * x[:, 1] + rng.normal(scale=0.5, size=800)
    model = lgb.LGBMRegressor(n_estimators=200, verbose=-1, random_state=42)
    model.fit(x[:600], y[:600])
    pred = model.predict(x[600:])
    rmse = float(np.sqrt(np.mean((pred - y[600:]) ** 2)))
    base = float(np.sqrt(np.mean((y[:600].mean() - y[600:]) ** 2)))
    assert rmse < base * 0.5, (rmse, base)
    return f"lightgbm: test RMSE {rmse:.3f} vs mean baseline {base:.3f}"


def pulp_ex() -> str:
    import pulp

    prob = pulp.LpProblem("mix", pulp.LpMaximize)
    # PuLP v4 API: variables are created through the problem, not LpVariable()
    a = prob.add_variable("a", lowBound=0, cat="Integer")
    b = prob.add_variable("b", lowBound=0, cat="Integer")
    prob += 3 * a + 5 * b
    prob += a + 2 * b <= 10
    prob += 3 * a + b <= 12
    result = prob.solve(pulp.HiGHS(msg=False))
    assert result.status_str == "Optimal", result.status_str
    obj = pulp.value(prob.objective)
    assert obj == 26, obj  # a=2,b=4 integer optimum
    return f"pulp+HiGHS: MILP optimum {obj:.0f} at a={a.value():.0f} b={b.value():.0f}"


def cvxpy_ex() -> str:
    import cvxpy as cp

    x = cp.Variable(2)
    prob = cp.Problem(
        cp.Minimize(cp.sum_squares(x - np.array([1.0, 2.0]))), [x[0] + x[1] <= 2]
    )
    prob.solve()
    assert abs(prob.value - 0.5) < 1e-6, prob.value
    return f"cvxpy (transitive, already present): QP optimum {prob.value:.3f} x={np.round(x.value, 3)}"


def bt_ex() -> str:
    import bt

    rng = np.random.default_rng(7)
    dates = pd.bdate_range("2024-01-01", periods=250)
    prices = pd.DataFrame(
        {
            "A": 100 * np.exp(np.cumsum(rng.normal(0.0004, 0.01, 250))),
            "B": 100 * np.exp(np.cumsum(rng.normal(0.0002, 0.006, 250))),
        },
        index=dates,
    )
    strategy = bt.Strategy(
        "monthly-60-40",
        [
            bt.algos.RunMonthly(),
            bt.algos.SelectAll(),
            bt.algos.WeighSpecified(A=0.6, B=0.4),
            bt.algos.Rebalance(),
        ],
    )
    result = bt.run(bt.Backtest(strategy, prices, integer_positions=False))
    total = float(result.stats.loc["total_return"].iloc[0])
    assert math.isfinite(total)
    return f"bt+ffn: 60/40 monthly rebalance 250d total_return {total:.2%} (synthetic, research only)"


def sqlglot_ex() -> str:
    import sqlglot

    out = sqlglot.transpile(
        "SELECT DATE_TRUNC('month', created_at) AS m, COUNT(*) FROM orders GROUP BY 1",
        read="postgres",
        write="duckdb",
    )[0]
    assert "DATE_TRUNC" in out.upper()
    try:
        sqlglot.parse_one("SELEC FROM WHERE", error_level=sqlglot.ErrorLevel.RAISE)
        raise AssertionError("bad SQL not caught")
    except sqlglot.errors.ParseError:
        pass
    return "sqlglot: postgres->duckdb ok, bad SQL raises ParseError"


def sqlite_utils_ex() -> str:
    import sqlite_utils

    db = sqlite_utils.Database(memory=True)
    db["docs"].insert_all(
        [{"id": 1, "title": "字幕服务"}, {"id": 2, "title": "图表动画"}],
        pk="id",
    )
    db["docs"].enable_fts(["title"])
    # Pitfall verified: FTS does not segment Chinese, substring 字幕 finds 0;
    # the full token 字幕服务 finds the row.
    assert list(db["docs"].search("字幕")) == []
    rows = list(db["docs"].search("字幕服务"))
    assert len(rows) == 1 and rows[0]["id"] == 1, rows
    return "sqlite-utils: FTS full-token hit 1 row; Chinese substring search fails (no segmentation)"


def psutil_ex() -> str:
    import psutil

    mem = psutil.virtual_memory()
    return (
        f"psutil: {psutil.cpu_count()} cpus, "
        f"mem {mem.percent:.0f}% used of {mem.total / 1e9:.1f}GB"
    )


def reportlab_ex(tmp: Path) -> str:
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas

    path = tmp / "sample.pdf"
    c = canvas.Canvas(str(path), pagesize=A4)
    c.drawString(72, 800, "Geogre tools round 3")
    c.showPage()
    c.save()
    data = path.read_bytes()
    assert data.startswith(b"%PDF") and len(data) > 500
    return f"reportlab 5.1.0: PDF generated {len(data)} bytes"


def cli_versions() -> str:
    out = []
    for name in ["py-spy", "git-filter-repo"]:
        exe = Path(sys.executable).parent / name
        r = subprocess.run([str(exe), "--version"], check=False, capture_output=True, text=True)
        out.append(f"{name}: {(r.stdout or r.stderr).strip().splitlines()[0]}")
    return "; ".join(out)


def main() -> None:
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        results = [
            trafilatura_ex(),
            ffmpeg_normalize_ex(tmp),
            pypinyin_ex(),
            feedparser_ex(),
            pretty_midi_ex(tmp),
            cn2an_ex(),
            optuna_ex(),
            lightgbm_ex(),
            pulp_ex(),
            cvxpy_ex(),
            bt_ex(),
            sqlglot_ex(),
            sqlite_utils_ex(),
            psutil_ex(),
            reportlab_ex(tmp),
            cli_versions(),
        ]
    for line in results:
        print(line)
    print(json.dumps({"ok": len(results)}))


if __name__ == "__main__":
    main()
