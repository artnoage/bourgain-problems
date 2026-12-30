#!/usr/bin/env python3
"""
Referee's mutation tests.  Copies of the two programs are changed in memory (exact string replacement, the number of
replaced places is checked) and verify_state plus the check against the claimed mass interval is run.
Expected: every mutation of the equation, of a recurrence, of the data or of the mass weight is rejected (or gives a mass
outside the claimed interval).  Group "undetectable": bounds removed; these can only be checked by reading.
Usage: mutate.py arb|int
"""
import contextlib
import io
import json
import re
import sys
import time

DATA = json.load(open("copies/certificate_vortex.json"))["states"]

ARB = [
    ("original", []),
    ("(9): sign of (n^2-m^2) a_n", [("-(n*n-m*m)*a[n]/rho**2", "+(n*n-m*m)*a[n]/rho**2", 1)]),
    ("(9): sign of (n+1)(2n+1) a_{n+1}", [("s = g[n]-(n+1)*(2*n+1)", "s = g[n]+(n+1)*(2*n+1)", 1)]),
    ("(9): 2n+1 -> 2n+2", [("s = g[n]-(n+1)*(2*n+1)", "s = g[n]-(n+1)*(2*n+2)", 1)]),
    ("(9): sign of 2 g_{n-1}/rho", [("s += 2*g[n-1]/rho", "s -= 2*g[n-1]/rho", 1)]),
    ("(9): sign of g_{n-2}/rho^2", [("s += g[n-2]/rho**2", "s -= g[n-2]/rho**2", 1)]),
    ("(9): sign of the cube", [("g.append(a[n]-total(", "g.append(a[n]+total(", 1)]),
    ("(9): m^2 -> m^2+1", [("-(n*n-m*m)*a[n]/rho**2", "-(n*n-m*m-1)*a[n]/rho**2", 1)]),
    ("(9): m^2 -> m", [("-(n*n-m*m)*a[n]/rho**2", "-(n*n-m)*a[n]/rho**2", 1)]),
    ("(9): m^2 dropped", [("-(n*n-m*m)*a[n]/rho**2", "-(n*n)*a[n]/rho**2", 1)]),
    ("Lemma 3: n+1+m -> n+2+m", [("(4*(n+1)*(n+1+m))", "(4*(n+1)*(n+2+m))", 1)]),
    ("Lemma 3: c_{n-m} -> c_n", [("(c[n-m] if n >= m else 0)", "c[n]", 1)]),
    ("Lemma 3: sign of c_{n-m}", [("a[n]-(c[n-m] if n >= m else 0)", "a[n]+(c[n-m] if n >= m else 0)", 1)]),
    ("Lemma 3: R' with 2n instead of 2n+m", [("(2*n+m)*a[n]*h**(2*n)", "(2*n)*a[n]*h**(2*n)", 1)]),
    ("mass: h/(n+2) -> h/(n+1)", [("rho/(n+1)+h/(n+2)", "rho/(n+1)+h/(n+1)", 1)]),
    ("mass: first step 2n+2m+2 -> 2n+2m+1", [("(2*n+2*m+2) for n", "(2*n+2*m+1) for n", 1)]),
    ("undetectable: tail = 0", [("arb(0).union(tail)", "arb(0)", 1)]),
    ("undetectable: remainders of Lemma 4 = 0", [("ru, rv, rM = pm(C*geo(x)), pm(C/h*geo1(x)), pm(C*C*h*(rho+h)*geo(x))", "ru = rv = rM = arb(0)", 1)]),
]

INT = [
    ("original", []),
    ("defect: sign of s g_n", [("-s*g_[n]-(g_[n-1]", "+s*g_[n]-(g_[n-1]", 1)]),
    ("defect: sign of g_{n-1}", [("-s*g_[n]-(g_[n-1]", "-s*g_[n]+(g_[n-1]", 1)]),
    ("P only: sign of (n+1)(n+2m+1) c_{n+1}", [("(g[n-1] if n else 0)-(n+1)*(n+2*m+1)*S*c[n+1]", "(g[n-1] if n else 0)+(n+1)*(n+2*m+1)*S*c[n+1]", 1)]),
    ("P only: a rounding error 2^-200 in c_7", [("    return c\n\n\ndef one_step", "    c[7] += 1 << (F-200)\n    return c\n\n\ndef one_step", 1)]),
    ("equation: 2m+1 -> 2m+2 in P and defect", [("(n+1)*(n+2*m+1)", "(n+1)*(n+2*m+2)", 2), ("(S*(n+2)*(n+2*m+2))", "(S*(n+2)*(n+2*m+3))", 1)]),
    ("equation: sign of the cube in P and defect", [("-sum(w[i]*cube[n-i]", "+sum(w[i]*cube[n-i]", 1), ("g = [-y for y in", "g = [y for y in", 1)]),
    ("equation: x^(2m) -> x^(2m+1) in the cube", [("power_of_x(s, 2*m)\n", "power_of_x(s, 2*m+1)\n", 1), ("power_of_x(s, 2*m))]", "power_of_x(s, 2*m+1))]", 1), ("range(min(n, 2*m)+1)", "range(min(n, 2*m+1)+1)", 1)]),
    ("doubling: v' not doubled", [("8, 3, 2*c1, 2*e1", "8, 3, c1, e1", 1)]),
    ("mass: x^(2m+1) -> x^(2m)", [("q = product(sq, power_of_x(s, 2*m+1))", "q = product(sq, power_of_x(s, 2*m))", 1)]),
    ("mass: h^(2m+2) -> h^(2m+1)", [("(F+j*(2*m+2))", "(F+j*(2*m+1))", 1)]),
    ("undetectable: tail = 0", [("high += ceil_div(U*U*(2*r1+1)*ONE, 4*(ONE*ONE-U*U))", "pass", 1)]),
]


def run(which, src, m, n, claim, r1):
    ns = {"__name__": "mutant", "__file__": "mutant.py"}
    out = io.StringIO()
    t = time.process_time()
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(src, "mutant.py", "exec"), ns)
            if which == "arb":
                mass = ns["verify_state"](m, n, r1)
                ok = ns["inside"](mass, claim)
            else:
                ns["verify_state"](m, n, r1, claim)
                ok = True
        mm = re.search(r"mass.*", out.getvalue())
        res = ("ACCEPTED " if ok else "REJECTED: mass outside the claimed interval; ")+(mm.group(0)[:95] if mm else "")
    except (AssertionError, ZeroDivisionError, ValueError, OverflowError) as e:
        tb = e.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        line = src.split("\n")[tb.tb_lineno-1].strip() if tb.tb_frame.f_code.co_filename == "mutant.py" else "?"
        res = f"REJECTED in {tb.tb_frame.f_code.co_name}: {line}"
    return f"{res}   [{time.process_time()-t:.1f} s]"


if __name__ == "__main__":
    which = sys.argv[1]
    base = open(f"copies/verify_vortex_{which}.py").read()
    for st in DATA:                                                              # data mutations: n -+ 1, all m
        for off in (-1, 1):
            print(f"{which} | m = {st['m']} | n {off:+d} | {run(which, base, st['m'], int(st['n'])+off, st['mass'], st['r1'])}", flush=True)
    for name, reps in (ARB if which == "arb" else INT):
        src = base
        for a, b, k in reps:
            assert src.count(a) == k, (name, a, src.count(a))
            src = src.replace(a, b)
        for m in (1, 4):
            st = DATA[m]
            print(f"{which} | m = {m} | {name} | {run(which, src, m, int(st['n']), st['mass'], st['r1'])}", flush=True)
    print("done", flush=True)
