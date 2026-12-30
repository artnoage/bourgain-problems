"""Ratios from the third verification (exact fractions), comparison with the theorem and with both programs; R(r1) < 1e-10 in program 2."""
import json, re, sys
from fractions import Fraction as Q
st = json.load(open("copies/certificate_vortex.json"))["states"]
M = {m: [Q(s) for s in json.load(open(f"out_third_{m}.json"))] for m in range(5)}
oa, oi = open("copies/out_vortex_arb.txt").read(), open("copies/out_vortex_int.txt").read()
A = [(Q(a)-Q(b), Q(a)+Q(b)) for a, b in re.findall(r"mass 2 pi int R\^2 r dr in \[([0-9.]+) \+/- ([0-9.e-]+)\]", oa)]
I = [(Q(a), Q(b)) for a, b in re.findall(r"mass in \[([0-9.]+), ([0-9.]+)\]", oi)]
RI = [(Q(a), Q(b)) for a, b in re.findall(r"mass\(\d\)/mass\(0\) in \[([0-9.]+), ([0-9.]+)\]", oi)]
f = lambda q: f"{(q*10**24).__floor__()//10**24}.{(q*10**24).__floor__()%10**24:024d}"
for m in range(5):
    lo, hi = M[m]
    c = [Q(s) for s in st[m]["mass"]]
    print(f"m={m} third: [{f(lo)}, {f(hi)}] inside claim: {c[0] < lo and hi < c[1]}; meets program 1: {lo <= A[m][1] and A[m][0] <= hi}; meets program 2: {lo <= I[m][1] and I[m][0] <= hi}")
    if m:
        r = (lo/M[0][1], hi/M[0][0])
        c = [Q(s) for s in st[m]["ratio"]]
        k = r[0].__floor__()
        print(f"      ratio: [{f(r[0])}, {f(r[1])}] inside claim: {c[0] < r[0] and r[1] < c[1]}; no integer: {k < r[0] and r[1] < k+1}; meets program 2: {r[0] <= RI[m-1][1] and RI[m-1][0] <= r[1]}")
print("15 - ratio(4) >=", f(15-M[4][1]/M[0][0]))
sys.path.insert(0, "copies")
sys.dont_write_bytecode = True
import verify_vortex_int as V
for s in st:
    U, lo, hi = V.integrate(s["m"], int(s["n"]), 1, s["r1"], "A")
    print(f"program 2, m={s['m']}: upper bound of R(r1) = {U/V.ONE:.6e}; < 1e-10: {U*10**10 < V.ONE}")
