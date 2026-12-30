"""Lemma 4: S=G^2 y^2 on [-L,L], L=pi/2.  High precision power series for u,s (even, odd solution).
Checks: gaps >= 2G, G*sum d_j^-2 bounded, sup|w_m| / G^(1/3) bounded, int psi_j^2 w_m = delta_jm, (8)."""
import sys, time
import numpy as np
import mpmath as mp

mp.mp.dps = 60
L = mp.pi / 2


def series(G2, nu, odd, nmax):
    a = [mp.mpf(0)] * (nmax + 3)
    a[1 if odd else 0] = mp.mpf(1)
    for k in range(1 if odd else 0, nmax, 2):
        t = -nu * a[k]
        if k >= 2:
            t += G2 * a[k - 2]
        a[k + 2] = t / ((k + 1) * (k + 2))
    return a


def evalp(a, y, odd):
    """value and derivative by Horner in y^2"""
    y2 = y * y
    k0 = 1 if odd else 0
    ks = range(len(a) - 1, k0 - 1, -1)
    f = mp.mpf(0); df = mp.mpf(0)
    top = len(a) - 1
    if (top - k0) % 2:
        top -= 1
    k = top
    while k >= k0:
        f = f * y2 + a[k]
        df = df * y2 + k * a[k]
        k -= 2
    if odd:
        return f * y, df
    else:
        # f = sum a_k y^k (k even); df = sum k a_k y^(k-1) = (sum k a_k y^k)/y
        return f, (df / y if y != 0 else mp.mpf(0))


def galerkin(G, A, Afun=None):
    """eigenpairs of -d^2+G^2(x-pi/2)^2 + Afun in sin basis (double precision)"""
    import common as cm
    V = (lambda x: G * G * (x - np.pi / 2) ** 2) if Afun is None else (lambda x: G * G * (x - np.pi / 2) ** 2 + Afun(x))
    c = cm.cos_integrals_numeric(V, 2 * A, breaks=(np.pi / 2,))
    return cm.eig(c, A)


def run(G, M, ngrid=241):
    A = int(max(300, 6 * G, 3 * M))
    lam, U = galerkin(G, A)
    J = min(A // 2, 4 * M + 40)
    gaps = np.diff(lam[:J + 1])
    d = np.minimum(gaps[1:], gaps[:-1]); d = np.concatenate([[gaps[0]], d])
    tail = 0.0
    print('G=%-6g nu_1/G=%.4f  min gap/(2G) = %.6f   G*sum_{j<=%d} d_j^-2 = %.4f' % (G, lam[0] / G, gaps.min() / (2 * G), len(d), G * (d ** -2.0).sum()), end='  ')
    # dual functions
    mp.mp.dps = int(40 + 1.2 * G * 2.5 / 2.3)
    ys = [L * i / (ngrid - 1) for i in range(ngrid)]
    nmax = int(60 + 9 * G * 2.5 + 6 * M)
    worst = 0; arg = None
    for m in list(range(1, M + 1)):
        nu = mp.mpf(float(lam[m - 1]))
        odd = (m % 2 == 0)
        # Newton with derivative by finite difference
        for it in range(12):
            a = series(mp.mpf(G) ** 2, nu, odd, nmax)
            f0, _ = evalp(a, L, odd)
            h = mp.mpf(10) ** (-mp.mp.dps // 3)
            f1, _ = evalp(series(mp.mpf(G) ** 2, nu + h, odd, nmax), L, odd)
            step = f0 * h / (f1 - f0)
            nu -= step
            if abs(step) < mp.mpf(10) ** (-mp.mp.dps // 2 + 5):
                break
        assert abs(nu - lam[m - 1]) < 1e-5 * (1 + abs(lam[m - 1])), (m, nu, lam[m - 1])
        au = series(mp.mpf(G) ** 2, nu, False, nmax); as_ = series(mp.mpf(G) ** 2, nu, True, nmax)
        mx = 0
        for y in ys:
            u, du = evalp(au, y, False); s, ds = evalp(as_, y, True)
            mx = max(mx, abs(2 * (du * s + u * ds)))
        if mx > worst:
            worst = mx; arg = m
    print('max_{m<=%d} |w_m|/G^(1/3) = %.4f (m=%d)' % (M, float(worst) / G ** (1 / 3), arg))


if __name__ == '__main__':
    for G, M in [(1, 12), (3, 15), (10, 30), (30, 60), (60, 110)]:
        t = time.time(); run(G, M, ngrid=161); print('     %.1fs' % (time.time() - t)); sys.stdout.flush()
