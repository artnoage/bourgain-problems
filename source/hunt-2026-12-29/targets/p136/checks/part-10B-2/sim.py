"""Audit 2 of Part 10B: a simulation as a plausibility test of Theorem 21 (no proof).

BO : u_t = H u_xx - (u^2)_x + eps d_x f(x,u)      on R/2 pi Z, gaps gamma_n = lambda_n - lambda_{n-1} - 1 of L_u,
KdV: u_t = -u_xxx + 6 u u_x + eps d_x f(x,u)      on R/2 pi Z (rescaled), eigenvalues of -d_x^2 + u with period 4 pi.
Families of initial values which pass through the resonance omega_1 = 0.  ETDRK4, 2/3 rule.
Quantity: maximum over 0 <= t <= T0/eps and over the initial values of the changes.
"""
import sys
import numpy as np

EQ = sys.argv[1]
T0 = float(sys.argv[2])
EPS = [float(s) for s in sys.argv[3].split(",")]
DT = float(sys.argv[4])
n = int(sys.argv[5])
x = 2 * np.pi * np.arange(n) / n
k = np.fft.rfftfreq(n, 1.0 / n)
mask = (k <= n // 3) & (k > 0)


def f(s):
    return np.sin(x) * (1 + s) + 0.5 * np.cos(3 * x + 0.4) * s ** 2 + 0.4 * np.cos(s + 1) + 0.7 * np.cos(2 * x + 1) * s


if EQ == "BO":
    Lin = 1j * k ** 2

    def G(s):
        return -s * s
else:
    Lin = 1j * k ** 3

    def G(s):
        return 3 * s * s


def coeffs(dt):
    M = 32
    r = np.exp(1j * np.pi * 2 * (np.arange(1, M + 1) - 0.5) / M)
    LR = dt * Lin[:, None] + r[None, :]
    E = np.exp(dt * Lin)
    E2 = np.exp(dt * Lin / 2)
    Q = dt * np.mean((np.exp(LR / 2) - 1) / LR, axis=1)
    f1 = dt * np.mean((-4 - LR + np.exp(LR) * (4 - 3 * LR + LR ** 2)) / LR ** 3, axis=1)
    f2 = dt * np.mean((2 + LR + np.exp(LR) * (-2 + LR)) / LR ** 3, axis=1)
    f3 = dt * np.mean((-4 - 3 * LR - LR ** 2 + np.exp(LR) * (4 - LR)) / LR ** 3, axis=1)
    return E, E2, Q, f1, f2, f3


def run(u0, eps, T, dt, nout):
    E, E2, Q, f1, f2, f3 = coeffs(dt)
    ik = 1j * k * mask

    def N(v):
        s = np.fft.irfft(v, n, axis=1)
        return ik * np.fft.rfft(G(s) + eps * f(s), axis=1)

    v = np.fft.rfft(u0, axis=1) * mask
    steps = int(round(T / dt))
    every = max(1, steps // nout)
    out = [v.copy()]
    for j in range(1, steps + 1):
        Nv = N(v)
        a = E2 * v + Q * Nv
        Na = N(a)
        b = E2 * v + Q * Na
        Nb = N(b)
        c = E2 * a + Q * (2 * Nb - Nv)
        Nc = N(c)
        v = E * v + f1 * Nv + 2 * f2 * (Na + Nb) + f3 * Nc
        if j % every == 0:
            out.append(v.copy())
    return np.array(out)


def gaps_BO(v, K=80, nmax=12):
    uh = v / n
    lag = np.arange(K)[:, None] - np.arange(K)[None, :]
    A = np.zeros((K, K), complex)
    pos = (lag > 0) & (lag < len(uh))
    A[pos] = -uh[lag[pos]]
    A = A + A.conj().T + np.diag(np.arange(K).astype(float))
    lam = np.linalg.eigvalsh(A)
    return lam[1:nmax + 1] - lam[:nmax] - 1, lam[: nmax + 1]


def eig_KdV(v, K=64, nmax=24):
    uh = v / n
    m = np.arange(-K, K + 1)
    lag = m[:, None] - m[None, :]
    A = np.zeros((len(m), len(m)), complex)
    ok = (lag > 0) & (lag % 2 == 0) & (lag // 2 < len(uh))
    A[ok] = uh[lag[ok] // 2]
    A = A + A.conj().T + np.diag((m / 2.0) ** 2)
    return np.linalg.eigvalsh(A)[: nmax + 1]


def initial(num, seed):
    rng = np.random.default_rng(seed)
    U = []
    if EQ == "BO":
        for j in range(num):
            c = rng.normal(size=(5, 2)) * np.array([1, 0.5, 0.25, 0.12, 0.06])[:, None]
            w = sum(c[i, 0] * np.cos((i + 1) * x) + c[i, 1] * np.sin((i + 1) * x) for i in range(5))
            target = -0.5 * (0.85 + 0.3 * j / max(1, num - 1))
            lo, hi = 0.0, 8.0
            for _ in range(50):
                mid = (lo + hi) / 2
                lam0 = gaps_BO(np.fft.rfft(mid * w))[1][0]
                if lam0 > target:
                    lo = mid
                else:
                    hi = mid
            U.append(lo * w)
    else:
        # stationary cnoidal wave u'' = 3 u^2 + A, period 2 pi, mean 0 (Newton, even functions)
        u = 0.9 * np.cos(x)
        A0 = 0.0
        kk = np.fft.fftfreq(n, 1.0 / n)
        D2 = np.real(np.fft.ifft(-(kk ** 2)[:, None] * np.fft.fft(np.eye(n), axis=0), axis=0))
        J = np.zeros((n + 1, n + 1))
        for amp in (0.9, -0.9, 1.5, -1.5):
            u = amp * np.cos(x) + 0.2 * np.cos(2 * x)
            A0 = -1.0
            for _ in range(60):
                F = np.concatenate([D2 @ u - 3 * u * u - A0, [u.mean()]])
                J[:n, :n] = D2 - np.diag(6 * u)
                J[:n, n] = -1
                J[n, :n] = 1.0 / n
                J[n, n] = 0
                d = np.linalg.lstsq(J, -F, rcond=None)[0]
                u = u + d[:n]
                A0 += d[n]
            if np.abs(F).max() < 1e-9 and np.abs(u).max() > 0.1:
                break
        print("stationary cnoidal wave: residual %.1e, max |u| = %.3f, A = %.4f" % (np.abs(F).max(), np.abs(u).max(), A0))
        for j in range(num):
            c = rng.normal(size=(4, 2)) * 0.25
            w = sum((c[i, 0] * np.cos((i + 1) * x) + c[i, 1] * np.sin((i + 1) * x)) / (i + 1) for i in range(4))
            sh = rng.integers(0, n)
            U.append((0.85 + 0.3 * j / max(1, num - 1)) * np.roll(u, sh) + w * (j % 2))
    return np.array(U)


num = 24
u0 = initial(num, 5)
for dt, tag in ((DT, "dt = %g" % DT),):
    o = run(u0, 0.0, 100.0, dt, 4)
    if EQ == "BO":
        a = max(np.abs(gaps_BO(o[-1][i])[0] - gaps_BO(o[0][i])[0]).max() for i in range(num))
    else:
        a = max(np.abs(eig_KdV(o[-1][i]) - eig_KdV(o[0][i])).max() for i in range(num))
    print("unperturbed equation, time 100, %s: largest change %.1e" % (tag, a))
for eps in EPS:
    o = run(u0, eps, T0 / eps, DT, 120)
    best = np.zeros(num)
    high = np.abs(o[:, :, n // 3 - 4: n // 3 + 1] / n).max()
    sup = np.sqrt(np.sum(2 * (k ** 6) * np.abs(o / n) ** 2, axis=2)).max()
    for i in range(num):
        if EQ == "BO":
            g = np.array([gaps_BO(o[t][i])[0] for t in range(len(o))])
            best[i] = (np.abs(g - g[0]) @ np.arange(1, 13)).max()
        else:
            e = np.array([eig_KdV(o[t][i]) for t in range(len(o))])
            best[i] = np.abs(e - e[0]).max()
    print("eps = %.4f  T0 = %g  max change %.4f  median %.4f   max |u|_3 = %.1f   highest modes %.0e" % (eps, T0, best.max(), np.median(best), sup, high), flush=True)
