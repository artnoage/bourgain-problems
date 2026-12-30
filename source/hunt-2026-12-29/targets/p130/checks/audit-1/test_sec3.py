"""Checks of (3.1)-(3.6) and of all 'm_0 large' inequalities of Section 4 with explicit constants.
All sizes are handled through log2, with exact rational exponents, so that no underflow occurs."""
import math, random
from fractions import Fraction as Fr
from series import S, CS, BETA_STAR

rng = random.Random(1)
LB = math.log2(BETA_STAR)
s = Fr(1, 10)
print("log2 beta_*", LB)


def mseq(m0, n):
    m = [m0]
    for _ in range(n):
        m.append(-((-5 * m[-1]) // 4))
    return m


# ---- (3.1)
for m0 in list(range(1, 60)) + [200, 1234, 5001]:
    m = mseq(m0, 60)
    for n in range(60):
        assert Fr(5, 4) * m[n] <= m[n + 1] < Fr(5, 4) * m[n] + 1
        assert m[n] - m0 >= Fr(n * m0, 4)
        assert sum(m[:n]) >= 4 * (m[n] - m0) - 4 * n
print("(3.1) ok")

# ---- (3.3)-(3.6) with random tau (exponents t_j: tau_j = 2^{-t_j}, t_j >= m0)
bad = {"3.3a": 0, "3.3b": 0, "3.3c": 0, "3.4": 0, "3.5": 0, "3.6": 0, "b0": 0}
EPS = 1e-9
for trial in range(20000):
    m0 = rng.choice([180, 200, 333, 1000, 5000])
    m = mseq(m0, 14)
    N = 4
    top = m[rng.randrange(2, 13)]
    t = [rng.randint(m0, top + 60) for _ in range(N)]
    lI = [-rng.uniform(0, 3 * m0) for _ in range(N)]     # log2 I_j <= 0

    def lb(n, j):  # log2 b_{n,j}
        return -m[n] if -m[n] <= LB - t[j] else -t[j]

    def lg(n, j):
        return max(0, t[j] - m[n])

    def lgA(n, A):
        return max(lg(n, j) for j in A)

    def lW(n, A):
        return max(-S * lI[j] for j in A) + lgA(n, A)

    def lWk(n, k, A):
        return lW(n, set(A) | {k}) - lW(n, {k})

    def lWI(k, A):
        return max(S * (lI[k] - lI[j]) for j in set(A) | {k})
    A = set(j for j in range(N) if rng.random() < .6) or {0}
    n = rng.randrange(0, 13)
    k0 = rng.randrange(N)
    for j in range(N):
        if lb(0, j) != -t[j]:
            bad["b0"] += 1
        if lb(n, j) > -LB - m[n] + EPS:
            bad["3.3a"] += 1
        if -lb(n, j) > m[n] + lg(n, j) + EPS:
            bad["3.3b"] += 1
        for k in range(n + 1):
            q = lb(n, j) - lb(k, j)
            if not (q == 0 or q <= LB) or q != int(q):
                bad["3.3c"] += 1
    if lW(n, {k0}) < -S * lI[k0] - EPS or lW(n + 1, A) > lW(n, A) + EPS or \
       not (lWI(k0, A) <= lWk(n + 1, k0, A) + EPS and lWk(n + 1, k0, A) <= lWk(n, k0, A) + EPS):
        bad["3.4"] += 1
    x = 2 + m[n] - 0.99 * m[n + 1] + lgA(n, A)
    if lgA(n + 1, A) + min(0, x) > x + EPS:
        bad["3.5"] += 1
    k = rng.randrange(0, n + 1)
    i = rng.choice(sorted(A))
    if lgA(n + 1, A) + S * (lb(n + 1, i) - lb(k, i)) > -S * LB + S * (m[k] - m[n + 1]) + lgA(k, A) + EPS:
        bad["3.6"] += 1
print("violations:", bad)


# ---- the 'm_0 large' list
def log2sum(xs):
    M = max(xs)
    return M + math.log2(sum(2 ** (x - M) for x in xs if x - M > -1000))


c1 = S / (128 * CS)
C211 = 1024 * CS / S


def checks(m0, nmax=80):
    m = mseq(m0, nmax + 2)
    fails = []
    for n in range(nmax):
        d = -(n + 5)                       # log2 delta_n
        De = m[n + 1] - m[n]
        lchi = -0.99 * m[n + 1]
        lK = m[n + 1] / 2000
        tail = 0.0 if n == 0 else 2 ** log2sum([-0.3 * m[k] for k in range(n)])
        lnu = -S * LB - S * m[n + 1] + math.log2(math.exp(S) + 4 * 2.0 ** (-d) * (1 + tail))
        L = {
            "beta (3.3)": -De <= LB,
            "L6b": n == 0 or log2sum([-3 * m[i] for i in range(n)]) <= -2,
            "(4.3)": 1 + lK + lnu <= S * lchi,
            "(4.4)": 1 - S * lchi - 0.4 * m[n] <= -0.27 * m[n],
            "L2 applies": -0.27 * m[n] <= math.log2(c1) + 2 * d,
            "(4.5)": math.log2(C211) - 3 * d + 1 - S * lchi + math.log2(3) - 0.4 * m[n] <= -0.27 * m[n],
            "(4.7)": 1 - 0.1 * De <= 0,
            "X2": (S * 2.0 ** d * 2.0 ** min(lK, 900)) >= 0.27 * m[n] * math.log(2),
            "(4.8)->2chi": 1 / S * (lK + lnu) <= lchi,
            "avg 0.11": 0.5 * De + log2sum([2 + m[n] + lchi, 1 - 0.27 * m[n]]) <= -0.11 * m[n],
            "0.44n": n == 0 or 0.44 * n <= 0.01 * (m[n] - m[0]),
            "f_n": 4 - d - 0.27 * m[n] <= -0.25 * m[n],
            "c_s f_n": math.log2(CS) - 0.25 * m[n] <= math.log2(S) + d - 2,
        }
        for k, v in L.items():
            if not v:
                fails.append((n, k))
    if log2sum([-0.03 * m[n] for n in range(1, nmax)]) > 0:
        fails.append(("sum", "measure"))
    if log2sum([-0.25 * m[n] for n in range(nmax)]) > -0.2 * m0:
        fails.append(("sum", "(4.10)"))
    return fails


# smallest m0 (on a grid) after which everything holds, and per-inequality thresholds
names = {}
for m0 in range(200, 60001, 200):
    for (n, k) in checks(m0, 60):
        names[k] = max(names.get(k, 0), m0)
print("largest failing m0 (grid 200) per inequality:", names)
for m0 in (40000, 45000, 50000, 100000, 1000000):
    print(m0, "fails:", checks(m0, 40)[:5])
