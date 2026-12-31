"""Lemma 10: the explicit maps of the text (Psi, Psi', U) and of my second proof (evaluation at interior points).
All norms are computed on grids fine enough for the degrees that occur; they are tests, not proofs."""
import numpy as np

rng = np.random.default_rng(1)


def bump(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    p = x > 0
    out[p] = np.exp(-1.0 / x[p])
    return out


def rho(x):
    """smooth step: 0 for x<=-1, 1 for x>=1, rho(x)+rho(-x)=1"""
    a = bump(1 + np.asarray(x, float))
    b = bump(1 - np.asarray(x, float))
    return a / (a + b)


def r(x):
    return np.sin(np.pi / 2 * rho(x))


def values(coef, kmin, G):
    """values of sum_k coef[k-kmin] e^{ikt} on t = 2 pi g/G"""
    a = np.zeros(G, complex)
    for i, c in enumerate(coef):
        a[(kmin + i) % G] += c
    return np.fft.ifft(a) * G


def supn(coef, over=16):
    G = over * max(8, len(coef))
    return np.abs(values(coef, 0, G)).max()


def u1(x, m):
    return r(1 - 2 * np.asarray(x, float) / m)


def u2(x, m):
    return r(2 * np.asarray(x, float) / m - 1)


def Psi(g, m):
    n = len(g)
    k = np.arange(n + m)
    a = np.zeros(n + m, complex)
    a[:n] = u1(k[:n], m) * g
    b = np.zeros(n + m, complex)
    b[m:] = u2(k[m:] - m, m) * g
    return a - b


def Psip(h, m):
    n = len(h) - m
    k = np.arange(n)
    return u1(k, m) * h[:n] - u2(k, m) * h[m:]


def L1(coef, kmin, G):
    return np.abs(values(coef, kmin, G)).mean()


def test(n, m):
    N = n + m
    # algebra
    g = rng.normal(size=n) + 1j * rng.normal(size=n)
    err = np.abs(Psip(Psi(g, m), m) - g).max()
    # upper bounds for the norms from the kernels used in the text
    x = np.arange(-2 * m, m + 1)
    cut = r(3 + 2 * x / m)
    K1 = u1(x, m) * cut
    K2 = (1 - u2(x, m)) * cut
    G = 64 * max(m, 2)
    nPsi = L1(K1, -2 * m, G) + 1 + L1(K2, -2 * m, G)
    # kernel: v(k) = u2(k) u1(k-m)
    k = np.arange(2 * m)
    v = u2(k, m) * u1(k - m, m)
    err_v = np.abs(v[:m] ** 2 + v[m:] ** 2 - 1).max()
    # U: l_inf^m -> K, exact norm = max_t (1/m) sum_j |B(t-2 pi j/m)|
    over = 64
    B = np.abs(values(v, 0, over * m)).reshape(m, over)
    nU = B.sum(axis=0).max() / m
    nUinv = L1(v, 0, over * m)
    # check: U x in the kernel of Psi', and U^{-1}
    xx = rng.normal(size=m) + 1j * rng.normal(size=m)
    y = np.fft.fft(xx) / m
    h = np.zeros(N, complex)
    h[: 2 * m] = v * np.concatenate([y, y])
    err_ker = np.abs(Psip(h, m)).max()
    f1 = v * h[: 2 * m]
    back = np.array([np.sum(f1 * np.exp(2j * np.pi * np.arange(2 * m) * l / m)) for l in range(min(m, 5))])
    err_inv = np.abs(back - xx[: min(m, 5)]).max()
    # constant of t_N ~ t_n + l_inf^m
    c = max(nPsi, nUinv * (1 + nPsi * nPsi)) * (nPsi + nU)
    # second proof: b_k = 2^{k/m} h(k/m), h(x)+h(x+1)=1
    hh = rho(2 * (k / m) - 1) * (k < m) + (1 - rho(2 * (k / m - 1) - 1)) * (k >= m)
    b = 2.0 ** (k / m) * hh
    err_h = np.abs(hh[:m] + hh[m:] - 1).max()
    BB = np.abs(values(b, 0, over * m)).reshape(m, over)
    nS = BB.sum(axis=0).max() / m
    # S x at zeta_l
    z = 2.0 ** (-1.0 / m) * np.exp(2j * np.pi * np.arange(min(m, 5)) / m)
    s = b * np.concatenate([y, y])
    err_S = max(abs(np.sum(s * zz ** np.arange(2 * m)) - xx[l]) for l, zz in enumerate(z))
    # projection R f = S E f, complement (z^m - 1/2) t_n
    f = rng.normal(size=N) + 1j * rng.normal(size=N)
    zall = 2.0 ** (-1.0 / m) * np.exp(2j * np.pi * np.arange(m) / m)
    Ef = np.array([np.polyval(f[::-1], zz) for zz in zall]) if m <= 200 else None
    err_div = np.nan
    if Ef is not None:
        yy = np.fft.fft(Ef) / m
        rest = f.copy()
        rest[: 2 * m] -= b * np.concatenate([yy, yy])
        # divide by z^m - 1/2
        q = np.zeros(n, complex)
        rem = rest.copy()
        for d in range(N - 1, m - 1, -1):
            q[d - m] = rem[d]
            rem[d - m] += 0.5 * rem[d]
            rem[d] = 0
        err_div = np.abs(rem).max() / np.abs(f).max()
    c2 = max(1.0, 2 * (1 + nS)) * (nS + 1.5)
    return err, err_v, err_ker, err_inv, nPsi, nU, nUinv, c, err_h, err_S, err_div, nS, c2


print("%6s %6s | %8s %8s %8s %8s | %6s %6s %6s %8s | %8s %8s %8s | %6s %6s" % (
    "n", "m", "Psi'Psi", "v2+v2", "kernel", "Uinv", "|Psi|", "|U|", "|U-1|", "const", "h+h", "S", "div", "|S|", "const2"))
for n, m in [(1, 1), (2, 1), (2, 2), (3, 2), (5, 5), (17, 3), (64, 64), (100, 37), (1000, 10), (1000, 1000), (5000, 200), (20000, 5000), (3000, 1)]:
    t = test(n, m)
    print("%6d %6d | %8.1e %8.1e %8.1e %8.1e | %6.2f %6.2f %6.2f %8.1f | %8.1e %8.1e %8.1e | %6.2f %6.1f" % ((n, m) + t))
