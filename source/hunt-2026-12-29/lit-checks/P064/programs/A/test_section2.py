#!/usr/bin/env python3
"""Exact tests for Section 2 (Lemma 2.2) of hexagon:2612.12324v1.

A. lifting of cubes from a cyclic group to the integers, and the vanishing of the
   alternating sum of P on (d+1)-dimensional cubes;
B. the choice h_j = 2^(j-1) n + b_j;
C. the van der Corput / PET operation of KKL (arXiv 2407.08636v3), Section 4, run on the family Q_i:
   the directions c_j(h) must be homogeneous of degree d-1 with coefficients
   d! * (difference of LEADING coefficients) and must not contain any lower coefficient;
D. "Removing the progressions": nonnegative Fourier coefficients, their sum, no wrap-around,
   and the resulting inequality between box norm and U^t norm.
All arithmetic is exact (integers / fractions), except D3-D4, which are floating point checks.
"""
import itertools, math, random, sys
from collections import defaultdict
from fractions import Fraction

random.seed(20261231)


# ------------------------------------------------------------------ A
def test_A():
    print("A. cubes in a cyclic group of order Lam with all corners in [M0]")
    for (d, M0) in ((1, 9), (2, 5), (2, 6), (3, 3)):
        k = d + 1
        coeffs = [random.randint(-9, 9) for _ in range(d)] + [random.choice([1, 2, -3])]
        P = lambda n: sum(c * n**i for i, c in enumerate(coeffs))
        for Lam in (M0 * (k + 1), M0 * (k + 2), (k + 1) * (M0 - 1) + 1, (k + 1) * (M0 - 1)):
            corners = list(itertools.product((0, 1), repeat=k))
            cyc = 0
            bad_lift = 0
            bad_alt = 0
            # by definition n and n+h_j are corners, so it is enough to run over n, n+h_j in [M0]
            for n in range(1, M0 + 1):
                for ax in itertools.product(range(1, M0 + 1), repeat=k):
                    h = [a - n for a in ax]
                    ok = True
                    integer_ok = True
                    for w in corners:
                        v = n + sum(a * b for a, b in zip(w, h))
                        r = (v - 1) % Lam + 1
                        if r > M0:
                            ok = False
                            break
                        if not (1 <= v <= M0):
                            integer_ok = False
                    if ok:
                        cyc += 1
                        if not integer_ok:
                            bad_lift += 1
                        s = sum((-1) ** sum(w) * P(n + sum(a * b for a, b in zip(w, h))) for w in corners)
                        if s != 0:
                            bad_alt += 1
            print(f"   d={d} k={k} M0={M0} Lam={Lam:3d}  cubes={cyc:6d}  cubes that wrap={bad_lift}  "
                  f"nonzero alternating sums={bad_alt}")


# ------------------------------------------------------------------ B
def test_B():
    print("B. slopes m_omega for h_j = 2^(j-1) n + b_j")
    for k in range(1, 8):
        m = sorted(1 + sum(2**j * w[j] for j in range(k)) for w in itertools.product((0, 1), repeat=k))
        assert m == list(range(1, 2**k + 1))
    print("   for k=1..7 the slopes are exactly 1,...,2^k: OK")
    # the allowed n form an interval; the map (n,h)->(n,b) is a bijection
    k, M0 = 3, 7
    cnt = 0
    byb = defaultdict(list)
    for n in range(1, M0 + 1):
        for ax in itertools.product(range(1, M0 + 1), repeat=k):
            h = [a - n for a in ax]
            if all(1 <= n + sum(a * b for a, b in zip(w, h)) <= M0 for w in itertools.product((0, 1), repeat=k)):
                b = tuple(h[j] - 2**j * n for j in range(k))
                byb[b].append(n)
                cnt += 1
    assert all(v == list(range(v[0], v[-1] + 1)) for v in byb.values())
    print(f"   k=3, M0=7: {cnt} cubes, {len(byb)} vectors b, each fibre is an interval: OK")


# ------------------------------------------------------------------ C
# A polynomial in z and h_1..h_r with integer coefficients:  dict {(i, u)} -> coefficient, u = tuple of exponents.
def poly_add(p, q, s=1):
    r = dict(p)
    for key, c in q.items():
        v = r.get(key, 0) + s * c
        if v:
            r[key] = v
        else:
            r.pop(key, None)
    return r


def sigma(p, r):
    """p(z+h_{r+1}) - p(h_{r+1}); exponent tuples are extended by one entry."""
    out = defaultdict(int)
    for (i, u), c in p.items():
        for l in range(1, i + 1):
            out[(l, u + (i - l,))] += c * math.comb(i, l)
    return {k: v for k, v in out.items() if v}


def extend(p):
    return {(i, u + (0,)): c for (i, u), c in p.items()}


def degz(p):
    return max((i for (i, u) in p), default=0)


def lead(p):
    d = degz(p)
    return d, frozenset((u, c) for (i, u), c in p.items() if i == d)


def vdc(fam, m, r):
    qm = extend(fam[m])
    out, seen = [], set()
    for p in [sigma(q, r) for q in fam] + [extend(q) for q in fam]:
        s = poly_add(p, qm, -1)
        if not s:
            continue
        key = frozenset(s.items())
        if key in seen:
            continue
        seen.add(key)
        out.append(s)
    return out


def stage_ok(fam, d, a1, leads, coeff_scale=1):
    """Property (iv) after Def. 4.5 of KKL for every j (including j=0, the zero polynomial):
    the leading coefficient in z of q_1 - q_j is multilinear, homogeneous of degree d - d_{1j},
    with coefficients d!/d_{1j}! * (a_1 - a_w), a_w in the list of leading coefficients or 0."""
    n = 0
    for j in range(len(fam)):
        diff = fam[0] if j == 0 else poly_add(fam[0], fam[j], -1)
        assert diff
        dj = degz(diff)
        allowed = {math.factorial(d) // math.factorial(dj) * (a1 - x) for x in list(leads[1:]) + [0]}
        for (i, u), v in diff.items():
            if i == dj:
                n += 1
                if sum(u) != d - dj or (u and max(u) > 1) or v not in allowed:
                    return False, n
    return True, n


def run_pet(fam, d, leads, maxsize):
    """fam[0] is q_1.  Follows the choice of m in the proof of KKL Prop. 'vdC terminates'."""
    r = 0
    total = 0
    sizes = [len(fam)]
    while max(degz(q) for q in fam) > 1:
        degs = [degz(q) for q in fam]
        dmax, l = max(degs), min(degs)
        assert degs[0] == dmax, "q_1 lost the highest degree"
        if l < dmax:
            m = degs.index(l)
        else:
            L1 = lead(fam[0])
            others = [j for j in range(len(fam)) if lead(fam[j]) != L1]
            m = others[0] if others else 0
        if 2 * len(fam) > maxsize:
            return "stopped", r, sizes, total
        fam = vdc(fam, m, r)
        r += 1
        sizes.append(len(fam))
        ok, n = stage_ok(fam, d, leads[0], leads)
        total += n
        if not ok:
            return "VIOLATION", r, sizes, total
    return "finished", r, sizes, total


def test_C():
    print("C. the van der Corput operation on the family Q_i (KKL Section 4)")
    print("   random lower coefficients of size up to 10^12; property (iv) is tested at EVERY stage")

    def check(d, leads, label, size=10**12, maxsize=3000):
        fam = []
        for a in leads:
            p = {(d, ()): a}
            for i in range(1, d):
                p[(i, ())] = random.randint(1, size) * random.choice((-1, 1))
            fam.append(p)
        st, r, sizes, total = run_pet(fam, d, leads, maxsize)
        print(f"   {label}: {st} after {r} operations, family sizes {sizes}, leading coefficients tested: {total}")

    check(2, [1, 4], "d=2, leading coefficients 1,4")
    check(2, [4, 1], "d=2, leading coefficients 4,1")
    check(2, [4, 1, 9], "d=2, leading coefficients 4,1,9", maxsize=6000)
    for first in (1, 4, 8):
        ms = [first] + [m for m in range(1, 9) if m != first]
        check(2, [m * m for m in ms], f"d=2, all 8 polynomials (m n + c)^2, Q_1 <-> m={first}")
    check(3, [8, 1], "d=3, leading coefficients 8,1")
    check(3, [1, 8, 27], "d=3, leading coefficients 1,8,27")
    check(4, [16, 1], "d=4, leading coefficients 16,1")
    # control: equal leading coefficients -> lower coefficients do appear
    fam = [{(2, ()): 1, (1, ()): 7}, {(2, ()): 1, (1, ()): 5}]
    out = vdc(fam, 1, 0)
    print("   control d=2, z^2+7z and z^2+5z (equal leading coefficients), one operation:", out)


# ------------------------------------------------------------------ D
def test_D():
    import numpy as np

    print("D. removing the progressions")
    # D1/D2 exact: density at zero and Fourier coefficients via integer autocorrelation
    for (b, H, Q) in ((3, 4, 101), (5, 6, 211), (-2, 10, 97)):
        cnt = defaultdict(int)
        for r in range(-H, H + 1):
            for r2 in range(-H, H + 1):
                cnt[(b * (r - r2)) % Q] += 1
        dens0 = Fraction(Q * cnt[0], (2 * H + 1) ** 2)
        assert dens0 == Fraction(Q, 2 * H + 1)
        rr = np.arange(-H, H + 1)
        fc = np.array([abs(np.exp(2j * np.pi * b * rr * xi / Q).mean()) ** 2 for xi in range(Q)])
        assert fc.min() > -1e-12 and abs(fc.sum() - float(dens0)) < 1e-9
        print(f"   b={b} H={H} Q={Q}: density at 0 = {dens0} = Q/(2H+1), sum of Fourier coefficients {fc.sum():.6f}")
    # D3: no wrap-around when Q > 4 t V H + 2 L'
    for (t, V, H, Lp) in ((2, 3, 2, 20), (3, 2, 2, 15)):
        Q = 4 * t * V * H + 2 * Lp + 1
        reach = 2 * t * V * H
        bad = 0
        for x in range(1, Lp + 1):
            for s in range(-reach, reach + 1):
                inside_cyc = 1 <= ((x + s - 1) % Q) + 1 <= Lp
                inside_int = 1 <= x + s <= Lp
                bad += inside_cyc != inside_int
        print(f"   t={t} V={V} H={H} L'={Lp} Q={Q}: positions that wrap: {bad}")
    # D4: inequality  box/Q <= (Q/(2H+1))^t ||f||_{U^t}^{2^t}   for random f
    rng = np.random.default_rng(5)
    worst = 0
    for trial in range(40):
        t = 2
        b = [int(v) for v in rng.choice([-3, -2, -1, 1, 2, 3], size=t)]
        H, Lp = 2, 16
        V = 3
        Q = 4 * t * V * H + 2 * Lp + 1
        f = np.zeros(Q, complex)
        kind = trial % 4
        x = np.arange(1, Lp + 1)
        if kind == 0:
            f[1:Lp + 1] = rng.choice([-1, 1], Lp)
        elif kind == 1:
            f[1:Lp + 1] = np.exp(2j * np.pi * rng.random() * x**2)
        elif kind == 2:
            f[1:Lp + 1] = np.exp(2j * np.pi * rng.random(Lp))
        else:
            f[1:Lp + 1] = np.exp(2j * np.pi * rng.random() * x)
        rr = [(r - r2) for r in range(-H, H + 1) for r2 in range(-H, H + 1)]
        box = 0
        for s1 in rr:
            f1 = f * np.conj(np.roll(f, -b[0] * s1))
            for s2 in rr:
                box += (f1 * np.conj(np.roll(f1, -b[1] * s2))).sum()
        box = (box / len(rr) ** t).real
        # U^2 norm to the 4th power through Fourier
        F = np.fft.fft(f) / Q
        u = (np.abs(F) ** 4).sum()
        ratio = (box / Q) / ((Q / (2 * H + 1)) ** t * u)
        worst = max(worst, ratio)
    print(f"   box/Q divided by (Q/(2H+1))^t ||f||^(2^t), largest ratio in 40 trials: {worst:.4f}  (must be <= 1)")


if __name__ == "__main__":
    test_A()
    test_B()
    test_C()
    test_D()
