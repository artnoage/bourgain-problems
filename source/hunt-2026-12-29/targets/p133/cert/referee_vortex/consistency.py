"""Referee check: agreement of text, JSON and outputs; versions; pi; -O; semantics of python-flint that program 1 needs."""
import json, re, subprocess, sys
from fractions import Fraction as Q
import mpmath as mp
import flint
from flint import arb, fmpq, ctx
ctx.prec = 400

txt = open("copies/CERT_VORTEX.md").read()
js = json.load(open("copies/certificate_vortex.json"))
oa = open("copies/out_vortex_arb.txt").read()
oi = open("copies/out_vortex_int.txt").read()

print("versions:", sys.version.split()[0], "python-flint", flint.__version__, "FLINT", getattr(flint, "__FLINT_VERSION__", "?"))

# ---- 1. table of Section 0 against JSON and outputs
tab = {int(a): (int(b), c, int(d)) for a, b, c, d in
       re.findall(r"^\| (\d) \| +(\d+) \| ([0-9.]+?)\.\.\. \| (\d+) \|$", txt, re.M)}
assert sorted(tab) == [0, 1, 2, 3, 4], tab
ok = True
for st in js["states"]:
    m, n = st["m"], int(st["n"])
    ok &= tab[m][0] == n and tab[m][2] == st["r1"]
    dec = tab[m][1]
    k = len(dec.split(".")[1])
    lo = Q(int(dec.replace(".", "")), 10**k)
    ok &= lo <= Q(n, 10**50) and Q(n+1, 10**50) <= lo+Q(1, 10**k)
    ok &= f"m = {m}:  alpha* in ({n}, {n+1}) / 10^50" in oa
    ok &= f"(A) R > 0 on (0,{st['r1']}];  R({st['r1']}) in" in oa and f"m = {m}: (A) R > 0 on (0,{st['r1']}]" in oi
print("n_m, r_1, decimals of alpha_m agree in text, JSON, outputs:", ok)

# ---- 2. intervals of the theorem: text = JSON; printed enclosures inside
mass_t = {int(m): (a, b) for a, m, b in re.findall(r"^\s+([0-9.]+)\s+<\s+\|\|W_(\d)\|\|²\s+<\s+([0-9.]+)", txt, re.M)}
rat_t = {int(m): (a, b) for a, m, b in re.findall(r"^\s+([0-9.]+)\s+<\s+\|\|W_(\d)\|\|²/\|\|W_0\|\|²\s+<\s+([0-9.]+)", txt, re.M)}
assert sorted(mass_t) == [0, 1, 2, 3, 4] and sorted(rat_t) == [1, 2, 3, 4]
same = all(tuple(s["mass"]) == mass_t[s["m"]] for s in js["states"]) and \
    all(tuple(s["ratio"]) == rat_t[s["m"]] for s in js["states"] if s["m"])
print("intervals of the theorem: text = JSON:", same)
D = lambda s: Q(s)
ma = [(D(a)-D(b), D(a)+D(b)) for a, b in re.findall(r"mass 2 pi int R\^2 r dr in \[([0-9.]+) \+/- ([0-9.e-]+)\]", oa)]
ra = [(D(a)-D(b), D(a)+D(b)) for a, b in re.findall(r"mass\(\d\)/mass\(0\) in \[([0-9.]+) \+/- ([0-9.e-]+)\]", oa)]
mi = [(D(a), D(b)) for a, b in re.findall(r"mass in \[([0-9.]+), ([0-9.]+)\]", oi)]
ri = [(D(a), D(b)) for a, b in re.findall(r"mass\(\d\)/mass\(0\) in \[([0-9.]+), ([0-9.]+)\]", oi)]
assert len(ma) == len(mi) == 5 and len(ra) == len(ri) == 4
for m in range(5):
    lo, hi = map(D, mass_t[m])
    for name, (a, b) in (("arb", ma[m]), ("int", mi[m])):
        assert lo < a and b < hi, (m, name)
    assert max(ma[m][0], mi[m][0]) < min(ma[m][1], mi[m][1])
    if m:
        lo, hi = map(D, rat_t[m])
        for (a, b) in (ra[m-1], ri[m-1]):
            assert lo < a and b < hi
        assert max(ra[m-1][0], ri[m-1][0]) < min(ra[m-1][1], ri[m-1][1])
        # quotient of the claimed mass intervals: consistent with, but wider than, the claimed ratio?
        q = (D(mass_t[m][0])/D(mass_t[0][1]), D(mass_t[m][1])/D(mass_t[0][0]))
        print(f"  m={m}: claimed ratio width {float(hi-lo):.1e}, quotient of claimed masses has width {float(q[1]-q[0]):.1e}")
print("printed enclosures of both programs lie strictly inside the intervals of the theorem and intersect: True")
print("15 - ratio(4) >", float(15-D(rat_t[4][1])), "> 0.000788:", 15-D(rat_t[4][1]) > Q("0.000788"))
print("R(r1) printed < 1e-10:", all(D(a)+D(b) < Q(1, 10**10) for a, b in re.findall(r"R\(\d+\) in \[([0-9.e-]+) \+/- ([0-9.e-]+)\],", oa)),
      len(re.findall(r"R\(\d+\) in \[([0-9.e-]+) \+/- ([0-9.e-]+)\],", oa)))

# ---- 3. pi of program 2
mp.mp.dps = 60
P, PD = 31415926535897932384626433832795028841, 10**37
print("PI_LO/PI_DEN < pi < (PI_LO+1)/PI_DEN:", mp.mpf(P)/PD < mp.pi < mp.mpf(P+1)/PD, " and with Arb:",
      bool(arb(fmpq(P, PD)) < arb.pi() and arb.pi() < arb(fmpq(P+1, PD))))

# ---- 4. python -O is refused
for f in ("verify_vortex_arb.py", "verify_vortex_int.py"):
    r = subprocess.run([sys.executable, "-O", "copies/"+f], capture_output=True, text=True)
    print("-O:", f, "exit", r.returncode, r.stderr.strip()[:60])

# ---- 5. semantics of python-flint used in program 1
x = arb(fmpq(1, 3))
assert not (x < x) and not (x <= x) and not (x > x) and not (x == x)           # inexact ball: nothing is certain
assert arb(1) <= arb(1) and not arb(1) < arb(1)
rad = arb(fmpq(1, 7))
b = arb(0, rad)
assert b.contains(rad) and b.contains(-rad)                                     # radius given by a ball: rounded outward
u = arb(0).union(arb(fmpq(1, 8)))
assert u.contains(arb(0)) and u.contains(arb(fmpq(1, 8))) and u.contains(arb(fmpq(1, 16)))
l, r = arb(fmpq(1, 3)), arb(fmpq(2, 3))
un = l.union(r)
assert un.contains(fmpq(1, 3)) and un.contains(fmpq(2, 3)) and un.contains(fmpq(1, 2))
y = arb(fmpq(-5, 3), fmpq(1, 100))
assert y.abs_upper() >= arb(fmpq(5, 3))+arb(fmpq(1, 100)) and y.abs_upper().is_exact()
assert y.upper() >= arb(fmpq(-5, 3))+fmpq(1, 100) and y.upper().is_exact()
z = arb(0, 1)**2
assert z.contains(0) and z.contains(1)
assert max(arb(2), arb(3)) == 3 and max(arb(3), arb(2)) == 3
assert (arb(2)**0) == 1
s = arb(fmpq(1, 3)).str(5)
mid, e = re.match(r"\[([0-9.e-]+) \+/- ([0-9.e-]+)\]", s).groups()
assert abs(Q(mid)-Q(1, 3)) <= Q(e)                                              # printed ball contains the number
print("python-flint semantics (certain comparisons, outward radius, union, upper, abs_upper, str): as needed")
