#!/usr/bin/env python3
"""Tests (not a proof) for Appendix A.
(1) constant in Step 2 (ii): min over m, p in [1/4,3/4] of -log max_j P(Bin(m,p)=j) / (1+log m)
(2) (i), (ii) for random mu1, mu2, exact integers for the multinomial coefficients
(3) Step 3: potential argument for random laminar families of sizes 2^nu <= |alpha| < 2^(nu+1), nu even / odd
"""
import math, random
from collections import Counter
from math import lgamma, log, comb


def logbin(m, j, p):
    return lgamma(m + 1) - lgamma(j + 1) - lgamma(m - j + 1) + j * log(p) + (m - j) * log(1 - p)


best = (9, None)
for m in list(range(1, 400)) + [1000, 5000, 20000]:
    for a in range(0, 51):
        p = 0.25 + 0.5 * a / 50
        jm = int((m + 1) * p)
        mx = max(logbin(m, j, p) for j in (jm - 1, jm, jm + 1) if 0 <= j <= m)
        best = min(best, (-mx / (1 + log(m)), (m, p)))
print('(1) c =', best)
c = best[0] * 0.999999


def Psi(mu):
    n = sum(mu.values())
    return lgamma(n + 1) - sum(lgamma(v + 1) for v in mu.values())


def ent(mu):
    return sum(1 + log(v) for v in mu.values())


rng = random.Random(5)
worst = 9
for _ in range(20000):
    L = rng.choice([1, 2, 5, 30])
    n = rng.randint(2, 200)
    pts = [int(abs(rng.gauss(0, L))) for _ in range(n)]
    n1 = rng.randint(-(-n // 4), 3 * n // 4)
    if not (n / 4 <= n1 <= 3 * n / 4):
        continue
    if rng.random() < .5:
        pts.sort()
    a, b = Counter(pts[:n1]), Counter(pts[n1:])
    mu = a + b
    lhs = Psi(mu) - Psi(a) - Psi(b)
    assert lhs >= -1e-9
    slack = lhs - (c * ent(mu) - log(n + 1))
    worst = min(worst, slack)
    assert slack >= -1e-7, (n, n1, mu)
print('(2) min slack of (ii):', worst)

# exact check of (i): product of binomials <= binomial (Vandermonde)
for _ in range(3000):
    k = rng.randint(1, 6)
    m1 = [rng.randint(0, 9) for _ in range(k)]
    m2 = [rng.randint(0, 9) for _ in range(k)]
    pr = 1
    for u, v in zip(m1, m2):
        pr *= comb(u + v, u)
    assert pr <= comb(sum(m1) + sum(m2), sum(m1))


def laminar(rng, nodes, nu, out, par):
    """random laminar family on the list nodes, |nodes| in [2^nu,2^(nu+1)); scales with the parity of nu"""
    out.append((nu, nodes))
    if nu - 2 < 0:
        return
    i = 0
    n = len(nodes)
    while i < n:
        mu = rng.choice([q for q in range(nu - 2, -1, -2)])
        size = rng.randint(2 ** mu, 2 ** (mu + 1) - 1)
        if rng.random() < par:  # leave a single node
            i += 1
            continue
        if i + size <= n:
            laminar(rng, nodes[i:i + size], mu, out, par)
            i += size
        else:
            i += 1


mx = 0
for t in range(600):
    top = rng.choice([4, 5, 6, 7, 8, 9])
    n = rng.randint(2 ** top, 2 ** (top + 1) - 1)
    L = rng.choice([1, 3, 20, 300])
    pos = [0]
    for _ in range(n - 1):
        pos.append(pos[-1] + rng.choice([-2, -1, 0, 1, 2]) if rng.random() < .97 else int(rng.gauss(0, L)))
    if rng.random() < .3:
        rng.shuffle(pos)
    out = []
    laminar(rng, list(range(n)), top, out, rng.choice([0.0, 0.05, .3]))
    lam = 0
    logs = 0
    for nu, A in out:
        mu = Counter(pos[v] for v in A)
        lam += ent(mu)
        logs += log(len(A) + 1)
    # inequality obtained in step 3 with (A.2) replaced by lambda := sum_x (1+log mu(x)); constant 1/c
    V = Counter(pos)
    rhs = (Psi(V) + logs) / c + (sum(1 for nu, A in out if len(A) == 1)) * 1.0
    assert lam <= rhs + 1e-6
    mx = max(mx, lam / rhs)
    assert logs <= sum((nu + 1) * n / 2 ** nu for nu in range(0, 60))
print('(3) max of lhs/rhs in the telescoped inequality:', mx)
