"""SymPy exercise: derive the Kelly fraction symbolically, verify numerically.

Bet fraction f of bankroll on a coin that wins with prob p, pays b:1.
Expected log growth g(f) = p*log(1+b*f) + (1-p)*log(1-f).
Set dg/df = 0, solve for f, simplify, then plug in p=0.55, b=1.
Run: python kelly_sympy.py   (needs: pip install sympy)
"""

import sympy as sp


def main() -> None:
    f, p, b = sp.symbols("f p b", positive=True)
    g = p * sp.log(1 + b * f) + (1 - p) * sp.log(1 - f)
    dg = sp.diff(g, f)
    sols = sp.solve(sp.Eq(dg, 0), f)
    print("dg/df =", sp.simplify(dg))
    print("optimal f =", [sp.simplify(s) for s in sols])
    f_star = sp.simplify(sols[0])
    # Known closed form: f* = (b*p - (1-p)) / b
    assert sp.simplify(f_star - (b * p - (1 - p)) / b) == 0
    numeric = float(f_star.subs({p: sp.Rational(55, 100), b: 1}))
    print(f"p=0.55, b=1 -> f* = {numeric:.4f} ({numeric * 100:.1f}% of bankroll)")
    assert abs(numeric - 0.10) < 1e-9
    # Second derivative negative at optimum (maximum, not minimum).
    d2 = sp.N(sp.diff(g, f, 2).subs(f, f_star).subs({p: sp.Rational(55, 100), b: 1}))
    print("d2g/df2 at optimum:", float(d2), "(negative = maximum)")
    assert float(d2) < 0
    print("OK: symbolic derivation matches closed form and numeric check.")


if __name__ == "__main__":
    main()
