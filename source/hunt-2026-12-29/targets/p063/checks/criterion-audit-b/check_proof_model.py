"""Model of Section 2 on the group Z/n (Haar measure: w = 1/M per point).

The proof of Proposition 3 uses only: a measurable beta on a set E with the density
bound of Lemma 1, a kernel K >= 0 which is even, has integral 1 and a multiplier in [0,1],
and Q = 1 - K*.  All of this makes sense on Z/n.  Part A checks the identity behind
(2.9) in exact rational arithmetic.  Part B runs Steps 1-4 with the constants of the text.
Illustration only, not a proof.
"""
import itertools
import math
import random
from fractions import Fraction as Fr

import numpy as np


def part_A(seed, n=23):
    rng = random.Random(seed)
    E = [y for y in range(n) if rng.random() < 0.55]
    beta = {y: rng.randrange(n) for y in E}
    S = {t for t in range(n) if rng.random() < 0.4}
    g = [Fr(rng.randrange(-5, 6), rng.randrange(1, 5)) for _ in range(n)]
    half = [Fr(rng.randrange(0, 6)) for _ in range(n // 2 + 1)]
    K = [half[min(s, n - s)] for s in range(n)]
    tot = sum(K)
    K = [k / tot for k in K]

    def Q(u):
        return [u[x] - sum(K[s] * u[(x - s) % n] for s in range(n)) for x in range(n)]

    def T(A, g):
        return [sum(g[(x + y) % n] for y in E if (x + y + beta[y]) % n in A) for x in range(n)]

    def m(A, z, s):
        return sum(1 for y in E
                   if (y - z + s) % n in beta and (beta[y] + z) % n in A
                   and beta[(y - z + s) % n] in A)

    def D(A, z):
        return sum(K[s] * (m(A, z, 0) - m(A, z, s)) for s in range(n))

    t = T(S, g)
    lhs = sum(a * b for a, b in zip(Q(t), t))
    rhs = Fr(0)
    for zp in range(n):
        A = {(t0 - zp) % n for t0 in S}
        rhs += g[zp] * sum(g[(zp + z) % n] * D(A, z) for z in range(n))
    return lhs == rhs, lhs


class Model:
    def __init__(self, n, M, E, beta, J):
        self.n, self.M, self.w = n, M, 1.0 / M
        self.E = np.array(E)
        self.beta = np.array(beta)
        self.absE = len(E) * self.w
        cnt = np.bincount((self.E + self.beta) % n, minlength=n)
        self.CE = float(cnt.max())
        k = np.minimum(np.arange(n), n - np.arange(n))
        self.mult = np.minimum(k / J, 1.0)
        self.high = k >= J
        x = np.arange(n)[:, None]
        self.ia = (x + self.E[None, :] + self.beta[None, :]) % n
        self.ib = (x + self.E[None, :]) % n

    def norm(self, u):
        return math.sqrt(self.w * float(np.sum(np.abs(u) ** 2)))

    def ip(self, u, v):
        return self.w * complex(np.sum(u * np.conj(v)))

    def Q(self, u):
        return np.fft.ifft(np.fft.fft(u) * self.mult)

    def P_high(self, u):
        return np.fft.ifft(np.fft.fft(u) * self.high)

    def T(self, f, g):
        return self.w * np.sum(f[self.ia] * g[self.ib], axis=1)

    def dual_f(self, g, H):
        """F with <T(f,g),H> = <f,F>."""
        out = np.zeros(self.n, complex)
        np.add.at(out, self.ia, self.w * np.conj(g[self.ib]) * H[:, None])
        return out

    def dual_g(self, f, H):
        out = np.zeros(self.n, complex)
        np.add.at(out, self.ib, self.w * np.conj(f[self.ia]) * H[:, None])
        return out

    def maximise(self, rng, it=300):
        f = rng.normal(size=self.n) + 1j * rng.normal(size=self.n)
        g = rng.normal(size=self.n) + 1j * rng.normal(size=self.n)
        f, g = f / self.norm(f), g / self.norm(g)
        for _ in range(it):
            H = self.P_high(self.T(f, g))
            H = H / max(self.norm(H), 1e-300)
            f = self.dual_f(g, H)
            f = f / self.norm(f)
            H = self.P_high(self.T(f, g))
            H = H / max(self.norm(H), 1e-300)
            g = self.dual_g(f, H)
            g = g / self.norm(g)
        return f, g, self.norm(self.P_high(self.T(f, g)))

    def D(self, S):
        """D(z;S) for all z, formula on the right of (2.4)."""
        n = self.n
        ES = np.zeros(n)
        ES[self.E[S[self.beta % n]]] = 1.0
        QES = np.real(self.Q(ES))
        out = np.zeros(n)
        for z in range(n):
            sel = S[(self.beta + z) % n]
            out[z] = self.w * np.sum(QES[(self.E[sel] - z) % n])
        return out


def run_steps(mod, f, g, lam):
    """Steps 1-4; returns a dictionary with slack factors (all have to be >= 1)."""
    n, w, E, C = mod.n, mod.w, mod.absE, mod.CE
    T = mod.T(f, g)
    H = mod.Q(T)
    out = {}
    eps = 1e-9
    assert mod.ip(T, H).real >= lam ** 2 / 4 - eps
    assert mod.norm(H) <= math.sqrt(E) + eps
    assert np.abs(H).max() <= 2 * math.sqrt(C) + eps
    m = 0
    while 4 * math.sqrt(C) * E * 2.0 ** (-m) > lam ** 2 / 16:
        m += 1
    Mc = 16 * (2 * m + 1) * E / lam ** 2
    c0 = lam ** 2 / (8 * (2 * m + 1))
    c1 = c0 ** 2 / (4 * math.pi ** 2 * E)
    c2 = c1 / (2.0 ** m * Mc)

    def levels(u):
        lev = np.full(n, -10 ** 6)
        nz = np.abs(u) > 1e-100  # avoid underflow of squares
        lev[nz] = np.floor(np.log2(np.abs(u[nz]))).astype(int)
        return lev

    lf, lg = levels(f), levels(g)
    Jf = [j for j in sorted(set(lf)) if j > -10 ** 6]
    Jg = [i for i in sorted(set(lg)) if i > -10 ** 6]
    far = near_bad = near_good = 0.0
    pairs = []
    for j, i in itertools.product(Jf, Jg):
        fj, gi = np.where(lf == j, f, 0), np.where(lg == i, g, 0)
        L = abs(mod.ip(mod.T(fj, gi), H))
        a, b = mod.norm(fj), mod.norm(gi)
        if abs(i - j) > m:
            far += L
        elif b > Mc * a:
            near_bad += L
        else:
            near_good += L
            pairs.append((L / (a * b), j, i))
    assert far <= 4 * math.sqrt(C) * E * 2.0 ** (-m) + eps
    assert near_bad <= (2 * m + 1) * E / Mc + eps
    assert near_good >= lam ** 2 / 8 - eps
    q, j, i = max(pairs)
    out['(2.6)'] = q / c0
    fj, gi = np.where(lf == j, f, 0), np.where(lg == i, g, 0)
    a, bn = mod.norm(fj), mod.norm(gi)
    gs = gi / bn
    b = 2.0 ** (-j) * a
    psi = np.angle(fj) / (2 * math.pi)
    best = (-1.0, None)
    for th in np.arange(0, 1, 1 / 64):
        half = np.mod(psi - th, 1.0) <= 0.5
        for rho in np.arange(1 / 64, 1, 1 / 32):
            Ss = (np.abs(fj) > 2.0 ** (j + 1) * rho) & half
            v = abs(mod.ip(mod.T(Ss.astype(float), gs), H))
            if v > best[0]:
                best = (v, Ss)
    v, Ss = best
    meas = w * Ss.sum()
    assert meas <= b ** 2 + eps
    l1 = w * np.sum(np.abs(gs))
    assert l1 <= 2.0 ** m * Mc * b + eps
    out['(2.7)'] = v / (c0 * b / (2 * math.pi))
    Ts = mod.T(Ss.astype(float), gs)
    e = mod.ip(mod.Q(Ts), Ts).real
    out['(2.8)'] = e / (c1 * b ** 2)
    QTs = mod.Q(Ts)
    Jz = np.zeros(n, complex)
    for zp in range(n):
        sel = Ss[(zp + mod.beta) % n]
        Jz[zp] = w * np.sum(QTs[(zp - mod.E[sel]) % n])
    assert abs(mod.ip(Jz, gs) - e) < 1e-8
    zp = int(np.argmax(np.abs(Jz)))
    assert abs(Jz[zp]) >= c1 * b ** 2 / l1 - eps
    S = np.zeros(n, bool)
    S[(np.nonzero(Ss)[0] - zp) % n] = True
    D = mod.D(S)
    rhs = w * np.sum(gs[(zp + np.arange(n)) % n] * D)
    out['identity (2.9) error'] = abs(rhs - Jz[zp])
    nd = mod.norm(D)
    out['Prop 3'] = nd / (c2 * math.sqrt(meas))
    out['||D||/|S|^(1/2)'] = nd / math.sqrt(meas)
    out['lambda'] = lam
    out['|S|'] = meas
    return out


def examples():
    rng = np.random.default_rng(1)
    M, n = 120, 480
    E = list(range(M))
    yield 'beta = 0', Model(n, M, E, [0] * M, 40), rng
    yield 'beta = y (slope 2)', Model(n, M, E, E, 40), rng
    yield 'beta random', Model(n, M, E, list(rng.integers(0, 60, M)), 40), rng
    p, q = 5, 4
    # unit length 120 points, period 30 points, 5 cells of 6 points, values i^2 mod 5
    val = [((y % 30) // 6) ** 2 % 5 for y in range(M)]
    yield 'squares mod 5, values/1 point', Model(n, M, E, val, 40), rng
    yield 'squares mod 5, values*3 points', Model(n, M, E, [3 * v for v in val], 40), rng
    E2 = [y for y in range(M) if y % 7 != 3]
    yield 'random +- digits on part', Model(n, M, E2, [int(x) for x in rng.integers(0, 2, len(E2)) * 5
                                                       + rng.integers(0, 2, len(E2))], 30), rng


if __name__ == '__main__':
    res = [part_A(s) for s in range(12)]
    print('A: exact identity <QT,T> = sum conj g(z\') int g(z\'+z) D(z;S-z\') dz:',
          all(r[0] for r in res), '(12 random cases, n = 23)')
    for name, mod, rng in examples():
        best = max((mod.maximise(rng) for _ in range(6)), key=lambda t: t[2])
        f, g, t = best
        r = run_steps(mod, f, g, 2 * t)
        print(f'B: {name:34s} C_E={mod.CE:.0f} tail>={t:.3f}  ' +
              '  '.join(f'{k}: {v:.3g}' for k, v in r.items()))
