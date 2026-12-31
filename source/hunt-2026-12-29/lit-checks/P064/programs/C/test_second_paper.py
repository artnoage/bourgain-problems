"""Test C: identities and small cases for hexagon:2612.12200v1.
C1 adjoint identity (2.2)                C2 norm identity below (3.2)
C3 exact identity (5.2)                  C4 decay in Lemma 2.2 on Z/p for P=n^2, Q=2n (equal degrees after adding)
C5 four-variation chaining exponent is elementary and is not tested.
"""
import numpy as np
from numpy.fft import fft, ifft
rng = np.random.default_rng(12200)
cr = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)

def smoothstep(x):
    x = np.clip(x, 0, 1)
    a = np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0.0)
    b = np.where(x < 1, np.exp(-1 / np.maximum(1 - x, 1e-300)), 0.0)
    return a / (a + b)
eta = lambda u: smoothstep((0.5 - np.abs(u)) / 0.25)     # 1 on [-1/4,1/4], 0 off (-1/2,1/2)

def C1():
    P = lambda n: n ** 3 - 2 * n
    Q = lambda n: 3 * n * n + n
    M, N = 4001, 12
    f, g, h = (np.zeros(M, complex) for _ in range(3))
    f[1500:2500] = cr(1000); g[1500:2500] = cr(1000); h[1500:2500] = cr(1000)
    x = np.arange(M)
    A = sum(f[(x + P(n)) % M] * g[(x + P(n) + Q(n)) % M] for n in range(1, N + 1)) / N
    C = sum(g[(x + Q(n)) % M] * h[(x - P(n)) % M] for n in range(1, N + 1)) / N
    print('C1 adjoint identity, relative error', abs((A * h).sum() - (f * C).sum()) / abs((A * h).sum()))

def C2():
    """x in Z/M (M multiple of 6), centres {0,1/2,1/3,2/3}, C=Z/6, W=64: nonzero 4-fold sums are >=1/6 > 2/W."""
    M, W = 6 * 512, 64
    f = cr(M)
    k = np.fft.fftfreq(M)
    cen = [(0, 1), (1, 2), (1, 3), (2, 3)]
    x = np.arange(M)
    low = lambda u: ifft(fft(u) * eta(W * k))
    F = np.zeros((M, 6), complex)
    Pf = np.zeros(M, complex)
    for a, q in cen:
        fg = low(np.exp(-2j * np.pi * a * x / q) * f)
        F += fg[:, None] * np.exp(2j * np.pi * a * np.arange(6) / q)[None, :]
        Pf += fg * np.exp(2j * np.pi * a * x / q)
    lhs = (np.abs(F) ** 4).mean(axis=1).sum()
    rhs = (np.abs(Pf) ** 4).sum()
    print('C2 ||F||_4^4 / ||P f||_4^4 - 1 =', lhs / rhs - 1)
    W = 8                                           # separation violated: 2/W = 1/4 > 1/6
    low = lambda u: ifft(fft(u) * eta(W * k))
    F[:] = 0; Pf[:] = 0
    for a, q in cen:
        fg = low(np.exp(-2j * np.pi * a * x / q) * f)
        F += fg[:, None] * np.exp(2j * np.pi * a * np.arange(6) / q)[None, :]
        Pf += fg * np.exp(2j * np.pi * a * x / q)
    print('C2 control with W=8 (hypothesis violated):', (np.abs(F) ** 4).mean(axis=1).sum() / (np.abs(Pf) ** 4).sum() - 1)

def C3():
    """T_k B(F,P_{dk}G) = T_k (B(F,G) - sum_{-1<=m<dk} B(Delta'_m F, Delta_m G)), D=2, d=1, x in Z/M, y in Z/6."""
    M, L, D, d = 1 << 12, 6, 2, 1
    k = np.fft.fftfreq(M)
    P = lambda u: u * u
    Q = lambda u: 3 * u + 1
    F, G = cr(M, L), cr(M, L)
    mult = lambda U, s: ifft(fft(U, axis=0) * s[:, None], axis=0)
    y = np.arange(L)
    B = lambda U, V: sum(U[:, (y + P(u)) % L] * V[:, (y + P(u) + Q(u)) % L] for u in range(L)) / L
    p = lambda m: eta(2.0 ** m * k) if m >= 0 else np.ones(M)
    for kk in (4, 5):
        phi = eta(2.0 ** (D * kk) * k) * np.exp(2j * np.pi * 0.7 * 2.0 ** (D * kk) * k)
        lhs = mult(B(F, mult(G, p(d * kk))), phi)
        V = B(F, G) - B(mult(F, 1 - p(4)), mult(G, 1 - p(0)))
        for m in range(0, d * kk):
            V = V - B(mult(F, p(m - 2) - p(m + 4)), mult(G, p(m) - p(m + 1)))
        rhs = mult(V, phi)
        print('C3 k=%d relative error of (5.2): %.2e' % (kk, np.abs(lhs - rhs).max() / np.abs(lhs).max()))

def C4():
    """max of |E_{y,u} U(y+u^2) V(y+u^2+2u) h(y)| / (||U||_4 ||V||_4 ||h||_2), mean of V zero, alternating maximisation."""
    for p in (5, 7, 11, 13, 17, 23, 31, 41, 53, 67, 83, 101):
        y = np.arange(p)
        idxU = np.array([(y + u * u) % p for u in range(p)])
        idxV = np.array([(y + u * u + 2 * u) % p for u in range(p)])
        best = 0
        for trial in range(12):
            U, V = cr(p), cr(p)
            V -= V.mean()
            for it in range(150):
                h = (U[idxU] * V[idxV]).mean(axis=0).conj()
                h /= np.sqrt((abs(h) ** 2).mean())
                w = np.zeros(p, complex)            # gradient in U
                np.add.at(w, idxU, V[idxV] * h[None, :]); w /= p
                U = np.conj(w) * np.abs(w) ** (4 / 3 - 2 + 1e-9)
                U /= (np.abs(U) ** 4).mean() ** 0.25
                w = np.zeros(p, complex)
                np.add.at(w, idxV, U[idxU] * h[None, :]); w /= p
                w -= w.mean()
                V = np.conj(w) * (np.abs(w) + 1e-12) ** (4 / 3 - 2)
                V -= V.mean()
                V /= (np.abs(V) ** 4).mean() ** 0.25
            val = np.sqrt((np.abs((U[idxU] * V[idxV]).mean(axis=0)) ** 2).mean())
            best = max(best, val)
        print('C4 p=%3d  norm (lower bound) %.4f   times p^(1/4): %.3f   times p^(1/2): %.3f' % (p, best, best * p ** .25, best * p ** .5), flush=True)

if __name__ == '__main__':
    C1(); C2(); C3(); C4()
