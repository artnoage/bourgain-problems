"""Negative controls (not part of the proof): with wrong data the programs must not pass.  Exit status 0 only if every line is as expected."""
import contextlib
import io
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from fractions import Fraction as Fr
from flint import fmpq
import verify_sp2 as v1
import verify_sp2_second as v2
import verify_unique as vu


def run(mod, changes):
    """Runs mod.main() with changed data.  Returns whether it passed (exit status 0, last line PASS) and the first failed check."""
    old = {k: getattr(mod, k) for k in changes}
    for k, x in changes.items():
        setattr(mod, k, x)
    mod.CHECKS.clear()
    mod.FAILED.clear()
    out, status, text = io.StringIO(), 1, ""
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            status = mod.main()
        text = mod.FAILED[0] if mod.FAILED else ""
    except ArithmeticError as e:                 # the program stops: exit status 1, no line PASS
        text = f"stopped: {e}"
    for k, x in old.items():
        setattr(mod, k, x)
    passed = status == 0 and out.getvalue().splitlines()[-1].startswith("PASS")
    return passed, text


P1, P2 = v1.PROBLEMS, v2.PROBLEMS
main_case = (fmpq(1, 20),)
TESTS = (                                        # name, module, changes, must the program pass?
    ("1: unchanged (delta = 1/20)", v1, dict(DELTAS=main_case), True),
    ("1: M0+1", v1, dict(M0=v1.M0+1, DELTAS=main_case), False),
    ("1: M0-1", v1, dict(M0=v1.M0-1, DELTAS=main_case), False),
    ("1: delta = 1/10", v1, dict(DELTAS=(fmpq(1, 10),)), False),
    ("1: delta = 3/20", v1, dict(DELTAS=(fmpq(3, 20),)), False),
    ("1: f = Q_1 instead of Q_1+(7/20)Q_2 in (B)", v1, dict(PROBLEMS=(("B", 1, 0, v1.source(0, 1, 0)),), DELTAS=main_case), False),
    ("1: V_1 instead of V_2 in (D)", v1, dict(PROBLEMS=(("D", 3, 1, None),), DELTAS=main_case), False),
    ("2: unchanged", v2, {}, True),
    ("2: M0+1", v2, dict(M0=v2.M0+1), False),
    ("2: M0-1", v2, dict(M0=v2.M0-1), False),
    ("2: r0 = 21/16 in (A')", v2, dict(PROBLEMS=(P2[0][:4]+(Fr(21, 16),),)), False),
    ("2: r0 = 1 in (A')", v2, dict(PROBLEMS=(P2[0][:4]+(Fr(1),),)), False),
    ("2: r0 = 9/4 in (B')", v2, dict(PROBLEMS=(P2[1][:4]+(Fr(9, 4),),)), False),
    ("2: V_1 instead of V_2 in (D')", v2, dict(PROBLEMS=(("D'", 3, 1, None, None),)), False),
    ("unique: (a) for lam in [1/20,1/10]", vu, dict(RANGES=(("a", fmpq(1, 20), fmpq(1, 10)),)), False),
    ("unique: (b) for lam in [0,1/50]", vu, dict(RANGES=(("b", fmpq(0), fmpq(1, 50)),)), False),
    ("unique: (b) for lam in [3/10,2/5]", vu, dict(RANGES=(("b", fmpq(3, 10), fmpq(2, 5)),)), False),
    ("unique: (c) for lam in [1/5,1/4]", vu, dict(RANGES=(("c", fmpq(1, 5), fmpq(1, 4)),)), False),
)
unexpected = 0
for name, mod, changes, must_pass in TESTS:
    passed, text = run(mod, changes)
    unexpected += passed != must_pass
    print(f"{'as expected' if passed == must_pass else 'UNEXPECTED'}:  {name:44s} -> {'PASS' if passed else 'does not pass;  ' + text[:110]}", flush=True)
print(f"{len(TESTS)} controls, {unexpected} unexpected")
sys.exit(1 if unexpected else 0)
