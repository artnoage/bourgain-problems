"""Lemma 4.4, exact rational arithmetic, R = 8..14 (and the claimed numerical bounds for l >= 10).

W = {+-1}^(l+1) = (w_1..w_l, w_0).  Everything is computed from the DEFINITION phi = R w_1 + w_2 + ... + w_l by
enumeration of the cube; the affine functions lambda, lambda^0 are found by solving the exact linear systems
E(1^c lam) = v_0, E(1^c lam w_j) = v_j.  mu^2 is rational; mu itself enters only linearly in quantities that vanish and
through mu <= 3/(2R) and |lam| + mu.
"""
from fractions import Fraction as Fr
import itertools, math
import sympy as sp

def test(R):
    l = R + 2
    # points of {+-1}^l with phi = 1, by enumeration
    Zpts = []
    for bits in range(1 << l):
        w = [1 if (bits >> i) & 1 else -1 for i in range(l)]
        if R * w[0] + sum(w[1:]) == 1:
            Zpts.append(tuple(w))
    assert len(Zpts) == l
    m = {}
    for w in Zpts:
        if w[0] == 1:
            assert sum(1 for j in range(1, l) if w[j] == 1) == 1
            m[w] = Fr(1, 2 * R)
        else:
            assert all(w[j] == 1 for j in range(1, l))
            m[w] = Fr(R - 1, 2 * R)
    assert sum(m.values()) == 1
    assert sum(m[w] * w[0] for w in Zpts) == Fr(1, R)
    for j in range(1, l):
        assert sum(m[w] * w[j] for w in Zpts) == 0
    # E over W of 1_Z(w) w_i w_j = 2^-l sum over Zpts  (w_0-coordinate free)
    n = l + 1
    G = [[Fr(0)] * n for _ in range(n)]
    for w in Zpts:
        u = (1,) + w
        for i in range(n):
            for j in range(n):
                G[i][j] += Fr(u[i] * u[j], 1 << l)
    tr = sum(G[i][i] for i in range(n))
    assert tr == Fr(l * (l + 1), 1 << l)
    A = sp.Matrix(n, n, lambda i, j: sp.Rational(int(i == j)) - sp.Rational(G[i][j].numerator, G[i][j].denominator))
    v1 = sp.zeros(n, 1); v1[1] = sp.Rational(-1, R)
    v0 = sp.zeros(n, 1); v0[0] = 1
    a1 = A.LUsolve(v1); a0 = A.LUsolve(v0)
    a1 = [Fr(int(t.p), int(t.q)) for t in a1]; a0 = [Fr(int(t.p), int(t.q)) for t in a0]
    sup1 = sum(abs(t) for t in a1); sup0 = sum(abs(t) for t in a0)
    # full enumeration over {+-1}^l of the needed expectations of 1^c lam etc. (w_0 handled exactly by hand)
    Zset = set(Zpts)
    N = 1 << l
    E_lam = Fr(0); E_lamw = [Fr(0)] * l; E_lam2 = Fr(0); E_1c = 0
    E_lam0 = Fr(0); E_lam0w = [Fr(0)] * l
    # exact integer arithmetic with a common denominator
    den = 1
    for t in a1 + a0: den = den * t.denominator // math.gcd(den, t.denominator)
    i1 = [int(t * den) for t in a1]; i0 = [int(t * den) for t in a0]
    s1 = 0; s1w = [0] * l; s2 = 0; s0 = 0; s0w = [0] * l; mx1 = 0; mx0 = 0
    for bits in range(N):
        w = tuple(1 if (bits >> i) & 1 else -1 for i in range(l))
        if w in Zset: continue
        E_1c += 1
        L1 = i1[0] + sum(i1[j + 1] * w[j] for j in range(l))
        L0 = i0[0] + sum(i0[j + 1] * w[j] for j in range(l))
        s1 += L1; s2 += L1 * L1; s0 += L0
        mx1 = max(mx1, abs(L1)); mx0 = max(mx0, abs(L0))
        for j in range(l):
            s1w[j] += L1 * w[j]; s0w[j] += L0 * w[j]
    E = lambda s, d=den: Fr(s, d * N)
    # chi = 2^(l+1) m 1_B + 1^c (lam + mu w0 w1)
    assert 1 + E(s1) == 1                                      # E chi = 1
    assert Fr(1, R) + E(s1w[0]) == 0                           # E chi w_1 = 0
    assert all(E(s1w[j]) == 0 for j in range(1, l))            # E chi w_j = 0
    assert E(s0) == 1 and all(E(s0w[j]) == 0 for j in range(l))   # chi_0
    mu2 = Fr(s2, den * den * N) / Fr(E_1c, N)
    # E(chi chi') = E 1^c (lam^2 - mu^2) = 0 by the definition of mu^2:
    assert Fr(s2, den * den * N) - mu2 * Fr(E_1c, N) == 0
    supl = Fr(mx1, den); supl0 = Fr(mx0, den)
    assert supl <= Fr(3, 2 * R) and mu2 <= Fr(9, 4 * R * R) and supl0 <= Fr(3, 2)
    mu_up = Fr(math.isqrt(mu2.numerator * 10**40 // mu2.denominator) + 1, 10**20)
    assert supl + mu_up <= Fr(4, R)
    assert 2 ** (l + 1) * Fr(R - 1, 2 * R) <= 2 ** l
    print("R=%2d l=%2d: |A|=|B|=%d, trace G=%.4f, R*sup|lam|=%.4f, R*mu=%.4f, R*sup(|lam|+mu)=%.4f, sup|lam0|=%.4f" % (
        R, l, len(Zpts), float(tr), float(R * supl), R * math.sqrt(mu2), float(R * (supl + mu_up)), float(supl0)))

for R in range(8, 15):
    test(R)

# the numerical bounds for all l >= 10
f = lambda l: (l + 1) ** 1.5 * l * 2.0 ** (-l)
assert 110 / 1024 <= 0.11 and f(10) / 0.89 <= 0.41
for l in range(10, 400):
    assert f(l + 1) < f(l) and (l + 1) * (l + 2) * 2.0 ** (-(l + 1)) < l * (l + 1) * 2.0 ** (-l)
print("bounds for l >= 10: trace <= %.4f, sqrt(l+1) l (l+1) 2^-l/0.89 <= %.4f; monotone" % (110 / 1024, f(10) / 0.89))
