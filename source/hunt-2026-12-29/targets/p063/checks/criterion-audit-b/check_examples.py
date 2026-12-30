"""Examples 2 and 3 of the object, and the decoupling at slope 1.  Exact rational arithmetic
for the measures of unions of intervals.  Illustration only, not a proof."""
import random
from fractions import Fraction as Fr
from math import floor


def frac(x):
    return x - floor(x)


def dT(x):
    f = frac(x)
    return min(f, 1 - f)


def measure(breaks, test):
    """Exact measure of {y : test(y)} if test is constant between consecutive breaks."""
    b = sorted(set(breaks))
    return sum((v - u for u, v in zip(b, b[1:]) if test((u + v) / 2)), Fr(0))


# ---------- Example 2: E=[0,1], alpha=ay+b, S_k={t in [-R,R]: {kt}<1/2}
def m_ex2(a, b, k, z, s):
    bet = lambda y: (a - 1) * y + b
    lo, hi = max(Fr(0), z - s), min(Fr(1), 1 + z - s)
    if hi <= lo:
        return Fr(0)
    br = [lo, hi]
    for shift in (z, None):
        # k*(bet(y)+z) in Z/2   and   k*bet(y-z+s) in Z/2
        c1 = k * (a - 1)
        c0 = k * (b + z) if shift is not None else k * ((a - 1) * (s - z) + b)
        u, v = sorted((c1 * lo + c0, c1 * hi + c0))
        for j in range(floor(2 * u), floor(2 * v) + 2):
            y = (Fr(j, 2) - c0) / c1
            if lo < y < hi:
                br.append(y)
    ok = lambda y: frac(k * (bet(y) + z)) < Fr(1, 2) and frac(k * bet(y - z + s)) < Fr(1, 2)
    return measure(br, ok)


def example2():
    rng = random.Random(3)
    for k in (20, 80, 320):
        worst = Fr(0)
        for _ in range(60):
            a = rng.choice([Fr(2), Fr(-1), Fr(1, 2), Fr(7, 3), Fr(-5, 4)])
            b = Fr(rng.randrange(-20, 20), 7)
            z, s = Fr(rng.randrange(-1000, 1000), 1013), Fr(rng.randrange(-1000, 1000), 1019)
            main = max(Fr(0), 1 - abs(z - s)) * (Fr(1, 2) - dT(k * a * z - k * (a - 1) * s))
            worst = max(worst, abs(m_ex2(a, b, k, z, s) - main))
        print(f'  k={k:4d}: max |m - main term| = {float(worst):.5f}  (k*max = {float(k * worst):.2f})')
    a, b, k = Fr(2), Fr(0), 400
    sk = 1 / (2 * k * (a - 1))
    good = [m_ex2(a, b, k, Fr(i, 3001), Fr(0)) - m_ex2(a, b, k, Fr(i, 3001), sk)
            for i in range(0, 1500, 7) if dT(k * a * Fr(i, 3001)) <= Fr(1, 8)]
    print('  z in [0,1/2], |kaz|_T<=1/8: min of m(z,0)-m(z,s_k) =', float(min(good)),
          '>= 1/10:', min(good) >= Fr(1, 10), f'({len(good)} points)')


# ---------- Example 3: sizes of S_k and Z_k
def size(qk, rk, K, L, qf, rf):
    """|{t in [0,L]: {q t}<qf, {r t}<rf}| exactly (scan over the q-windows)."""
    tot = Fr(0)
    for i in range(0, floor(L * qk) + 1):
        lo, hi = Fr(i, qk), min(Fr(i, qk) + qf / qk, L)
        if hi <= lo:
            continue
        j0 = floor(lo * rk)
        for j in range(j0, floor(hi * rk) + 1):
            u, v = max(lo, Fr(j, rk)), min(hi, Fr(j, rk) + rf / rk)
            if v > u:
                tot += v - u
    return tot


def example3():
    z0 = Fr(1, 3)
    for q, K, r in [(6, 10, 6 * 10 * 7 + 1), (6, 10, 6 * 10 * 60 + 7), (12, 25, 12 * 25 * 40 + 11)]:
        S = size(q, r, K, Fr(3), Fr(1, K), Fr(1, 2))
        Z = size(q, r, K, z0, Fr(1, 2 * K), Fr(1, 8))
        print(f'  q={q} K={K} r={r}: |S|/(3/2K)={float(S * 2 * K / 3):.4f}  |Z|/(z0/16K)={float(Z * 16 * K / z0):.4f}'
              f'  |Z|/|S|={float(Z / S):.5f}  z0/25={float(z0 / 25):.5f}  z0/24={float(z0 / 24):.5f}')


# ---------- slope 1: two independent sets coded in one set S
def decoupling():
    """beta = Cantor-type step function with N values (N cells); Z = its set of values.
    S = (S1 minus Z_eta) u (S2 n Z_eta), Z_eta = eta-neighbourhood of Z.  As eta -> 0:
    |S| -> |S1| and m_S(z,s) -> |{y: beta(y)+z in S1, y-z+s in E, beta(y-z+s) in S2}|."""
    rng = random.Random(5)
    N = 16
    vals = [sum(Fr((i >> j) & 1, 4 ** (4 - j)) for j in range(4)) + Fr(1, 3) for i in range(N)]
    S1 = [(Fr(rng.randrange(0, 60), 41), Fr(rng.randrange(1, 9), 41)) for _ in range(5)]   # (start, length)
    S2 = {v for v in vals if rng.random() < 0.5}
    inS1 = lambda t: any(a <= t < a + l for a, l in S1)
    meas1 = measure([p for a, l in S1 for p in (a, a + l)], inS1)
    zs = [Fr(rng.randrange(-900, 900), 1009) for _ in range(40)]
    ss = [Fr(rng.randrange(-90, 90), 1013) for _ in range(40)]
    cell = lambda y: vals[floor(y * N)]

    def m(memb1, memb2, z, s):
        lo, hi = max(Fr(0), z - s), min(Fr(1), 1 + z - s)
        if hi <= lo:
            return Fr(0)
        br = [lo, hi] + [Fr(i, N) for i in range(N + 1) if lo < Fr(i, N) < hi] + \
             [Fr(i, N) + z - s for i in range(N + 1) if lo < Fr(i, N) + z - s < hi]
        return measure(br, lambda y: memb1(cell(y) + z) and memb2(cell(y - z + s)))

    for e in (2, 4, 6, 8):
        eta = Fr(1, 10 ** e)
        near = lambda t: any(abs(t - v) <= eta for v in vals)
        inS = lambda t: (t in S2) if t in vals else (inS1(t) if not near(t) else any(abs(t - v) <= eta for v in S2))
        br = [p for a, l in S1 for p in (a, a + l)] + [v + sg * eta for v in vals for sg in (-1, 1)]
        mS = measure(br, inS)
        bad = sum(1 for z, s in zip(zs, ss) if m(inS, inS, z, s) != m(inS1, lambda t: t in S2, z, s))
        print(f'  eta=1e-{e}: | |S|-|S1| | = {float(abs(mS - meas1)):.2e},  m_S differs from the two-set value at {bad} of 40 (z,s)')


if __name__ == '__main__':
    print('Example 2:'); example2()
    print('Example 3 (sizes):'); example3()
    print('Slope 1, one set versus two sets:'); decoupling()
