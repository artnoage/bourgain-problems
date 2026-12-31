"""Direct randomized test of Lemma 8.1 on explicit monomials.

For a random monomial m (index k weak at n-1, |k|>=6, momentum constraint, extra action letters) in the system S_{n'}
with ||coefficient|| = weight * 2^{-2.385 x'} we compute the logarithm of the sum over all monomials which arise in S_n of
(|coefficient|/weight)^s e^{s sigma |.|}, using the exact expansions (4.8) of every mode, and compare its 1/s-th power with
C r^C 2^{-1.7538 x}.  Everything in log2.  Real parameters q, M, g, mu of the text; x = m_n = 1e7 (so that additive
constants are visible but small).
"""
import math, random, sys
q, M, g, mu = 10**8, 10**15, 1e-4, 1e-3
s = 0.1
LN2 = math.log(2)
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)


def lse(v):
    v = [t for t in v if t > -math.inf]
    if not v:
        return -math.inf
    m = max(v)
    return m + math.log2(sum(2.0 ** (t - m) for t in v))


def binom_log(a, i):
    c = 1.0
    for t in range(i):
        c *= (a - t) / (t + 1)
    return math.log2(abs(c)) if c != 0 else -math.inf


def trial(x):
    xm = math.floor((x - 1) / (1 + mu)) if rng.random() < .5 else x / (1 + mu)
    u = rng.random()
    xp = xm * (rng.uniform(0.7, 0.95) if u < .5 else rng.uniform(0.3, 1) if u < .9 else 1.0)
    la = -rng.uniform(0.0, 0.99) * xp - 3 if rng.random() < .7 else -rng.uniform(0, .2) * xp - 3
    if la < -0.99 * xp - 3:
        la = -0.99 * xp - 3

    def aj(l): return la - M * l                       # log2 a_j, l = log2 <j>
    def close(l, y): return aj(l) >= -(1.2 + g) * y - q * l
    def unit(l, y): return -(1.2 + 2 * g) * y - q * l if close(l, y) else max(-1.2 * y - q * l, -2.4 * y)

    lmin = max(0.0, (la + 0.99 * xm) / M)              # not active at n-1
    lmax = 3 * xp / q
    def rand_mode():
        v = rng.random()
        if v < .45:                                    # near the activity threshold
            return lmin + abs(rng.gauss(0, 1)) * 0.02 * x / M
        if v < .7:                                     # somewhere where the type changes
            return lmin + rng.uniform(0, 0.4) * x / M
        return rng.uniform(lmin, lmax)
    # k-letters
    nmodes = rng.randint(2, 6)
    modes = sorted(rand_mode() for _ in range(nmodes))
    modes = [min(max(m, lmin), lmax) for m in modes]
    k = [rng.choice([1, 1, 1, 2, 3]) for _ in modes]
    while sum(k) < 6:
        k[rng.randrange(nmodes)] += 1
    extra = [rng.choice([0, 0, 0, 1, 2]) for _ in modes]        # additional pairs / y-letters
    # purely diagonal modes
    ndiag = rng.choice([0, 0, 1, 2])
    diag = []
    for _ in range(ndiag):
        l = rng.uniform(0, lmax) if rng.random() < .5 else rand_mode()
        diag.append((l, rng.randint(1, 3)))
    r = sum(k) + 2 * sum(extra) + 2 * sum(d for _, d in diag)
    # momentum: the top k-mode with |k|=1 needs a partner >= w/r
    if k[-1] == 1:
        others = max(modes[:-1])
        if others < modes[-1] - math.log2(r):
            modes[-1] = others + math.log2(r)
            if modes[-1] > lmax:
                modes[-1] = lmax
    data = [(l, kk, e) for l, kk, e in zip(modes, k, extra)] + [(l, 0, d) for l, d in diag]
    wt_old = min(unit(l, xp) for l, _, _ in data)       # log2 of u_{n'}(A)
    coef = wt_old - 2.385 * xp
    sigma = 0.5
    esl = sigma / LN2                                    # log2 e^{sigma} per letter
    # possible outcomes for each mode: (log2 coefficient, number of letters, unit or None if not in support)
    outcomes = []
    for l, kk, e in data:
        cp, cn = close(l, xp), close(l, x)
        U, Un = unit(l, xp), unit(l, x)
        J = aj(l) - rng.uniform(0, 2)                   # log2 J in [a/4, a]
        if cp:                                          # e^{ik th} y^e , y = alpha + rho y~
            alpha = -0.7 * xp + 1
            rho = Un - U
            o = [(binom_log(e, i) + (e - i) * alpha + i * rho, kk + i, Un if (kk or i) else None) for i in range(e + 1)]
        elif not cn:                                    # far-far
            n_ = kk + 2 * e
            o = [(0.5 * n_ * (Un - U), n_, Un)]
        else:                                           # far-close : (J + Un y)^{n/2} e^{ik th} / U^{n/2}
            n_ = kk + 2 * e
            top = n_ // 2 if n_ % 2 == 0 else 40
            o = [(binom_log(n_ / 2, i) + (n_ / 2 - i) * J + i * Un - n_ / 2 * U, kk + i, Un if (kk or i) else None)
                 for i in range(top + 1)]
        outcomes.append([t for t in o if t[0] > -math.inf])
    # sum over all combinations, grouped by the minimal unit: S(u) = combos whose units are all >= u ; do it by brute force
    tot = [(coef, 0, math.inf)]
    for o in outcomes:
        new = {}
        for c, n_, u in tot:
            for c2, n2, u2 in o:
                key = (min(u, u2) if u2 is not None else u)
                new.setdefault(key, []).append(s * (c + c2) + s * esl * (n_ + n2))
        tot = [(lse(v) / s, 0, key) for key, v in new.items()]
    res = lse([s * (c - u) for c, _, u in tot if u < math.inf]) / s
    # compare: exponent per x after removing r^{q+..} and constants
    return res, r, x, xp / xm, data


x = 1e17
worst = (-1e9,)
bad = 0
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 200000):
    res, r, x_, t, data = trial(x)
    # allowed: C r^{q}?  r^q = 2^{q log2 r} is huge for x=1e7, so report separately the part without partner loss
    e = (res - 40 * r) / x
    lossr = q * math.log2(r) / x
    if e - lossr > worst[0]:
        worst = (e - lossr, res / x, r, t, data)
print('worst (res - C r - q log2 r)/x = %.6f ; res/x = %.6f, r=%d, x\'/x^-=%.4f' % worst[:4])
print(worst[4])
