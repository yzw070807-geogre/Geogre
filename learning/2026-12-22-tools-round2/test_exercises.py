from hypothesis import given, settings
from hypothesis import strategies as st

from exercises import duckdb_window, mido_roundtrip, subtitle_roundtrip


def kelly(p: float, b: float) -> float:
    return (b * p - (1 - p)) / b


@given(
    p=st.floats(min_value=0.01, max_value=0.99),
    b=st.floats(min_value=0.1, max_value=10),
)
@settings(max_examples=200)
def test_kelly_bounds(p, b):
    f = kelly(p, b)
    assert f <= 1.0
    if p > 1 / (1 + b):  # positive edge
        assert f > 0
    else:
        assert f <= 0


def test_subtitle():
    assert subtitle_roundtrip()["events"] == 2


def test_duckdb():
    assert duckdb_window()["rows"] == 230


def test_mido():
    assert mido_roundtrip()["notes"] == [60, 64, 67, 72]
