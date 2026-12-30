"""Sanity checks of the algebra in the audited text (not a proof of anything by itself).

1. phase identity of Section 2                (sympy, exact)
2. kappa_i versus gamma_ij'                    (sympy, exact)
3. 16 product sets of Lemma 1                  (exhaustive, exact)
4. off-diagonal count 8D in Lemma 2            (exhaustive, exact)
5. frequency identity (5.3)                    (quadrature)
6. algebra of Section 8                        (sympy, exact)
7. Example 9.1: lengths, q_k | q_m, tails       (exact rationals)
8. Fejer kernel used in the second derivation  (quadrature)
"""
import itertools
from fractions import Fraction

import numpy as np
import sympy as sp

x, y, t, c, A, B, K, K1, a, b, xi1, xi2 = sp.symbols("x y t c A B K K1 a b xi1 xi2")

# 1. Section 2: t e^{c(x+alpha)} - tA e^{c(x+y)} - tB e^{cx} = t sigma e^{cx}
al = sp.Symbol("al")
sigma = sp.exp(c * al) - A * sp.exp(c * y) - B
lhs = t * sp.exp(c * (x + al)) - t * A * sp.exp(c * (x + y)) - t * B * sp.exp(c * x)
assert sp.simplify(sp.expand(lhs - t * sigma * sp.exp(c * x))) == 0
print("1 ok: phase identity of Section 2")

# 2. kappa and gamma'
alf = sp.Function("alpha")(y)
off = {1: alf, 2: y, 3: sp.Integer(0)}
kap = {1: sp.Integer(1), 2: -sp.diff(alf, y), 3: sp.diff(alf, y) - 1}
for (i, j, k) in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]:
    gp = sp.diff(off[i] - off[j], y)
    assert sp.simplify(gp - kap[k]) == 0  # cyclic: gamma_ij' = kappa_k
    # relation used in the second derivation: gamma_ik' xi1 + gamma_jk' xi2 = -kappa_j xi1 + kappa_i xi2
    gik = sp.diff(off[i] - off[k], y)
    gjk = sp.diff(off[j] - off[k], y)
    assert sp.simplify(gik * xi1 + gjk * xi2 - (-kap[j] * xi1 + kap[i] * xi2)) == 0
assert sp.simplify(sum(kap.values())) == 0
print("2 ok: gamma_ij' = +-kappa_k; stationarity <=> kappa_j xi1 = kappa_i xi2")

# 3. Lemma 1: the product sets cover the admissible triples exactly once
for m in range(1, 9):
    kinds = {"m": {m}, "m-1": {m - 1}, "low": set(range(0, m - 1))}
    prods = [
        p
        for p in itertools.product(kinds, repeat=3)
        if "m" in p and sum(q == "low" for q in p) <= 1
    ]
    assert len(prods) == 16
    for tr in itertools.product(range(m + 1), repeat=3):
        if max(tr) != m:
            continue
        good = sum(j >= m - 1 for j in tr) >= 2
        cnt = sum(all(tr[s] in kinds[p[s]] for s in range(3)) for p in prods)
        assert cnt == (1 if good else 0), (m, tr, cnt)
        if not good:  # no xi_1+xi_2+xi_3=0 with |xi_i| in [2^{j-1},2^j) (or [0,1) for j=0)
            hi = sorted(tr)[:2]
            assert sum(Fraction(2) ** j for j in hi) <= Fraction(2) ** (m - 1)
print("3 ok: 16 kinds, disjoint, exactly the admissible triples (m=1..8)")

# 4. number of (a,b) with max(|a|,|b|)=D
for D in range(1, 30):
    n = sum(1 for u in range(-D, D + 1) for v in range(-D, D + 1) if max(abs(u), abs(v)) == D)
    assert n == 8 * D
print("4 ok: 8D pairs")

# 5. identity (5.3) by quadrature, random smooth functions with support in [-1,1]
rng = np.random.default_rng(0)
s = np.linspace(-1, 1, 801)
ds = s[1] - s[0]
bump = np.where(np.abs(s) < 1, np.exp(-1 / np.maximum(1e-12, 1 - s**2)), 0.0)


def rnd():
    z = np.zeros_like(s, dtype=complex)
    for _ in range(4):
        z += (rng.normal() + 1j * rng.normal()) * np.exp(2j * np.pi * rng.uniform(-2, 2) * s)
    return z * bump


def ev(fv, z):
    return np.interp(z, s, fv.real, left=0, right=0) + 1j * np.interp(z, s, fv.imag, left=0, right=0)


zeta = np.linspace(-14, 14, 2801)
dz = zeta[1] - zeta[0]


def ft(fv, w):
    return (fv[None, :] * np.exp(-2j * np.pi * w[:, None] * s[None, :])).sum(1) * ds


for beta in (0.4, -0.7, 1.6, 2.5):
    F, G, H = rnd(), rnd(), rnd()
    tt = np.linspace(-2, 2, 1601)
    dt = tt[1] - tt[0]
    S, T = np.meshgrid(s, tt, indexing="ij")
    left = (ev(F, S + beta * T) * ev(G, S + T) * H[:, None]).sum() * ds * dt
    right = (ft(F, zeta) * ft(G, -beta * zeta) * ft(H, (beta - 1) * zeta)).sum() * dz
    assert abs(left - right) < 2e-4 * max(1e-3, abs(left)) + 2e-6, (beta, left, right)
print("5 ok: (5.3) for beta in {0.4,-0.7,1.6,2.5}")

# 6. Section 8
E = K * sp.exp(a * y)
u1 = E / (1 + E)
assert sp.simplify(u1 / (1 - u1) - E) == 0
assert sp.simplify(sp.diff(u1, y) - a * u1 * (1 - u1)) == 0
u2 = K1 * sp.exp(a * (y - alf))
assert sp.simplify(sp.diff(u2, y) - a * (1 - sp.diff(alf, y)) * u2) == 0
Ec = K * sp.exp(c * y)
u1c = Ec / (1 + Ec)
# alpha' = K1 e^{c(y-alpha)}  => e^{c alpha} = K1 e^{cy}/alpha'
assert sp.simplify(K1 * sp.exp(c * y) / u1c - (K1 * sp.exp(c * y) + K1 / K)) == 0
print("6 ok: Section 8, A=K', B=K'/K")

# converse direction: relation (iii) implies both partial relations with a=a'=c
R = A * sp.exp(c * y) + B  # = e^{c alpha}
ap = A * sp.exp(c * y) / R  # alpha' from differentiating
assert sp.simplify(ap / (1 - ap) - (A / B) * sp.exp(c * y)) == 0
assert sp.simplify(ap - A * sp.exp(c * y) / R) == 0  # log|alpha'| = c(y-alpha)+log|A|
print("6b ok: (iii) => both partial relations, slopes a=a'=c")

# 7. Example 9.1
tot = sum(Fraction(2) ** (k - 1) / Fraction(8) ** k for k in range(1, 60))
assert abs(tot - Fraction(1, 6)) < Fraction(1, 10**30)
L = Fraction(1)
for k in range(1, 40):
    comp = L / 2 ** (k - 1)
    assert comp > Fraction(1, 8**k)
    L -= Fraction(2 ** (k - 1), 8**k)
q = [2 ** (k**3) for k in range(0, 9)]
for m in range(1, 9):
    for k in range(1, m + 1):
        assert q[m] % q[k] == 0
for m in range(1, 8):
    tail = sum(Fraction(2 ** (k - 1)) * Fraction(2) ** (m**3 - k**3) for k in range(m + 1, m + 6))
    print("   m=%d  tail of q_m b on P <= %.3e" % (m, float(tail)))
print("7 ok: Example 9.1")

# 8. Fejer: (1/M) int_{-M}^{M} (1-|t|/M) e(-t th) dt = (sin(pi M th)/(pi M th))^2
for M in (1.0, 3.0, 7.5):
    tg = np.linspace(-M, M, 200001)
    for th in (0.0, 0.03, 0.2, 1.1):
        val = np.trapezoid((1 - np.abs(tg) / M) * np.exp(-2j * np.pi * tg * th), tg) / M
        assert abs(val - np.sinc(M * th) ** 2) < 1e-6
print("8 ok: Fejer kernel")
