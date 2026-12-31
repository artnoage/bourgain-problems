"""Second derivation of Corollary 2: the identities behind the operators A_theta, B_theta (exact), and
the norm bounds 7 and 14 (floating point, random polynomials)."""
from fractions import Fraction as Fr
import numpy as np, random
random.seed(5); rng = np.random.default_rng(5)
def dist(l, M): l %= M; return min(l, M - l)
def star(l, M): l %= M; return l if 2 * l <= M else l - M
pos = lambda x: x if x > 0 else Fr(0)

def E(lam, M, th, eps):
    """int zeta^lam (1+eps Re(y zeta^-g)) omega_th(conj(x) zeta) dzeta as dict (n, e) -> k >= 0"""
    g = M // 2; d = {}
    for n, e, c in ((star(lam, M), 0, pos(1 - th * Fr(dist(lam, M), M))),
                    (star(lam - g, M), 1, eps * Fr(1, 2) * pos(1 - th * Fr(dist(lam - g, M), M))),
                    (star(lam + g, M), -1, eps * Fr(1, 2) * pos(1 - th * Fr(dist(lam + g, M), M)))):
        if c: d[(n, e)] = d.get((n, e), Fr(0)) + c
    return d
cnt = 0
for M in range(2, 301):
    g = M // 2
    for th, eps in ((Fr(2), 0), (Fr(8, 3), 0), (Fr(3), 1), (Fr(4), 1)):
        seen = {}
        for lam in range(M):
            d = E(lam, M, th, eps)
            assert sum(d.values()) <= 1
            if lam == 0: assert d == {(0, 0): Fr(1)}
            for (n, e) in d:
                assert (n + e * g - lam) % M == 0         # psi o h = chi
                assert (n, e) not in seen                 # the fibres are disjoint
                seen[(n, e)] = lam
                assert lam == 0 or (n, e) != (0, 0)
    for lam in range(1, M):
        if 8 * dist(lam, M) <= 3 * M:
            a, b = E(lam, M, Fr(2), 0), E(lam, M, Fr(8, 3), 0)
            tot = {k: 4 * a.get(k, 0) - 3 * b.get(k, 0) for k in set(a) | set(b)}
            assert tot == {(star(lam, M), 0): Fr(1)}
        else:
            assert 4 * dist(lam - g, M) <= M
            a, b = E(lam, M, Fr(3), 1), E(lam, M, Fr(4), 1)
            tot = {k: 2 * (4 * a.get(k, 0) - 3 * b.get(k, 0)) for k in set(a) | set(b) if (k[1] - 1) % 3 == 0}
            tot = {k: v for k, v in tot.items() if v}
            assert tot == {(star(lam - g, M), 1): Fr(1)}
        cnt += 1
print("identities for the small part (weights 4,-3; theta 2, 8/3) and for the big part (weights 4,-3; theta 3, 4; v^3=1): exact,", cnt, "pairs (N, lambda), N <= 300")

def sup1(coef):                                           # sup over T, coef: dict n -> a
    x = np.exp(2j * np.pi * np.arange(4096) / 4096)
    return abs(sum(a * x ** n for n, a in coef.items())).max()
worst_s = worst_b = 0
for _ in range(3000):
    M = random.choice([5, 8, 9, 12, 16, 17, 24, 31, 40])
    small = [l for l in range(1, M) if 8 * dist(l, M) <= 3 * M]; big = [l for l in range(1, M) if 8 * dist(l, M) > 3 * M]
    z = np.exp(2j * np.pi * np.arange(M) / M)
    for part, name in ((small, "s"), (big, "b")):
        if not part: continue
        F = random.sample(part, random.randint(1, len(part)))
        a = rng.normal(size=len(F)) + 1j * rng.normal(size=len(F))
        p = abs(sum(c * z ** l for c, l in zip(a, F))).max()
        if name == "s": worst_s = max(worst_s, sup1({star(l, M): c for c, l in zip(a, F)}) / p)
        else: worst_b = max(worst_b, sup1({star(l - M // 2, M): c for c, l in zip(a, F)}) / p)   # |y| = 1 factors out
print("largest quotients found: small part %.3f (bound 7), big part %.3f (bound 14)" % (worst_s, worst_b))
