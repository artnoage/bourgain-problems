"""Floating point tests (evidence only) for Sections 1, 5, 6 of the note:
 T1  Lemma 7 with random idempotent matrices
 T2  the identities for w_s, delta^2 w_s, W~_s; norms of W_s
 T3  Lemma 10, Lemma 11 and the short substitute  (3/2) rho eps + V'/(4 rho)
 T4  N sum |delta^2 b| <= 2Y + 6m + 4Z   and Z <= 3Y + 2C  (proof of Theorem D)
 T5  1-|mu^(l)| <= l^2 (1-|mu^(1)|) for probability measures
"""
import numpy as np
from fractions import Fraction as Fr
rng = np.random.default_rng(12345)


def T1(trials=4000):
    worst = 0
    for _ in range(trials):
        d = rng.integers(2, 9)
        r = rng.integers(1, d)
        A = rng.normal(size=(d, r)) + 1j * rng.normal(size=(d, r))
        B = rng.normal(size=(d, r)) + 1j * rng.normal(size=(d, r))
        if rng.random() < .5:                       # sparse / badly scaled variants
            A *= rng.random((d, 1)) ** 6
            B *= rng.random((d, 1)) ** 6
        G = B.T @ A
        if abs(np.linalg.det(G)) < 1e-8:
            continue
        E = A @ np.linalg.inv(G) @ B.T
        assert np.abs(E @ E - E).max() < 1e-5 * max(1, np.abs(E).max() ** 2)
        rr = np.abs(E).sum(1)
        C = max(1, rr.max())
        U = rr >= .5
        rhs = 2 * C * np.abs(E[:, U]).sum(1)
        worst = max(worst, (rr / np.maximum(rhs, 1e-300)).max())
    return worst


def w(s, n):
    if s == 0:
        return Fr(1) if n in (0, 1) else Fr(0)
    if s < 0:
        return Fr(0)
    a, b, c = Fr(2) ** (s - 1), Fr(2) ** s, Fr(2) ** (s + 1)
    if n <= a or n >= c:
        return Fr(0)
    return (n - a) / (b - a) if n <= b else (c - n) / (c - b)


def L1(c, off=0, os=16):
    c = np.asarray(c, complex)
    M = os * max(16, len(c))
    M = 1 << int(np.ceil(np.log2(M)))
    return np.abs(np.fft.fft(c, M)).mean()


def T2():
    for n in range(0, 600):
        assert sum(w(s, n) for s in range(0, 12)) == 1
    for s in range(1, 9):
        N = 2 ** s
        wt = [w(s - 1, n) + w(s, n) + w(s + 1, n) for n in range(0, 4 * N + 3)]
        assert all(wt[n] == 1 for n in range(N // 2, 2 * N + 1))
        assert wt[4 * N] == 0 and wt[4 * N + 1] == 0
        d2 = {n: w(s, n + 1) - 2 * w(s, n) + w(s, n - 1) for n in range(1, 2 * N + 3)}
        nz = {n: v for n, v in d2.items() if v != 0}
        assert nz == {N // 2: Fr(2, N), N: Fr(-3, N), 2 * N: Fr(1, N)}, (s, nz)
    print('T2 norms ||W_s||_1:', [round(L1([float(w(s, n)) for n in range(0, 2 ** (s + 1) + 1)]), 3) for s in range(0, 10)])


def T3(trials=300):
    r10 = r11 = rsub = 0
    for _ in range(trials):
        s = int(rng.integers(1, 9))
        N = 2 ** s
        J = int(rng.integers(1, 5))
        b = np.zeros((J, 2 * N + 3), complex)         # index n = 0..2N+2
        idx = np.arange(N // 2 + 1, 2 * N)
        kind = rng.integers(0, 4)
        if kind == 0:
            b[:, idx] = rng.normal(size=(J, len(idx)))
        elif kind == 1:
            b[:, idx] = np.exp(2j * np.pi * rng.random((J, 1)) * idx)
        elif kind == 2:
            t = (idx - N / 2) / (1.5 * N)
            b[:, idx] = np.sin(np.pi * t) * rng.random((J, 1))
        else:
            b[:, rng.choice(idx, size=min(3, len(idx)), replace=False)] = 1
        lhs = sum(L1(b[j]) for j in range(J))
        bb = np.pad(b, ((0, 0), (1, 1)))
        d2 = np.abs(bb[:, 2:] - 2 * bb[:, 1:-1] + bb[:, :-2]).sum()
        eps = np.abs(b).sum(0).max()
        V = N * d2
        r10 = max(r10, lhs / (9 * V))
        for r in range(0, s + 1):
            r11 = max(r11, lhs / (2 ** (r + 1) * eps + 27 * 2.0 ** (-r) * V))
        for rho in np.geomspace(.01, 4 * N, 60):
            rsub = max(rsub, lhs / (1.5 * rho * eps + V / (4 * rho)))
    return r10, r11, rsub


def T4(trials=400):
    q1 = q2 = 0
    for _ in range(trials):
        s = int(rng.integers(1, 9))
        N = 2 ** s
        J = int(rng.integers(1, 4))
        n = np.arange(0, 2 * N + 3)
        k = rng.integers(0, 3)
        if k == 0:
            a = rng.normal(size=(J, len(n))) + 1j * rng.normal(size=(J, len(n)))
        elif k == 1:
            a = np.exp(1j * rng.normal(size=(J, 1)) * np.log(n + 1.))
        else:
            a = np.cumsum(np.cumsum(rng.normal(size=(J, len(n))), 1), 1) / N ** 2
        C = np.abs(a).sum(0).max()
        ws = np.array([float(w(s, int(x))) for x in n])
        b = a * ws
        d2 = lambda z: z[:, 2:] - 2 * z[:, 1:-1] + z[:, :-2]          # index n = 1 ..
        nn = n[1:-1]
        A2 = np.abs(d2(a)).sum(0)
        B2 = np.abs(d2(b)).sum(0)
        Y = (nn * A2)[(nn > N / 2) & (nn < 2 * N)].sum()
        D = np.abs(np.diff(a, axis=1)).sum(0)
        m0 = np.arange(len(D))
        Z = D[(m0 >= N // 2) & (m0 < 2 * N)].sum()
        ms = np.abs(a).sum(0)[N // 2:2 * N + 1].max()
        q1 = max(q1, N * B2.sum() / (2 * Y + 6 * ms + 4 * Z))
        q2 = max(q2, Z / (3 * Y + 2 * C))
    return q1, q2


def T5(trials=20000):
    worst = 0
    for _ in range(trials):
        p = rng.integers(2, 6)
        c = rng.dirichlet(np.ones(p) * rng.choice([.1, 1, 5]))
        x = np.exp(2j * np.pi * rng.random(p) * rng.choice([.02, .2, 1]))
        l = int(rng.integers(1, 9))
        lhs = 1 - abs((c * x ** l).sum())
        rhs = l * l * (1 - abs((c * x).sum()))
        worst = max(worst, lhs / rhs if rhs > 1e-9 else 0)
    return worst


print('T1 max r_i /(2C sum_U |E_ij|) =', T1())
T2()
print('T3 max ratios lhs/rhs: Lemma 10, Lemma 11, short substitute =', T3())
print('T4 max ratios: N sum|d2b|/(2Y+6m+4Z), Z/(3Y+2C) =', T4())
print('T5 max ratio =', T5())
