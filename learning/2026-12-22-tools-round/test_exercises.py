"""Tests for the 2026-12-22 learning exercises. Run: python -m pytest -q
Skips cleanly when z3/sympy are not installed.
"""

import pytest

z3 = pytest.importorskip("z3")
sp = pytest.importorskip("sympy")

from kelly_sympy import main as kelly_main
from z3_puzzle import brute_force, z3_solutions


def test_z3_matches_brute_force():
    assert z3_solutions() == brute_force() == ["BACDE", "BACED", "BCADE", "BCAED"]


def test_z3_unsat_variant():
    assert z3_solutions(extra=[lambda pos: pos["A"] == 0]) == []


def test_kelly_main_runs():
    kelly_main()
