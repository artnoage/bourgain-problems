"""Small exact checks for the audit of Section 21 (evidence and algebra, not a proof of the lemma).

1. Remark 1 after Lemma 21.3: k in R_6, k.J^L, exponent of Pi(k), for several (y,z), all p <= 200.
2. Remark 2: k in R_8, k.J^L = c_0 B^-L, B = 2, exact, p <= 40.
3. The four factorisations (q1-e)(q2-e) = (e^2-s)/2 of the second derivation (sympy).
4. Blocks with two against two signs: brute force, no solution with A' != 0 for p > 60 when alpha*beta = -(2Dp+E)
   (all integers w > y+z in a range, regardless of B).
5. Comment 3 in 21.6: B = 18, N = 1: min |k.J*| B^p >= 1 for all integer vectors with |k|_1 <= 6 (p <= 3), and the interval for theta.
6. The largest exceptional values B with B^-y + B^-z = 1.
"""
from fractions import Fraction as Fr
from itertools import product
from math import isqrt, log, sqrt
import sympy as sp


def in_R(k, K):
    return (sum(abs(c) for c in k.values()) <= K and sum(k.values()) == 0
            and sum(n * c for n, c in k.items()) == 0 and sum(n * n * c for n, c in k.items()) == 0)


def add(k, n, c):
    k[n] = k.get(n, 0) + c
    if k[n] == 0:
        del k[n]


print("1. Remark 1")
x = sp.symbols('x', positive=True)
for y, z in [(1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (1, 7), (3, 5)]:
    pol = sp.Poly(x**z - x**(z - y) - 1, x)       # B^-y + B^-z = 1
    B = max(r for r in pol.nroots(n=40) if r.is_real)
    ok = True
    exps = []
    for p in range(1, 201):
        k = {}
        for n in (5*p + y + 2*z, 5*p + 2*y + z, -p):
            add(k, n, 1)
        for n in (7*p + 2*y + 2*z, p + y, p + z):
            add(k, n, -1)
        L = 5*p + 2*y + z
        ok &= in_R(k, 6) and sum(abs(c) for c in k.values()) == 6
        # k.J^L / c_0 as a polynomial in 1/B: coefficients by modulus
        hat = {}
        for n, c in k.items():
            if abs(n) <= L:
                hat[abs(n)] = hat.get(abs(n), 0) + c
        inner = {j: c for j, c in hat.items() if j < L and c}
        # inner part must be B^-p (1 - B^-y - B^-z) = 0
        want = {}
        for j, c in ((p, 1), (p + y, -1), (p + z, -1)):
            want[j] = want.get(j, 0) + c
        ok &= inner == {j: c for j, c in want.items() if c}
        ok &= hat[L] == (2 if y == z else 1)
        # exponent: log Pi / log r with b_q^2 = B^-min(|q|,L)
        exps.append(sum(min(abs(n), L)*abs(c) for n, c in k.items())/2/L)
    print(f"   (y,z)=({y},{z}) B={float(B):.6f} all ok={ok}  exponent at p=200: {exps[-1]:.5f} (9/5 in the limit)")

print("2. Remark 2")
ok = True
for p in range(1, 41):
    pp, q = 3*p + 1, 4*p*p + 7*p + 2
    k = {}
    for n, c in ((p, 1), (-(p + 1), -2), (pp, -1), (pp + 1, 1), (-(pp + 1), 1), (q, 1), (q + 1, -1)):
        add(k, n, c)
    L = q + 1
    s = sum(c*Fr(1, 2**abs(n)) for n, c in k.items() if abs(n) <= L)
    ok &= in_R(k, 8) and sum(abs(c) for c in k.values()) == 8 and abs(s) == Fr(1, 2**L)
    sign = 1 if s > 0 else -1
print("   k in R_8, |k.J^L| = c_0 2^-L for p<=40:", ok, " sign of k.J^L:", sign)

print("3. factorisations")
p, y, z = sp.symbols('p y z')
s = (p + y)**2 + (p + z)**2 - p**2
for e, f in ((3*p + y + z, (2*p + y)*(2*p + z)), (p + y + z, y*z), (p + y - z, -z*(2*p + y)), (p + z - y, -y*(2*p + z))):
    print("   e =", e, ":", sp.expand((e**2 - s)/2 - f) == 0)
q1, q2, e, S = sp.symbols('q1 q2 e S')
q3 = q1 + q2 - e
print("   identity (q1-e)(q2-e)=(e^2-s)/2:", sp.expand((q1 - e)*(q2 - e) - (e**2 - (q1**2 + q2**2 - q3**2))/2) == 0)

print("4. two against two signs, A' != 0")
worst = 0
cnt = 0
for yy in range(1, 9):
    for zz in range(1, 9):
        for w in range(yy + zz + 1, 40):
            D, E = w - yy - zz, w*w - yy*yy - zz*zz
            for P in range(0, 2000):
                for s1, s2, s3, s4 in product((1, -1), repeat=4):
                    if s1 + s2 + s3 + s4 == 0:
                        continue
                    # momentum: q1 + s1 P + s4 (P+w) = q2 + s2 (P+y) + s3 (P+z)  -> alpha = q1 - q2
                    al = s2*(P + yy) + s3*(P + zz) + s1*P + s4*(P + w)
                    if al == 0:
                        continue
                    num = -(2*D*P + E)
                    if num % al:
                        continue
                    be = num//al
                    if (al + be) % 2:
                        continue
                    cnt += 1
                    worst = max(worst, P)
            # keep the run short
        # end w
print("   solutions with A' != 0:", cnt, " largest p that occurs (y,z<=8, w<40, p<2000):", worst)

print("5. Comment 3, B = 18, N = 1, K = 6")
B = 18
lo, hi = sqrt(2/(B*B - 1)), 1/12
print("   288 N^2 =", 288, "< B^2-1 =", B*B - 1, "; theta in (%.5f, %.5f) nonempty: %s" % (lo, hi, lo < hi))
mn = None
P = 3
idx = range(0, P + 1)          # only hat k matters
for hat in product(range(-6, 7), repeat=P + 1):
    if sum(map(abs, hat)) <= 6:
        v = abs(sum(c*B**(P - j) for j, c in enumerate(hat)))
        if v and (mn is None or v < mn):
            mn = v
print("   min |P(B)| over nonzero values:", mn)

print("6. largest exceptional values of B = e^{2a}")
vals = []
for yy in range(1, 12):
    for zz in range(yy, 60):
        f = lambda t: t**(-yy) + t**(-zz) - 1
        a, b = 1.0000001, 2.0
        for _ in range(200):
            m = (a + b)/2
            if f(m) > 0:
                a = m
            else:
                b = m
        vals.append((b, yy, zz))
vals.sort(reverse=True)
print("   ", [(round(v, 5), yy, zz) for v, yy, zz in vals[:8]])
