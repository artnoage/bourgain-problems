"""Floating point evidence for Theorem 1.1 (the quoted Spectral Property, d=2), sector by sector.
Minimise  [int |grad e|^2 + W e^2] / [int |grad e|^2 + int e^2 exp(-|y|)]  under the conditions (1.6).
Spectral elements on [0,Rm]; for r>Rm the potential is negligible, the optimal continuation is r^{-m}
(constant for m=0), which gives the boundary term m u(Rm)^2 in both forms."""
import numpy as np
from numpy.polynomial import legendre as LG
from scipy.linalg import eigh
from scipy.interpolate import BarycentricInterpolator
from rad import Grid, default_breaks, ground_state

G = Grid(default_breaks(24.0, 1.0), 16)
Q = ground_state(G)[0]
r = G.r
Qp = G.Dm @ Q                       # Q'
rQp = r * Qp
Q1 = Q + rQp
Q2 = Q1 + r * (G.Dm @ Q1)


def lobatto(p):
    c = np.zeros(p + 1); c[p] = 1
    x = np.concatenate([[-1.0], np.sort(LG.legroots(LG.legder(c)).real), [1.0]])
    return x


p = 14
xl = lobatto(p)
xg, wg = LG.leggauss(16)            # same nodes as in Grid
Bm = np.zeros((16, p + 1)); Dm = np.zeros((16, p + 1))
for j in range(p + 1):
    e = np.zeros(p + 1); e[j] = 1
    b = LG.legfit(xl, e, p)
    Bm[:, j] = LG.legval(xg, b)
    Dm[:, j] = LG.legval(xg, LG.legder(b))

ne = G.np
nd = ne * p + 1


def assemble(m, W):
    A = np.zeros((nd, nd)); B = np.zeros((nd, nd))
    for e in range(ne):
        idx = np.arange(e * p, e * p + p + 1)
        s = slice(e * 16, (e + 1) * 16)
        rr = r[s]; ww = G.w[s]; h = G.h[e]
        D = Dm / h
        K = D.T @ ((ww * rr)[:, None] * D) + m * m * Bm.T @ ((ww / rr)[:, None] * Bm)
        A[np.ix_(idx, idx)] += K + Bm.T @ ((ww * rr * W[s])[:, None] * Bm)
        B[np.ix_(idx, idx)] += K + Bm.T @ ((ww * rr * np.exp(-rr))[:, None] * Bm)
    A[-1, -1] += m; B[-1, -1] += m
    return A, B


def vec(f):
    v = np.zeros(nd)
    for e in range(ne):
        idx = np.arange(e * p, e * p + p + 1)
        s = slice(e * 16, (e + 1) * 16)
        v[idx] += Bm.T @ (G.w[s] * r[s] * f[s])
    return v


def minquot(m, W, cons):
    A, B = assemble(m, W)
    if m > 0:
        A = A[1:, 1:]; B = B[1:, 1:]
    lam0 = eigh(A, B, eigvals_only=True)
    if cons:
        C = np.array([vec(c)[(1 if m > 0 else 0):] for c in cons]).T
        q, _ = np.linalg.qr(C, mode='complete')
        Z = q[:, C.shape[1]:]
        lam = eigh(Z.T @ A @ Z, Z.T @ B @ Z, eigvals_only=True)
    else:
        lam = lam0
    return lam0[:3], lam[:3]


W1 = 3 * Q * rQp; W2 = Q * rQp
print('q_1 = %.8f, (Q,Q_2) = %.8f, (Q,Q_1)=%.1e' % (2 * np.pi * np.sum(G.w * r * Q1 ** 2), 2 * np.pi * np.sum(G.w * r * Q * Q2), 2 * np.pi * np.sum(G.w * r * Q * Q1)))
for name, W, c0, c1 in (('L_1', W1, [Q, Q1], [r * Q]), ('L_2', W2, [Q1, Q2], [Qp])):
    for m in range(0, 7):
        cons = c0 if m == 0 else (c1 if m == 1 else [])
        a, b = minquot(m, W, cons)
        print('%s m=%d: quotient eigenvalues without conditions %s | with conditions (1.6): %s' % (name, m, np.round(a, 5), np.round(b, 5)))
