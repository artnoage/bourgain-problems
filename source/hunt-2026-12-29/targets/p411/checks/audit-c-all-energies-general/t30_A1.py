# Test of condition (A1) for v(x) = 2 lam cos(2 pi x) + c2 cos(4 pi x), golden mean.
# L(e, y) by products of transfer matrices, averaged over several phases; slopes in units of 2 pi.
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal

om = (np.sqrt(5) - 1) / 2


def lyap(e, ys, lam, c2, n=200000, nph=8, seed=1):
    rng = np.random.default_rng(seed)
    x = rng.random((len(ys), nph))
    y = np.asarray(ys)[:, None]
    a = np.ones_like(x, dtype=complex)
    b = np.zeros_like(a)
    s = np.zeros_like(x)
    burn = 2000
    for k in range(n + burn):
        z = x + 1j * y
        t = e - 2 * lam * np.cos(2 * np.pi * z) - c2 * np.cos(4 * np.pi * z)
        a, b = t * a - b, a
        r = np.sqrt(np.abs(a) ** 2 + np.abs(b) ** 2)
        a /= r
        b /= r
        if k >= burn:
            s += np.log(r)
        x = (x + om) % 1.0
    return (s / n).mean(axis=1)


def spectrum(lam, c2, N=3000, x0=0.1234):
    n = np.arange(N)
    d = 2 * lam * np.cos(2 * np.pi * (x0 + n * om)) + c2 * np.cos(4 * np.pi * (x0 + n * om))
    return eigvalsh_tridiagonal(d, np.ones(N - 1))


if __name__ == "__main__":
    lam, c2 = 2.0, 0.4
    ev = spectrum(lam, c2)
    g = np.diff(ev)
    i = np.argsort(g)[::-1][:6]
    print("box spectrum in [%.4f, %.4f]; largest spacings:" % (ev[0], ev[-1]))
    for j in sorted(i):
        print("   (%.4f, %.4f) length %.4f" % (ev[j], ev[j + 1], g[j]))
    ys = np.arange(0.0, 0.421, 0.02)
    for e in (-5.2, -5.35, -5.5, -5.6, -5.8, -6.2, -7.0, 6.3, 6.6, 7.0, 8.0):
        L = lyap(e, ys, lam, c2, n=60000)
        sl = np.diff(L) / (0.02 * 2 * np.pi)
        print("e=%6.2f L(e)=%.4f slopes/2pi: %s" % (e, L[0], " ".join("%.2f" % t for t in sl)))
