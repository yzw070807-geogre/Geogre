"""Z3 exercise: solve a 5-person ordering puzzle, enumerate ALL solutions,
compare with brute force, then prove an over-constrained variant unsatisfiable.

Puzzle: A,B,C,D,E in a row. A not at an end; B left of C; D next to E;
E not first; C not last.
Run: python z3_puzzle.py   (needs: pip install z3-solver)
"""

import time
from itertools import permutations

import z3


def brute_force() -> list[str]:
    sols = []
    for perm in permutations("ABCDE"):
        pos = {c: i for i, c in enumerate(perm)}
        if pos["A"] in (0, 4):
            continue
        if pos["B"] > pos["C"]:
            continue
        if abs(pos["D"] - pos["E"]) != 1:
            continue
        if pos["E"] == 0 or pos["C"] == 4:
            continue
        sols.append("".join(perm))
    return sorted(sols)


def z3_solutions(extra: list | None = None) -> list[str]:
    pos = {c: z3.Int(f"pos_{c}") for c in "ABCDE"}
    s = z3.Solver()
    for c in "ABCDE":
        s.add(pos[c] >= 0, pos[c] <= 4)
    s.add(z3.Distinct(list(pos.values())))
    s.add(pos["A"] != 0, pos["A"] != 4)
    s.add(pos["B"] < pos["C"])
    s.add(z3.Or(pos["D"] - pos["E"] == 1, pos["E"] - pos["D"] == 1))
    s.add(pos["E"] != 0, pos["C"] != 4)
    for e in extra or []:
        s.add(e(pos))
    sols = []
    while s.check() == z3.sat:
        m = s.model()
        order = [""] * 5
        for c in "ABCDE":
            order[m[pos[c]].as_long()] = c
        sols.append("".join(order))
        # Block this exact assignment to enumerate the next solution.
        s.add(z3.Or([pos[c] != m[pos[c]] for c in "ABCDE"]))
    return sorted(sols)


def main() -> None:
    t0 = time.perf_counter()
    bf = brute_force()
    t_bf = time.perf_counter() - t0
    t0 = time.perf_counter()
    zs = z3_solutions()
    t_z3 = time.perf_counter() - t0
    print(f"brute force: {len(bf)} solutions {bf} in {t_bf * 1000:.1f} ms")
    print(f"z3         : {len(zs)} solutions {zs} in {t_z3 * 1000:.1f} ms")
    assert bf == zs, "Z3 and brute force disagree"

    # Is A's position forced? Check the set of A positions across solutions.
    print("A positions across solutions:", sorted({s.index("A") for s in zs}))

    # Over-constrain: also demand A first -> must be UNSAT (A not at an end).
    unsat = z3_solutions(extra=[lambda pos: pos["A"] == 0])
    print(f"with A forced first: {len(unsat)} solutions (expected 0 = UNSAT proof)")
    assert unsat == []
    print("OK: Z3 matches brute force; UNSAT variant proven.")


if __name__ == "__main__":
    main()
