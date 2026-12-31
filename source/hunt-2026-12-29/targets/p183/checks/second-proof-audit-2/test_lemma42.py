"""Lemma 4.2 (Solovay-Kitaev scheme), Steps A-D as written, with scaled constants kappa0 = 1/4, m0 = 16, Omega = 40 (the text: 1/100, 800, >= 800).
Checks: types and signs of the commutators, the ranges of p, tau in [e^-p, 2e^-p], the size of Z, and the halving in Step D."""
import random
from fractions import Fraction
from mpmath import mp, mpf, matrix, exp, log, sqrt, ceil, nint
mp.dps = 1200
random.seed(2)
Om = mpf(40)
t = exp(-Om)
k0 = mpf(1) / 4
m0 = 16
I2 = matrix([[1, 0], [0, 1]])
e_, f_, h_ = matrix([[0, 1], [0, 0]]), matrix([[0, 0], [1, 0]]), matrix([[1, 0], [0, -1]])
base = {'e': e_, 'f': f_, 'h': h_}


def inv(g):
    return matrix([[g[1, 1], -g[0, 1]], [-g[1, 0], g[0, 0]]])


def com(a, b):
    return a * b * inv(a) * inv(b)


def hs(w):
    return sqrt(sum(w[i, j] ** 2 for i in range(2) for j in range(2)))


def logm(g):
    """log of g close to 1 by the closed formula for SL2: g = exp(v), g - tr/2 = (sinh r / r) v"""
    tr = (g[0, 0] + g[1, 1]) / 2
    w = g - tr * I2
    d2 = w[0, 0] ** 2 + w[0, 1] * w[1, 0]  # sinh^2 r
    # asinh(s)/s as a series in d2 (|d2| tiny)
    c, term = mpf(1), mpf(1)
    for k in range(1, 60):
        term = term * (-d2) * mpf((2 * k - 1) ** 2) / ((2 * k) * (2 * k + 1))
        c += term
        if abs(term) < mpf(10) ** (-mp.dps):
            break
    return c * w


def tau_Z(g, b):
    """write log g = tau (b + Z); tau := coefficient of b (so Z has no b component); returns tau, |Z|"""
    v = logm(g)
    tau = {'e': v[0, 1], 'f': v[1, 0], 'h': v[0, 0]}[b]
    return tau, hs(v / tau - base[b])


def U(k, b):
    return matrix([[1, k * t], [0, 1]]) if b == 'e' else matrix([[1, 0], [k * t, 1]])


stats = {'A': mpf(0), 'C': mpf(0), 'tau': 0}
memo = {}


def checktau(tau, p):
    r = tau * exp(p)
    # tolerance: tau is only defined up to the error in Z
    assert mpf('0.999') <= r <= mpf('2.001'), (mp.nstr(r, 10), mp.nstr(p, 10))


def stepA(b, p, m):
    """element of type b for p, m((1-k0)Om+2) <= p <= m(Om-2) (m=1: [(1-k0)Om, Om])"""
    if m == 1:
        assert b in 'ef' and (1 - k0) * Om - mpf(10) ** -20 <= p <= Om + mpf(10) ** -20
        k = int(ceil(exp(-p) / t))
        assert k <= 2 * exp(k0 * Om)
        return U(k, b), k * t
    assert m * ((1 - k0) * Om + 2) - mpf(10) ** -20 <= p <= m * (Om - 2) + mpf(10) ** -20
    mm = m - 1
    pp = mpf(mm) / m * p
    if mm % 2 == 1:   # g1 of type e, g2 = L^k : [e,f] = h
        assert b == 'h'
        g1, tau1 = stepA('e', pp, mm)
        kap = 1
        p1 = p + log(kap * tau1)
        g2, tau2 = stepA('f', p1, 1)
        g = com(g1, g2)
    else:             # g1 of type h
        g1, tau1 = stepA('h', pp, mm)
        kap = 2
        p1 = p + log(kap * tau1)
        if b == 'e':
            g2, tau2 = stepA('e', p1, 1)
            g = com(g1, g2)      # [h,e] = 2e
        else:
            g2, tau2 = stepA('f', p1, 1)
            g = com(g2, g1)      # [f,h] = 2f
    tau, Z = tau_Z(g, b)
    checktau(tau, p)
    stats['A'] = max(stats['A'], Z)
    return g, tau


pstar = m0 * Om


def avail(b, p):
    key = (b, mp.nstr(p, 60))
    if key in memo:
        return memo[key]
    assert p >= pstar - mpf(10) ** -20
    if p <= 3 * pstar:
        lo, hi = p / (Om - 2), p / ((1 - k0) * Om + 2)
        ms = [m for m in range(int(ceil(lo)), int(hi) + 1) if (m % 2 == 1) == (b in 'ef')]
        assert ms, "no m of the right parity"
        r = stepA(b, p, ms[0])
    else:
        b1, b2, kap = {'h': ('e', 'f', 1), 'e': ('h', 'e', 2), 'f': ('f', 'h', 2)}[b]
        g1, tau1 = avail(b1, p / 2)
        p1 = p + log(kap * tau1)
        assert p / 2 - mpf('0.01') <= p1 <= p / 2 + 2 * log(2) + mpf('0.01')
        g2, tau2 = avail(b2, max(p1, p / 2))
        g = com(g1, g2)
        tau, Z = tau_Z(g, b)
        checktau(tau, p)
        stats['C'] = max(stats['C'], Z)
        r = (g, tau)
    memo[key] = r
    return r


for _ in range(5):
    p = pstar * mpf(random.uniform(1, 3))
    for b in 'efh':
        avail(b, p)
print("Step A/B: all three types available on [p*,3p*]; max |Z| = %s   (t^{1-k0} = %s)" % (mp.nstr(stats['A'], 4), mp.nstr(t ** (1 - k0), 4)), flush=True)
memo.clear()


def expm(v):
    d2 = v[0, 0] ** 2 + v[0, 1] * v[1, 0]
    c, s, tc, ts = mpf(1), mpf(1), mpf(1), mpf(1)
    for k in range(1, 60):
        tc = tc * d2 / ((2 * k - 1) * (2 * k)); ts = ts * d2 / ((2 * k) * (2 * k + 1))
        c += tc; s += ts
    return c * I2 + s * v


# Step D: approximate g with |log g| <= eta1, log(100/eta1) >= p*; two stretches: just above p*, and across 3p* (uses Step C)
for name, eta in (("from e^{-p*}", 100 * exp(-pstar)), ("across e^{-3p*}", 100 * exp(-(3 * pstar - 15)))):
    v = matrix([[mpf(random.uniform(-1, 1)), mpf(random.uniform(-1, 1))], [mpf(random.uniform(-1, 1)), 0]])
    v[1, 1] = -v[0, 0]
    v = v * (eta / hs(v))
    rest = expm(v)
    steps, kmax, worst = 0, 0, mpf(0)
    while steps < 60:
        p = log(100 / eta)
        w = I2
        vv = logm(rest)
        co = {'e': vv[0, 1], 'f': vv[1, 0], 'h': vv[0, 0]}
        for b in 'efh':
            gb, taub = avail(b, p)
            k = int(nint(co[b] / taub))
            kmax = max(kmax, abs(k))
            w = w * (gb ** k if k >= 0 else inv(gb) ** (-k))
        rest = inv(w) * rest
        new = hs(logm(rest))
        worst = max(worst, new / eta)
        assert new <= eta / 2, mp.nstr(new / eta, 8)
        eta = eta / 2
        steps += 1
        memo.clear()
    print("Step D %s: %d halvings; max |k_b| = %d (claim <= 101); max |log(w^-1 g)|/eta = %s (claim <= 1/2)" % (name, steps, kmax, mp.nstr(worst, 5)), flush=True)
print("Step C: max |Z| = %s" % mp.nstr(stats['C'], 4))
