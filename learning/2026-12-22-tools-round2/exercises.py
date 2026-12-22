"""Tools round 2 exercises: each new tool does one real, checked job."""

import io

import duckdb
import mido
import numpy as np
import pysubs2
import ruptures as rpt
from arch import arch_model


def subtitle_roundtrip() -> dict:
    srt = "1\n00:00:00,000 --> 00:00:02,000\nHello world\n\n2\n00:00:02,500 --> 00:00:04,000\nSecond line\n"
    subs = pysubs2.SSAFile.from_string(srt, format_="srt")
    subs.shift(ms=500)
    style = subs.styles["Default"]
    style.fontsize = 48
    style.outline = 2
    out = io.StringIO()
    subs.to_file(out, format_="ass")
    text = out.getvalue()
    assert subs[0].start == 500 and subs[1].end == 4500
    assert "Fontsize" in text or "48" in text
    return {"events": len(subs), "first_start_ms": subs[0].start}


def duckdb_window() -> dict:
    rng = np.random.default_rng(42)
    prices = 100 * np.exp(np.cumsum(rng.normal(0.0005, 0.01, 250)))
    con = duckdb.connect()
    con.execute("CREATE TABLE px(day INTEGER, close DOUBLE)")
    con.executemany("INSERT INTO px VALUES (?, ?)", list(enumerate(prices)))
    rows = con.execute(
        "SELECT day, ret20 FROM ("
        "SELECT day, close / lag(close, 20) OVER (ORDER BY day) - 1 AS ret20 "
        "FROM px) WHERE day >= 20 ORDER BY day"
    ).fetchall()
    manual = prices[20:] / prices[:-20] - 1
    got = np.array([r[1] for r in rows])
    assert len(rows) == 230
    assert np.allclose(got, manual, atol=1e-12)
    return {"rows": len(rows), "max_abs_diff": float(np.max(np.abs(got - manual)))}


def ruptures_changepoint() -> dict:
    rng = np.random.default_rng(7)
    signal = np.concatenate(
        [rng.normal(0, 0.5, 200), rng.normal(0, 2.0, 200), rng.normal(0, 0.5, 200)]
    )
    algo = rpt.Pelt(model="rbf").fit(signal)
    bkps = algo.predict(pen=10)
    # true breaks at 200 and 400; allow +-25 tolerance
    assert any(abs(b - 200) <= 25 for b in bkps), bkps
    assert any(abs(b - 400) <= 25 for b in bkps), bkps
    return {"breakpoints": bkps}


def arch_garch() -> dict:
    rng = np.random.default_rng(3)
    # GARCH(1,1) simulated returns in percent
    n = 1000
    eps = rng.normal(0, 1, n)
    var = np.empty(n)
    ret = np.empty(n)
    var[0] = 1.0
    ret[0] = eps[0]
    for t in range(1, n):
        var[t] = 0.05 + 0.10 * ret[t - 1] ** 2 + 0.85 * var[t - 1]
        ret[t] = eps[t] * np.sqrt(var[t])
    res = arch_model(ret, vol="Garch", p=1, q=1).fit(disp="off")
    alpha = float(res.params["alpha[1]"])
    beta = float(res.params["beta[1]"])
    assert abs(alpha - 0.10) < 0.08, alpha
    assert abs(beta - 0.85) < 0.12, beta
    return {"alpha_hat": round(alpha, 3), "beta_hat": round(beta, 3)}


def mido_roundtrip(path: str = "/tmp/round2.mid") -> dict:
    mid = mido.MidiFile()
    track = mido.MidiTrack()
    mid.tracks.append(track)
    for note in (60, 64, 67, 72):
        track.append(mido.Message("note_on", note=note, velocity=90, time=0))
        track.append(mido.Message("note_off", note=note, velocity=0, time=480))
    mid.save(path)
    back = mido.MidiFile(path)
    notes = [m.note for m in back.tracks[0] if m.type == "note_on"]
    assert notes == [60, 64, 67, 72]
    return {"notes": notes}


if __name__ == "__main__":
    print("pysubs2:", subtitle_roundtrip())
    print("duckdb:", duckdb_window())
    print("ruptures:", ruptures_changepoint())
    print("arch:", arch_garch())
    print("mido:", mido_roundtrip())
    print("ALL OK")
