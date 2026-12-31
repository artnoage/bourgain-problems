"""Randomized test of Lemma 8.1 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md on explicit monomials.

A random monomial m of S_{n'} (folded index kappa weak at n-1, |kappa| = 4 (only x^- < 2.1 m0) or >= 6, additional
mirrored pairs (j,-j) with k_j = -k_{-j} != 0, additional pairs / y-letters, diagonal modes, spectators which become
dynamic) with ||coefficient|| = weight * 2^{-S'(x')} is written in the letters of S_n with the exact expansions (4.9).
We compute  res = (1/s) log2 sum over all new monomials (|coeff|/weight)^s e^{s sigma |.|}   and compare with
-(S_*(x)+0.05x) (after removing C r + q log2 r, the factors which the text absorbs in (5.2)).
Everything in log2.  Parameters q, M, g, mu, s of the text; x = m_n is about 1e17 (so M^2-type constants are irrelevant).
"""
import math, random, sys

q, M, g, mu, s = 10 ** 8, 10 ** 15, 1e-4, 1e-3, 0.1
LN2 = math.log(2)


def lse(v):
    v = [t for t in v if t > -math.inf]
    if not v:
        return -math.inf
    m = max(v)
    return m + math.log2(sum(2.0 ** (t - m) for t in v))


def blog(a, i):
    c = 1.0
    for t in range(i):
        c *= (a - t) / (t + 1)
    return math.log2(abs(c)) if c != 0 else -math.inf


def Sstar(x, m0): return max(0.6 * m0 + 1.1 * x, 1.4 * x)
def SV(x, m0): return 1.59998 * x + 0.98 * m0
def SE(x, m0): return 2 * Sstar(x, m0) - 1.08 * x


def trial(rng, nu):
    m0 = 1e17
    if nu == 4:
        x = m0 * (rng.uniform(1.001, 2.103) if rng.random() < .6 else rng.uniform(2.05, 2.1021))
    else:
        x = m0 * (rng.uniform(1.001, 4) if rng.random() < .7 else 10 ** rng.uniform(0.3, 3))
    xm = x / (1 + mu)
    v = rng.random()
    if v < .3:
        xp = xm
    elif v < .5:
        xp = m0
    elif v < .8:
        xp = rng.uniform(0.95, 1.0) * xm
    else:
        xp = rng.uniform(m0, xm)
    xp = min(max(xp, m0), xm)
    Sname = rng.choice('EV')
    S = (SE if Sname == 'E' else SV)(xp, m0)
    la = -0.99 * m0 - 2.5

    def aj(l): return la - M * l
    def close(l, y): return aj(l) >= -(1.01 + g) * y - q * l
    def unit(l, y): return -(1.01 + 2 * g) * y - q * l if close(l, y) else max(-1.01 * y - q * l, -1.6 * y)

    lmax = 3 * xp / q
    lweak = max(0.0, (la + 0.99 * xm) / M)
    if lweak > lmax:
        return None

    def rand_weak():
        u = rng.random()
        if u < .5:
            return min(lweak + abs(rng.gauss(0, 1)) * 0.02 * x / M, lmax)
        if u < .75:
            return min(lweak + rng.uniform(0, 0.5) * x / M, lmax)
        return rng.uniform(lweak, lmax)

    # signed letters: list of [log2|j|, k_j (one sign), k_{-j} contribution]  -> we follow the pair (j,-j) as two modes
    modes = []          # (l, |k|, extra)   one entry per mode j in supp k (or diagonal)
    tot = 0
    kap = []
    while tot < nu:
        c = rng.choice([1, 1, 1, 2, 3])
        if nu == 4:
            c = min(c, 4 - tot)
        kap.append(c)
        tot += c
    for c in kap:
        l = rand_weak()
        # kappa_l = c may be split between j and -j, and there may be additional cancelling letters
        k1 = rng.randint(0, c)
        k2 = c - k1
        canc = rng.choice([0, 0, 0, 1])
        for kk in (k1 + canc, -(canc) + k2):
            if kk != 0:
                modes.append([l, abs(kk), rng.choice([0, 0, 0, 1])])
    nm = rng.choice([0, 1, 1, 2])
    for _ in range(nm):       # mirrored pairs, not weak: anywhere, also active
        l = rng.uniform(0, lmax) if rng.random() < .5 else rng.uniform(0, min(lmax, 1.2 * lweak + 1e-3 * x / M))
        c = rng.choice([1, 1, 2])
        modes.append([l, c, rng.choice([0, 0, 1])])
        modes.append([l, c, rng.choice([0, 0, 1])])
    r = sum(k + 2 * e for _, k, e in modes)
    # momentum: the largest k-mode must have a partner >= w/r (or |k|>=2, or its mirror image)
    modes.sort(key=lambda t: t[0])
    if modes[-1][1] == 1 and modes[-2][0] < modes[-1][0] - math.log2(max(r, 2)):
        modes[-1][0] = min(modes[-2][0] + math.log2(r), lmax)
    data = [(l, k, e) for l, k, e in modes]
    for _ in range(rng.choice([0, 0, 1, 2])):
        d = rng.randint(1, 2)
        data.append((rng.uniform(0, lmax), 0, d))
        r += 2 * d
    A_units = [unit(l, xp) for l, _, _ in data]
    coef = min(A_units) - S
    sigma = 0.5
    esl = sigma / LN2
    outs = []
    for l, kk, e in data:
        cp, cn = close(l, xp), close(l, x)
        U, Un = unit(l, xp), unit(l, x)
        J = aj(l) - 1 + rng.uniform(-0.9, 0.1)          # J is about a_j/2 .. a_j/4
        if cp:
            alpha = -0.3 * xp + 1
            rho = Un - U
            o = [(blog(e, i) + (e - i) * alpha + i * rho, kk + i, Un if (kk or i) else None) for i in range(e + 1)]
        elif not cn:
            n_ = kk + 2 * e
            o = [(0.5 * n_ * (Un - U), n_, Un)]
        else:
            n_ = kk + 2 * e
            top = n_ // 2 if n_ % 2 == 0 else 30
            o = [(blog(n_ / 2, i) + (n_ / 2 - i) * J + i * Un - n_ / 2 * U, kk + i, Un if (kk or i) else None)
                 for i in range(top + 1)]
        outs.append([t for t in o if t[0] > -math.inf])
    tab = {math.inf: 0.0 + s * coef}
    for o in outs:
        new = {}
        for u, c in tab.items():
            for c2, n2, u2 in o:
                key = min(u, u2) if u2 is not None else u
                new.setdefault(key, []).append(c + s * c2 + s * esl * n2)
        tab = {k: lse(v) for k, v in new.items()}
    res = lse([c - s * u for u, c in tab.items() if u < math.inf]) / s
    return res, r, x, xm, xp, m0, Sname, data


def main(seed, count, nu):
    rng = random.Random(seed)
    worst = (-1e9,)
    done = 0
    for _ in range(count):
        t = trial(rng, nu)
        if t is None:
            continue
        done += 1
        res, r, x, xm, xp, m0, Sname, data = t
        e = (res + Sstar(x, m0) - 60 * r - q * math.log2(max(r, 2))) / x
        if e > worst[0]:
            worst = (e, x / m0, xp / xm, Sname, r, data)
    return worst, done


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    cnt = int(sys.argv[1]) if len(sys.argv) > 1 else 60000
    with ProcessPoolExecutor(8) as ex:
        for nu in (4, 6):
            rs = list(ex.map(main, range(8), [cnt] * 8, [nu] * 8))
            w = max((r[0] for r in rs), key=lambda t: t[0])
            print("nu %s: %d monomials; worst (res + S_*(x) - corrections)/x = %.5f  (Lemma 8.1 needs <= -0.03; text -0.0494)"
                  % ('4' if nu == 4 else '>=6', sum(r[1] for r in rs), w[0]))
            print("     at x/m0=%.4f, x'/x^-=%.4f, S_%s, degree %d, modes (log2|j|, |k|, extra):" % w[1:5],
                  [(round(a * M / 1e17, 4), b, c) for a, b, c in w[5]])
