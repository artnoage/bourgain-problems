"""Lemma 2.4 and the counting inequality of the second derivation.

(A) random small families in several groups: exact check of
      1 <= sum_{m in R, |m| >= k-n} C(s-|m|, k-|m|)/C(s,k)          for n <= k <= s        (count)
      I >= (s/(2k))^(k-n)                                           for n <= k <= s/2      (bound)
    where n = q(family), I = int prod(1+Re chi_i) = sum_{m in R} 2^{-|m|}.
(B) s >= 300 n: exact check of I >= e^{s/60} (and of I >= e^{s/6}) for families from A in Z, Z^2, F_2^d, F_3^d, Z/M, ...
"""
import random, sys, time
from fractions import Fraction
from math import comb, exp, log
import gmpy2
from common import *

random.seed(20261231)


def check_small(mods, fam):
    s = len(fam)
    n, _ = q_family(mods, fam)
    if n == 0:
        return None
    c = relation_counts(mods, fam)
    I = sum(Fraction(c[l], 2 ** l) for l in range(s + 1))
    assert I == integral(mods, fam)
    ok = True
    worst = None
    for k in range(n, s + 1):
        lhs = sum(Fraction(c[l] * comb(s - l, k - l), comb(s, k)) for l in range(k - n, k + 1))
        if lhs < 1:
            ok = False
            print("COUNT FAILS", mods, fam, n, k, float(lhs))
        if 2 * k <= s:
            b = Fraction(s, 2 * k) ** (k - n)
            if I < b:
                ok = False
                print("BOUND FAILS", mods, fam, n, k, float(I), float(b))
            r = float(I / b)
            worst = r if worst is None else min(worst, r)
    return ok, s, n, I, worst


def part_A():
    groups = {
        "Z": ((0,), lambda: (random.randint(-12, 12),)),
        "Z small": ((0,), lambda: (random.randint(1, 5),)),
        "Z^2": ((0, 0), lambda: (random.randint(-2, 2), random.randint(-2, 2))),
        "Z/12": ((12,), lambda: (random.randint(0, 11),)),
        "F_2^3": ((2, 2, 2), lambda: tuple(random.randint(0, 1) for _ in range(3))),
        "F_2^5": ((2,) * 5, lambda: tuple(random.randint(0, 1) for _ in range(5))),
        "F_3^2": ((3, 3), lambda: tuple(random.randint(0, 2) for _ in range(2))),
        "F_3^3": ((3,) * 3, lambda: tuple(random.randint(0, 2) for _ in range(3))),
        "Z/4 x Z/6 x Z": ((4, 6, 0), lambda: (random.randint(0, 3), random.randint(0, 5), random.randint(-1, 1))),
    }
    for name, (mods, gen) in groups.items():
        t0 = time.time(); tot = 0; good = 0; w = None; tight = None
        while tot < 250:
            s = random.randint(2, 14)
            fam = [gen() for _ in range(s)]
            r = check_small(mods, fam)
            if r is None:
                continue
            tot += 1; good += r[0]
            if r[4] is not None:
                w = r[4] if w is None else min(w, r[4])
        print(f"(A) {name:15s} families {tot}, all inequalities true in {good}; smallest ratio I/bound {w:.3f}; {time.time()-t0:.1f}s")


def const_term_Z(mults):
    """int prod (1+cos(a t))^{m_a} dt/2pi, exact, as (integer, power of two): numerator / 2^s."""
    s = sum(mults.values())
    deg = sum(2 * abs(a) * m for a, m in mults.items())
    width = 2 * s + 8
    P = gmpy2.mpz(1)
    # prod (1+z^a)^{2 m_a}; Kronecker substitution z = 2^width
    for a, m in sorted(mults.items()):
        a = abs(a)
        if a == 0:
            P = P << (2 * m)      # (1+1)^{2m} ; the monomial z^{sum a} is unchanged
            continue
        base = gmpy2.mpz(1) + (gmpy2.mpz(1) << (a * width))
        P *= base ** (2 * m)
    mid = sum(abs(a) * m for a, m in mults.items())
    coef = (P >> (mid * width)) & ((gmpy2.mpz(1) << width) - 1)
    return int(coef), s


def lg(n):
    b = n.bit_length(); sh = max(0, b - 900)
    return log(n >> sh) + sh * log(2)


def part_B_Z():
    for A, n in [([1], 1), ([1, 2], 2), ([1, 2, 3], 2), ([1, 2, 3, 4], 3), ([1, 2, 3, 4, 5, 6], 3), ([3, 5, 6, 7], 4), (list(range(1, 8)), 4)]:
        mods = (0,)
        q, w = q_family(mods, [(a,) for a in A])
        assert q == n, (A, q)
        s = 300 * n
        # uniform multiplicities, all on the largest elements, and random ones
        tests = []
        m = {a: s // len(A) for a in A}; m[A[-1]] += s - sum(m.values()); tests.append(("uniform", m))
        r = [random.random() ** 3 for _ in A]; m = {a: int(s * x / sum(r)) for a, x in zip(A, r)}; m[A[0]] += s - sum(m.values()); tests.append(("random", m))
        for nm, m in tests:
            c, ss = const_term_Z(m)
            L = lg(c) - ss * log(2)
            print(f"(B) Z, A={A}, q={n}, s={ss}, {nm:8s}: log I = {L:9.2f}   s/60 = {ss/60:7.2f}  s/6 = {ss/6:7.2f}  s*log2 = {ss*log(2):8.2f}  ok={L>=ss/6}")


def part_B_finite(name, mods, A, n=None):
    """log I by averaging over the dual group (floating point with log-sum-exp, s = 300 n)."""
    import numpy as np
    q = n if n is not None else q_family(mods, A)[0]
    s = 300 * q
    m = [s // len(A)] * len(A)
    for i in range(s - sum(m)):
        m[i] += 1
    pts = np.array(list(product(*[range(M) for M in mods])), dtype=float)
    ph = np.zeros(len(pts))
    logs = np.zeros(len(pts))
    with np.errstate(divide="ignore", invalid="ignore"):
        for a, k in zip(A, m):
            ph = sum(2 * np.pi * a[j] * pts[:, j] / mods[j] for j in range(len(mods)))
            v = 1 + np.cos(ph); v[v < 1e-14] = 0
            logs = logs + k * np.where(v > 0, np.log(np.where(v > 0, v, 1)), -np.inf)
    M = logs.max()
    L = M + np.log(np.exp(logs - M).mean())
    print(f"(B) {name}: |A|={len(A)}, q={q}, s={s}: log I = {L:9.2f}   s/60 = {s/60:7.2f}  s/6 = {s/6:7.2f}  s*log2 = {s*log(2):8.2f}  ok={L>=s/6}")


if __name__ == "__main__":
    part_A()
    part_B_Z()
    nz = lambda mods: [x for x in product(*[range(M) for M in mods]) if any(x)]
    part_B_finite("F_2^3 minus 0", (2,) * 3, nz((2,) * 3))
    part_B_finite("F_2^4 minus 0", (2,) * 4, nz((2,) * 4), 4)
    part_B_finite("F_2^6 minus 0", (2,) * 6, nz((2,) * 6), 6)
    part_B_finite("F_3^2 minus 0", (3,) * 2, nz((3,) * 2))
    part_B_finite("F_3^3 minus 0", (3,) * 3, nz((3,) * 3))
    part_B_finite("Z/12 minus 0", (12,), nz((12,)))
    part_B_finite("Z/4 x Z/6 minus 0", (4, 6), nz((4, 6)))
