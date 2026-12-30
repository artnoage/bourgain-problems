"""Test of Lemma 3.2 and Proposition 3.3 for the true operator, N=4 (Section 3 uses only that N is even), sectors m=0 and m=1,
hat g = k^(N-1+d) exp(-k^2) e^{im theta}.  All k-integrals on the ray k = x exp(-i pi/6), where M_-(k) is analytic."""
import sys
import numpy as np
from scipy.special import jv, hankel2, h2vp, iv, kv
from numpy.polynomial import legendre as LG
from lin import Lin

N = 4
L = Lin(Rmax=22.0, p=16, hmax=1.0)
r, w, n, g_ = L.r, L.w, L.n, L.g


def gl_panels(breaks, p):
    x, wt = LG.leggauss(p)
    a = np.asarray(breaks[:-1]); b = np.asarray(breaks[1:]); h = (b - a) / 2
    return (a[:, None] + h[:, None] * (x + 1)).ravel(), (h[:, None] * wt).ravel()


phi = np.pi / 6
rot = np.exp(-1j * phi)
xb = [0.0] + list(2.0 ** np.arange(-22, 0.0, 1.0)) + [1.0, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 7, 8.5]
xq, xw = gl_panels(xb, 12)
kq = xq * rot
kw = xw * rot


def R0m(k, m):
    return -0.5j * np.pi * g_.kernel(jv(m, k * r), hankel2(m, k * r))


def yuk(k, m):
    mu = np.sqrt(2 + k * k)
    return g_.kernel(iv(m, mu * r), kv(m, mu * r))


def solve(m, d):
    Id = np.eye(2 * n)
    Y = []; A1 = []; F = []
    for k in kq:
        ghat = k ** (N - 1 + d) * np.exp(-k ** 2)
        J = jv(m, k * r)
        Dm = Id + L.block(R0m(k, m), yuk(k, m))
        psi = np.linalg.solve(Dm, np.concatenate([J, np.zeros(n)]).astype(complex))
        Ups = psi * ghat / (2 * np.pi)
        f = L.V(Ups)
        Y.append(Ups); F.append(f)
        A1.append(np.sum(w * r * J * f[:n]))
    return np.array(Y), np.array(A1), np.array(F)


def main(m, d):
    Y, A1, F = solve(m, d)
    rho = np.exp(-np.sqrt(1 + r ** 2) / 8)
    nE = lambda u: np.sqrt(2 * np.pi * np.sum(w * r * rho ** 2 * (np.abs(u[:n]) ** 2 + np.abs(u[n:]) ** 2)))
    print('=== sector m=%d, N=%d, hat g = k^%.1f exp(-k^2) ; kappa = %.1f' % (m, N, N - 1 + d, (N + 1) / 2))
    print('  s        |h(s)|_E      s^kappa |h|_E    local exponent')
    old = None
    for s in 10.0 ** np.arange(0, 7.1, 1.0):
        h = np.sum((np.exp(-1j * s * kq ** 2) * kq * kw)[:, None] * Y, axis=0)
        v = nE(h)
        ex = '' if old is None else '%.3f' % (np.log(v / old[1]) / np.log(s / old[0]))
        print('  %7.0e  %.4e   %.4e   %s' % (s, v, s ** ((N + 1) / 2) * v, ex))
        old = (s, v)
    # incoming wave varpi for r > Rmax-independent region: outside supp V  X_1 = +(pi i/2) int e^{-i tau k^2} H^(2)_m(kr) A1(k) k dk
    print('  tau      tau^b | |y|^{N-b} D^b varpi |_{L^2(|y|>sqrt tau)},  b=0..N ;   | |y|^N varpi |_{L^2(|y|>18)}')
    for tau in (400.0, 4e3, 4e4, 4e5, 4e6):
        R1 = np.sqrt(tau)
        # r-grid: from sqrt(tau) to 1e5 sqrt(tau), logarithmic panels
        lb = np.log(R1) + np.arange(0, 12.01, 0.5)
        lr, lw = gl_panels(lb, 8)
        ro = np.exp(lr)
        res = []
        tot = None
        der = []
        for b in range(0, N + 1):
            # b-th radial derivative of H^(2)_m(k r)
            K = np.array([h2vp(m, k * ro, b) * k ** b for k in kq]) if b > 0 else np.array([hankel2(m, k * ro) for k in kq])
            X = 0.5j * np.pi * np.sum((np.exp(-1j * tau * kq ** 2) * kq * kw * A1)[:, None] * K, axis=0)
            der.append(X)
        for b in range(0, N + 1):
            # |nabla^b| of f(r)e^{im th} is comparable to sum_j r^{-(b-j)} |f^(j)|
            val = sum(np.abs(der[j]) * ro ** (-(b - j)) for j in range(0, b + 1)) if b > 0 else np.abs(der[0])
            nr = np.sqrt(2 * np.pi * np.sum(lw * ro ** 2 * (ro ** (N - b) * val) ** 2))
            res.append(tau ** b * nr)
        lb = np.log(18.0) + np.arange(0, np.log(R1 / 18.0) + 12.01, 0.5)
        lr, lw = gl_panels(lb, 8)
        ro = np.exp(lr)
        K = np.array([hankel2(m, k * ro) for k in kq])
        X = 0.5j * np.pi * np.sum((np.exp(-1j * tau * kq ** 2) * kq * kw * A1)[:, None] * K, axis=0)
        full = np.sqrt(2 * np.pi * np.sum(lw * ro ** 2 * (ro ** N * np.abs(X)) ** 2))
        print('  %7.0e ' % tau, ' '.join('%.3e' % x for x in res), '   %.3e' % full)


for m in (0, 1):
    for d in (0.5, 0.1):
        main(m, d)
main(1, 0.0)
