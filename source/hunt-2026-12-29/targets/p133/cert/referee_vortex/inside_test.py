"""Referee's test of the changed helper `inside` of verify_vortex_int.py (version of 05:08) and of its two calls."""
import ast
import json
import random
import sys
from fractions import Fraction as Q
sys.dont_write_bytecode = True
sys.path.insert(0, "copies")
import verify_vortex_int as V

random.seed(7)
src = open("copies/verify_vortex_int.py").read()
calls = [ast.unparse(n) for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "inside"]
print("calls of inside:", *calls, sep="\n   ")

# 1. definition: inside(low, high, (a, b)) == (a < low and high < b), exact rational arithmetic, random and boundary cases
n = bad = 0
for _ in range(200000):
    ka, kb = random.randint(1, 6), random.randint(1, 6)
    a, b = (f"{random.randint(0, 20)}.{random.randint(0, 10**k-1):0{k}d}" for k in (ka, kb))
    d0, d1 = random.randint(1, 10**7), random.randint(1, 10**7)
    if random.random() < 0.3:                                   # low = a or high = b exactly, or off by one unit
        lo = (int(a.replace(".", ""))+random.choice([-1, 0, 1]), 10**ka)
        hi = (int(b.replace(".", ""))+random.choice([-1, 0, 1]), 10**kb)
    else:
        lo, hi = (random.randint(0, 20*d0), d0), (random.randint(0, 20*d1), d1)
    want = Q(a) < Q(*lo) and Q(*hi) < Q(b)
    bad += V.inside(lo, hi, (a, b)) != want
    n += 1
print(f"inside against exact fractions: {n} cases, {bad} differences")

# 2. the values which the program passes: recomputed here with Fractions from the values returned by verify_state
st = json.load(open("copies/certificate_vortex.json"))["states"]
M = {}
for s in st:
    M[s["m"]] = V.verify_state(s["m"], int(s["n"]), s["r1"], s["mass"])
u = V.ONE
for s in st:
    m = s["m"]
    lo, hi = M[m]
    assert 0 < lo <= hi
    p0, p1 = Q(V.PI_LO, V.PI_DEN), Q(V.PI_LO+1, V.PI_DEN)
    c = [Q(x) for x in s["mass"]]
    ok = c[0] < 2*p0*Q(lo, u) and 2*p1*Q(hi, u) < c[1]
    line = f"m = {m}: mass inside (Fractions): {ok}"
    if m:
        r = Q(lo, M[0][1]), Q(hi, M[0][0])
        c = [Q(x) for x in s["ratio"]]
        ok = c[0] < r[0] <= r[1] < c[1]
        line += f"; ratio inside (Fractions): {ok}"
        e = Q(1, 10**len(s["ratio"][0].split(".")[1]))
        arg = ((M[m][0], M[0][1]), (M[m][1], M[0][0]))
        dec = lambda q: (lambda k: f"{k//10**24}.{k%10**24:024d}")(int(q*10**24))
        assert V.inside(*arg, s["ratio"])
        wrong = [(dec(c[0]+w*e), dec(c[1]+w*e)) for w in (-2, 2)]                              # shifted claims
        wrong += [(dec((r[0]+r[1])/2), s["ratio"][1]), (s["ratio"][0], dec((r[0]+r[1])/2))]     # claims which cut the enclosure
        line += f"; 4 wrong claims rejected: {not any(V.inside(*arg, w) for w in wrong)}"
        line += f"; old checks equivalent: {all(c[0] < x < c[1] for x in r)}"
    print(line, flush=True)
