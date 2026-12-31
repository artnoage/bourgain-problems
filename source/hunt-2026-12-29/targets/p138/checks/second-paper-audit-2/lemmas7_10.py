"""Random tests of Lemma 7.1, Hardy's inequality (9.2), and of (10.3), (10.4)."""
import random, numpy as np
from fractions import Fraction as Fr
from mpmath import mp, mpf, log, exp, sqrt
random.seed(11); np.random.seed(11)
# ---------------- Lemma 7.1 ------------------------------------------------------------------------------------
modes = list(range(-3, 4)); nm = len(modes); jap = [1 + abs(n) for n in modes]
def supZ(mon, nu, tries=400):
    """lower bound for the sup of Zhat^nu over sum (X/Xhat)^{1/2} <= 3/4 (in units Xhat=1): the test is then harder"""
    best = 0.0
    cands = []
    for m, c in mon:
        s = sum(m); cands.append([0.75 * x / s for x in m])
    for _ in range(tries):
        w = np.random.dirichlet(np.ones(len(cands))); q = sum(wi * np.array(ci) for wi, ci in zip(w, cands)); cands.append(list(q)) if len(cands) < 60 else None
        q = np.array(q) * np.exp(0.3 * np.random.randn(nm)); q = 0.75 * q / q.sum()
        val = sum(abs(c) * (jap[nu] if m[nu] == 1 else 1) * np.prod(q ** (2 * np.array(m))) for m, c in mon)
        best = max(best, val)
    for q in cands:
        q = np.array(q); val = sum(abs(c) * (jap[nu] if m[nu] == 1 else 1) * np.prod(q ** (2 * np.array(m))) for m, c in mon); best = max(best, val)
    return best
worst = {'grad': 0, 'hess': 0, 'diag': 0}
for t in range(1500):
    mon = []
    for _ in range(random.randint(1, 4)):
        m = [0] * nm
        for _ in range(random.randint(1, 5)): m[random.randrange(nm)] += 1
        mon.append((m, random.choice([-1, 1]) * 10 ** random.uniform(-2, 2)))
    eps = max(supZ(mon, nu, 60) for nu in range(nm))
    w = np.random.dirichlet(np.ones(nm)) * random.choice([1.0, 0.3]) / 8; w = np.minimum(w ** 2, 1 / 64)
    X = np.array([random.choice([-1, 1]) * wi / j for wi, j in zip(w, jap)])
    for l in range(nm):
        gr = 0.0
        for m, c in mon:
            if m[l]:
                e = np.array(m); e[l] -= 1; gr += c * m[l] * np.prod(X ** e)
        worst['grad'] = max(worst['grad'], abs(gr) * jap[l] / (8 * eps))
        for n in range(nm):
            h = 0.0
            for m, c in mon:
                e = np.array(m); f = 1
                for q in (l, n): f *= max(e[q], 0); e[q] -= 1
                if f: h += c * f * np.prod(X ** e)
            if l != n: worst['hess'] = max(worst['hess'], abs(h) * max(jap[l], jap[n]) / (2 ** 9 * eps))
            else: worst['diag'] = max(worst['diag'], abs(h) / (2 ** 9 * eps))
print('Lemma 7.1: worst quotients left/right (must be <= 1):', worst)
# ---------------- (9.2) ------------------------------------------------------------------------------------------
for K in (100, 1000, 4000):
    n = np.arange(-K, K + 1); j = 1.0 + np.abs(n); A = 1 / np.maximum(j[:, None], j[None, :]); x = j ** -0.5
    for _ in range(200): x = A @ x; x /= np.linalg.norm(x)
    print('Hardy constant for |n| <=', K, ':', x @ A @ x, '(8 in the paper)')
# ---------------- (10.3), (10.4) ---------------------------------------------------------------------------------
mp.dps = 60; th = mpf(1) / 100
def test(i_, lam0, C1, trials):
    ell = lam0 if i_ < 0 else lam0 * mpf('1.01') ** i_
    S_ = mpf(10) ** -5; sg = S_ * (2 - mpf(1) / (max(i_, 0) + 1))
    phi = lambda x: min(mpf(2) / 5 * x, mpf(11) / 30 + x / 30, mpf(11) / 20)
    lam = lambda n: lam0 + (mpf(abs(n)) ** th if n else 0)
    eta = lambda l: mpf('0.4') * lam0 if i_ < 0 else ell * phi(l / ell) + sg * min(l, mpf('5.5') * ell)
    def lvp(n):
        l = lam(n); inner = i_ >= 0 and l <= mpf('4.6') * ell
        base = (log(40 * (1 + abs(n)) * l) if inner else log(11 * l)) / 2 - l + 2 * eta(l)
        return base - (log(mpf(2)) if i_ < 0 else 0)
    p = ell ** C1; worst = mpf('-inf'); worst4 = mpf('-inf')
    for _ in range(trials):
        q = random.choice([4, 6, 8, 12]); mx = random.choice([3, 30, 300, 1200, 3000])
        legs = [random.choice([-1, 1]) * random.randrange(1, 10 ** random.randint(1, mx)) for _ in range(q - 1)]
        if random.random() < 0.4: x = legs[0]; legs[1:] = [x + random.randrange(-5, 6) for _ in legs[1:]]     # n = sum of q-1 equal modes: the extremal case
        s = random.choice([[1] * (q - 1), [random.choice([-1, 1]) for _ in range(q - 1)]])
        n = sum(a * b for a, b in zip(s, legs))       # momentum: the last leg is determined
        if n == 0: continue
        rest = sorted(legs, key=abs); np_ = rest.pop()
        lhs = lvp(np_); rhs = log(2 * p) + lvp(n) + mpf('0.01') * sum(lam(x) for x in rest)
        worst = max(worst, lhs - rhs); worst4 = max(worst4, lam(n) - lam(np_) - mpf('0.007') * sum(lam(x) for x in rest))
    return worst, worst4
for i_, lam0 in ((-1, 2000), (0, 2000), (50, 2000), (300, 2000), (0, 20000)):
    a, b = test(i_, mpf(lam0), 120, 3000)
    print(f'step {i_}, lambda_0={lam0}: max log(left/right) in (10.3) = {mp.nstr(a, 6)};  max(left-right) in (10.4) = {mp.nstr(b, 6)}   (must be <= 0)')
