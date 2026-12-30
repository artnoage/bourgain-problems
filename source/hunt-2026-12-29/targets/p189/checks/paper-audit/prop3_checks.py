"""Checks for Section 4 of the paper p189 (floating point / mpmath; not a proof).
(a) (4.10), (4.11) and the operator formulas of Remark 4.6(3) for random V, S, k, j;
(b) the derivative formulas (4.6);
(c) the example of Remark 4.6(2): f = 0, gradient 0, Gap, and V_x = C_0/(2 B_0) at the sites with B_0 != 0;
    second order behaviour of f under a random perturbation;
(d) consequences of (4.3), (4.4): kappa_2 <= n^-2, n kappa_1 < 1, m n (2n+1)^m <= n^{4m};
(e) the Lipschitz constant of the net on random examples against the bound C m^2 w (2D)^{2w+m+5} (tiny w only);
(f) an exact (sympy) proof that (4.10), (4.11) are polynomial identities.
"""
import math

import mpmath as mp
import numpy as np
import sympy as sp

rng = np.random.default_rng(1)


def ham(V):
    n = len(V)
    return np.diag(V) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)


# (a), (b)
worst_rec = worst_op = worst_d1 = worst_d2 = 0
for trial in range(200):
    n = int(rng.integers(4, 14))
    B = 2.0
    V = rng.uniform(-B, B, n)
    H = ham(V)
    E, ph = np.linalg.eigh(H)
    phi = np.zeros((n + 2, n))
    phi[1:n + 1] = ph
    d = int(rng.integers(2, n))
    S = rng.choice(n, d, replace=False)
    k = np.zeros(n)
    k[S] = rng.integers(1, 4, d) * rng.choice([-1, 1], d)
    Vx = np.concatenate([[0], V, [0]])
    sharp = np.zeros((n + 2, n))
    for x in range(1, n + 1):
        sharp[x] = E * phi[x] - phi[x - 1]
    j = int(rng.integers(0, 4))
    w = k * E ** j
    A = (w * phi ** 2).sum(1)
    Bj = (w * phi * sharp).sum(1)
    C = (w * sharp ** 2).sum(1)
    A1 = (w * E * phi ** 2).sum(1)
    for x in range(1, n):
        worst_rec = max(worst_rec, abs(A[x + 1] - (C[x] - 2 * Vx[x] * Bj[x] + Vx[x] ** 2 * A[x])),
                        abs(A1[x + 1] - (Bj[x + 1] + Bj[x] - Vx[x] * A[x])))
    Aop = ph @ np.diag(k) @ ph.T
    HjA = np.linalg.matrix_power(H, j) @ Aop
    for x in range(1, n):
        worst_op = max(worst_op, abs(A[x] - HjA[x - 1, x - 1]), abs(Bj[x] - HjA[x - 1, x] - Vx[x] * A[x]))
    x = int(rng.integers(0, n))
    gap = np.diff(E).min()
    if gap > 0.05:
        hh = 1e-4
        ev = []
        for s in (-1, 0, 1):
            W = V.copy()
            W[x] += s * hh
            ev.append(np.linalg.eigvalsh(ham(W)))
        d1 = (ev[2] - ev[0]) / (2 * hh)
        d2 = (ev[2] - 2 * ev[1] + ev[0]) / hh ** 2
        form = np.array([2 * sum(ph[x, i] ** 2 * ph[x, l] ** 2 / (E[i] - E[l]) for l in range(n) if l != i) for i in range(n)])
        worst_d1 = max(worst_d1, np.abs(d1 - ph[x] ** 2).max())
        worst_d2 = max(worst_d2, np.abs(d2 - form).max())
print("(a) max error of (4.10),(4.11):", worst_rec, " operator formulas:", worst_op)
print("(b) max error first derivative:", worst_d1, " second derivative (difference quotient):", worst_d2)

# (c)
mp.mp.dps = 40
for n in (14, 29, 44, 59):
    N = n + 1
    v = mp.mpf('0.3')
    E = [v + 2 * mp.cos(mp.pi * i / N) for i in range(0, N + 1)]
    ph = lambda i, x: mp.sqrt(mp.mpf(2) / N) * mp.sin(mp.pi * i * x / N)
    a, b, c = N // 5, 2 * N // 5, N // 3
    k = {a: 1, N - a: -1, b: -1, N - b: 1, c: -1, N - c: 1}
    f = sum(kk * E[i] for i, kk in k.items())
    A0 = [sum(kk * ph(i, x) ** 2 for i, kk in k.items()) for x in range(0, N + 1)]
    gap = min(abs(E[i] - E[i + 1]) for i in range(1, n))
    sh = lambda i, x: E[i] * ph(i, x) - ph(i, x - 1)
    B0 = [sum(kk * ph(i, x) * sh(i, x) for i, kk in k.items()) for x in range(1, N)]
    C0 = [sum(kk * sh(i, x) ** 2 for i, kk in k.items()) for x in range(1, N)]
    det = [C0[t] / (2 * B0[t]) for t in range(len(B0)) if abs(B0[t]) > 1e-20]
    dev = max(abs(q - v) for q in det)
    # second order: V -> V + s*g
    g = rng.normal(size=n)
    vals = []
    for s in (1e-3, 2e-3, 4e-3):
        ev = np.sort(np.linalg.eigvalsh(ham(float(v) + s * g)))[::-1]
        vals.append(sum(kk * ev[i - 1] for i, kk in k.items()))
    print(f"(c) n={n}: distinct indices={len(k) == 6} |k|_1={sum(map(abs, k.values()))} f={mp.nstr(f, 3)} max|A|={mp.nstr(max(map(abs, A0)), 3)} "
          f"min gap*n^2={mp.nstr(gap * n * n, 5)} sites with B_0!=0: {len(det)}/{n}, max|C0/(2B0)-v|={mp.nstr(dev, 3)}; "
          f"f(s)/s^2 for s=1e-3,2e-3,4e-3: {[round(vals[q] / s ** 2, 3) for q, s in enumerate((1e-3, 2e-3, 4e-3))]}")

# (d)
bad = 0
for m in range(2, 60):
    for n in (64 * m ** 3 + 1, 200 * m ** 3, 10 ** 9):
        if n < 64 * m ** 3 + 1:
            continue
        L = 32 * m * math.log(n)  # smallest admitted log 1/kappa in (4.3)
        if not (L / (16 * m) >= 2 * math.log(n) - 1e-9 and L / 4 > math.log(n) and
                math.log(m) + math.log(n) + m * math.log(2 * n + 1) <= 4 * m * math.log(n)):
            bad += 1
print("(d) violations:", bad)

# (e) Lipschitz constant of (B_j, C_j) in theta, exact derivative by finite differences, small w
B = 1.5
D = 2 * B + 3
worst = 0
for trial in range(300):
    m = int(rng.integers(2, 5))
    d = int(rng.integers(2, m + 1))
    w = int(rng.integers(2, 9))
    khat = np.ones(d)
    for _ in range(m - d):
        khat[rng.integers(0, d)] += 1
    khat *= rng.choice([-1, 1], d)
    V = rng.choice([-B, B], w + 1)
    j = int(rng.integers(0, m + 1))

    def BC(th):
        Eh, p0, p1 = th.reshape(3, d)
        prev, cur = p0.copy(), p1.copy()
        out = []
        for s in range(w):
            shp = Eh * cur - prev
            out += [(khat * Eh ** j * cur * shp).sum(), (khat * Eh ** j * shp ** 2).sum()]
            prev, cur = cur, shp - V[s] * cur
        return np.array(out)

    th = rng.choice([-D, D], 3 * d) * rng.uniform(0.8, 1.0, 3 * d)
    J = np.zeros((2 * w, 3 * d))
    for q in range(3 * d):
        e = np.zeros(3 * d)
        e[q] = 1e-6
        J[:, q] = (BC(th + e) - BC(th - e)) / 2e-6
    lip = np.abs(J).sum(1).max()
    worst = max(worst, lip / (m ** 2 * w * (2 * D) ** (2 * w + m + 5)))
print("(e) max of (Lipschitz constant)/(m^2 w (2D)^(2w+m+5)):", worst)

# (f)
E1, E2, k1, k2, v, p1, p2, q1, q2 = sp.symbols('E1 E2 k1 k2 v p1 p2 q1 q2')
j = 3
sh = lambda E, p, q: E * p - q
nx = lambda E, p, q: (E - v) * p - q
A = lambda jj, P, Q: k1 * E1 ** jj * P ** 2 + k2 * E2 ** jj * Q ** 2
Aj = A(j, p1, p2)
Bj = k1 * E1 ** j * p1 * sh(E1, p1, q1) + k2 * E2 ** j * p2 * sh(E2, p2, q2)
Cj = k1 * E1 ** j * sh(E1, p1, q1) ** 2 + k2 * E2 ** j * sh(E2, p2, q2) ** 2
P1, P2 = nx(E1, p1, q1), nx(E2, p2, q2)
Bn = k1 * E1 ** j * P1 * sh(E1, P1, p1) + k2 * E2 ** j * P2 * sh(E2, P2, p2)
print("(f) (4.10):", sp.expand(A(j, P1, P2) - (Cj - 2 * v * Bj + v ** 2 * Aj)), " (4.11):", sp.expand(A(j + 1, P1, P2) - (Bn + Bj - v * Aj)))
