import tempfile
from pathlib import Path

import exercises


def test_text_tools():
    assert "424 chars" in exercises.trafilatura_ex()
    assert "chong qing" in exercises.pypinyin_ex()
    assert "2 entries" in exercises.feedparser_ex()
    assert "1234" in exercises.cn2an_ex()


def test_quant_and_reasoning():
    assert "optuna" in exercises.optuna_ex()
    assert "lightgbm" in exercises.lightgbm_ex()
    assert "optimum 26" in exercises.pulp_ex()
    assert "bt+ffn" in exercises.bt_ex()


def test_data_and_docs():
    assert "sqlglot" in exercises.sqlglot_ex()
    assert "sqlite-utils" in exercises.sqlite_utils_ex()
    with tempfile.TemporaryDirectory() as td:
        assert "PDF generated" in exercises.reportlab_ex(Path(td))
        assert "pretty_midi" in exercises.pretty_midi_ex(Path(td))
