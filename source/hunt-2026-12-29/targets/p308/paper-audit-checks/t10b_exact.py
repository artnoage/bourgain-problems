"""(a) The apparent violation of (1) in t10_final.py (ratio 1.33) is a rounding effect: the worst points are recomputed with 50 digits.
(b) Step C with the t_1-integral in closed form (the resonance peak is narrower than any grid)."""
import numpy as np
import mpmath as mp
mp.mp.dps = 50
rng = np.random.default_rng(11)
n1 = n2 = 8
idx = {(a, b): a * n2 + b for a in range(n1) for b in range(n2)}
A = np.zeros((64, 64))
for (a, b), k_ in idx.items():
    for q in ((a + 1, b), (a, (b + 1) % n2)):
        if q in idx:
            A[k_, idx[q]] = A[idx[q], k_] = 1
x, xp, xpp, x3 = idx[(3, 3)], idx[(4, 3)], idx[(3, 4)], idx[(4, 4)]
y1, y2 = idx[(2, 3)], idx[(3, 2)]
U = [x, xp, xpp, x3]
nb = [k for k in range(64) if (A[y1, k] or A[y2, k]) and k != x]
others = [k for k in range(64) if k not in U + [y1, y2]]


def raw(size):
    v = rng.normal(size=64) * 10 ** rng.uniform(-2, 1.5, size=64)
    v[nb] = size * (1 + rng.random(len(nb))) * rng.choice([-1, 1], len(nb))
    v[U + [y1, y2]] = 0
    return v, rng.uniform(-0.8, 0.8), sorted(rng.choice(others, rng.integers(1, 9), replace=False))


def reduced(v, E, P):
    D0 = (A + np.diag(v) - E * np.eye(64)).astype(complex)
    for p in U + P:
        D0[p, p] -= 1j
    F = [k for k in range(64) if k not in (x, y1, y2)]
    h = A[np.ix_(F, [x, y1, y2])]
    X = np.linalg.solve(D0[np.ix_(F, F)], h)
    nu0 = E + 1j + h[:, 0] @ X[:, 0]
    k = 1 - h[:, 0] @ X[:, 1:]
    Xi = -E * np.eye(2) - h[:, 1:].T @ X[:, 1:]
    L2 = [q for q in range(64) if q not in (y1, y2)]
    G2 = np.linalg.inv(D0[np.ix_(L2, L2)])
    H = A[np.ix_(L2, [y1, y2])]
    Ui = [L2.index(q) for q in U]
    b = -G2[Ui] @ H
    out = []
    for p in P:
        j = L2.index(p)
        out.append((G2[Ui, j], -H.T @ G2[:, j]))
    return nu0, k, Xi + np.outer(k, k) / nu0, b, out


def exact(v, E, P, t1, t2):
    """ratio in (1) with 50 digits"""
    M = mp.matrix(64, 64)
    for i in range(64):
        for l in range(64):
            if A[i, l]:
                M[i, l] = mp.mpf(1)
        M[i, i] = mp.mpf(float(v[i])) - mp.mpf(float(E))
    M[y1, y1] += mp.mpf(float(t1))
    M[y2, y2] += mp.mpf(float(t2))
    for p in U + list(P):
        M[int(p), int(p)] -= mp.mpc(0, 1)
    e = mp.matrix(64, 1)
    e[x] = 1
    s = mp.lu_solve(M, e)
    return float(abs(s[y1] + s[y2] - 1) / (2 * mp.sqrt(abs(s[x])))), float(abs(s[x]))


worst = []
ratios = {}
for trial in range(1500):
    size = 10 ** rng.uniform(2.5, 7)
    v, E, P = raw(size)
    nu0, k, Bst, b, out = reduced(v, E, P)
    q12, B12 = -1 / nu0, Bst[0, 1]
    m = 2000
    t2 = np.clip(-Bst[1, 1].real + 10 ** rng.uniform(-9, 0, m) * rng.choice([-1, 1], m), -1, 1)
    B22 = t2 + Bst[1, 1]
    z1 = -(Bst[0, 0] - B12 ** 2 / B22)
    b1 = b[0, 0] - b[0, 1] * B12 / B22
    q1 = q12 + b[0, 1] ** 2 / B22
    t1 = np.clip((z1 - b1 ** 2 / q1).real + 10 ** rng.uniform(-9, -2, m) * rng.choice([-1, 1], m), -1, 1)
    B11 = t1 + Bst[0, 0]
    det = B11 * B22 - B12 ** 2
    e1, e2 = (b[0, 0] * B22 - b[0, 1] * B12) / det, (b[0, 1] * B11 - b[0, 0] * B12) / det
    q = q12 + b[0, 0] * e1 + b[0, 1] * e2
    r = abs(e1 + e2 - 1) / (2 * abs(q) ** .5)
    i = int(np.argmax(r))
    worst.append((float(r[i]), v, E, P, t1[i], t2[i], abs(q[i])))
    for lam in (1e4, 1e5, 1e6, 1e7, 1e8):
        dl = (lam - 1) ** -.5

        def interval(B0, bb):
            s = q12 * B0 + bb ** 2
            A2 = abs(q12) ** 2 - dl ** 2
            A1 = 2 * (np.conj(q12) * s).real - 2 * dl ** 2 * B0.real
            A0 = abs(s) ** 2 - dl ** 2 * abs(B0) ** 2
            disc = A1 ** 2 - 4 * A2 * A0
            if disc <= 0:
                return None
            lo, hi = max((-A1 - disc ** .5) / (2 * A2), -1), min((-A1 + disc ** .5) / (2 * A2), 1)
            return (lo, hi) if hi > lo else None
        I2, I1 = interval(Bst[1, 1], b[0, 1]), interval(Bst[0, 0], b[0, 0])
        if not (I1 and I2):
            continue
        for a, c in out:
            def line(t2, lo, hi):
                """int_lo^hi n dt1, closed form"""
                B22 = t2 + Bst[1, 1]
                z = -(Bst[0, 0] - B12 ** 2 / B22)
                al = a[:, None] + b[:, 1:2] * c[1] / B22
                be = (b[:, 0:1] - b[:, 1:2] * B12 / B22) * (c[0] - B12 * c[1] / B22)
                y = np.maximum(z.imag, 1e-300)
                at = (np.arctan((hi - z.real) / y) - np.arctan((lo - z.real) / y)) / y
                lg = np.log((hi - z.real) - 1j * y) - np.log((lo - z.real) - 1j * y)
                return np.sum(abs(al) ** 2 * (hi - lo) + 2 * (np.conj(al) * be * lg).real + abs(be) ** 2 * at, axis=0)
            g = (np.arange(400) + .5) / 400
            small = line(I2[0] + g * (I2[1] - I2[0]), *I1).mean() * (I2[1] - I2[0])
            # t2 over [-1,1]: grid refined near the resonance t2 = -Re B22
            c0 = np.clip(-Bst[1, 1].real, -1, 1)
            s = np.sign(np.linspace(-1, 1, 4001)) * abs(np.linspace(-1, 1, 4001)) ** 5
            nodes = np.unique(np.clip(c0 + 2 * s, -1, 1))
            mid, wd = (nodes[1:] + nodes[:-1]) / 2, np.diff(nodes)
            full = (line(mid, -1, 1) * wd).sum()
            ratios.setdefault(lam, []).append(small / full / dl)
worst.sort(key=lambda w: -w[0])
print('(a) worst points of (1): double precision ratio, |q|, ratio with 50 digits, |q| with 50 digits')
for w in worst[:12]:
    print(f'   {w[0]:.4f}  {w[6]:.2e}   ', '%.6f  %.2e' % exact(*w[1:6]))
print('(b) Step C: max of int_{S1xS2} n/(delta int n), inner integral in closed form')
for lam in sorted(ratios):
    print(f'   lambda={lam:.0e}: {max(ratios[lam]):.3f}  ({len(ratios[lam])} cases)')
