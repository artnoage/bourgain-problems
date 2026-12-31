#!/usr/bin/env python3
"""Lemma 34.4: minimise I_i(gamma) over curves of length L_1 which start (iota=+1) or end (iota=-1) at g+xi.
Curves are polygons with unit tangents T_k (k=1..M) as unknowns: gamma' = T/|T|. We use the LOWER bound of (34.7) for G_i,
   G = u sum (1-cos e_j) + w sum (1-cos A_j)(1-cos B_j)     (U_j = u, W_j = w),
which is the smallest G allowed by (A1).  I = int (1-cos phi) + G ds.
Printed: minima of the quotients  I/(sqrt(u)|e|^2)   [claim >= 1/40]
                                  I K^4/(sqrt(w)|y|^4)  if |y| >= 2K|e|  [claim >= c1 = 1.5e-9]
"""
import numpy as np, sys
from scipy.optimize import minimize
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
ntest = int(sys.argv[2]) if len(sys.argv) > 2 else 40
rng = np.random.default_rng(seed)

def forms(m):
    n = 2 * m + 3
    D = lambda j: np.eye(n)[j]
    Y = lambda j: np.eye(n)[m + 1 + j]
    E = np.array([D(j) - 2 * D(j + 1) for j in range(m)] + [Y(m + 1)])
    A = np.array([Y(j + 1) - Y(j) for j in range(m + 1)])
    B = np.array([Y(j + 1) + Y(j) - D(j) for j in range(m + 1)])
    return n, E, A, B

def vdir(i, m):
    th = [i / 2**m]
    for j in range(m + 1): th.append(min(th[-1], 2.0**-j - th[-1]))
    return np.concatenate([2.0**-np.arange(m + 1), th])

def xi_from(e, y, m):
    n = 2 * m + 3
    X = np.zeros(n)
    for j in range(1, m + 1): X[j] = (X[j - 1] - e[j - 1]) / 2
    X[m + 1:2 * m + 2] = y; X[2 * m + 2] = e[m]
    return X

def functional(T, xi, nh, iota, u, w, E, A, B, h, M):
    n = len(xi)
    T = T.reshape(M, n); nr = np.linalg.norm(T, axis=1, keepdims=True); t = T / nr
    X = xi + h * (np.cumsum(t, axis=0) - 0.5 * t)          # midpoints
    c = iota * (t @ nh)
    pe = X @ E.T; pa = X @ A.T; pb = X @ B.T
    ca, cb = 1 - np.cos(pa), 1 - np.cos(pb)
    I = h * np.sum((1 - c) + u * np.sum(1 - np.cos(pe), axis=1) + w * np.sum(ca * cb, axis=1))
    gX = h * (u * np.sin(pe) @ E + w * (np.sin(pa) * cb) @ A + w * (ca * np.sin(pb)) @ B)   # dI/dX_k
    # X_k = xi + h (sum_{l<k} t_l + t_k/2)
    S = np.cumsum(gX[::-1], axis=0)[::-1]                    # sum_{l>=k}
    gt = h * (S - 0.5 * gX) - h * iota * nh
    gT = (gt - np.sum(gt * t, axis=1, keepdims=True) * t) / nr
    return I, gT.ravel()

best = {}
def upd(key, val, info):
    if key not in best or val < best[key][0]: best[key] = (val, info)

for trial in range(ntest):
    m = int(rng.integers(1, 4)); K = m + 2; n, E, A, B = forms(m)
    i = int(rng.integers(0, 2**(m - 1) + 1)); v = vdir(i, m); nh = v / np.linalg.norm(v)
    L1 = float(rng.choice([1.0, 5.0, 20.0, 100.0])); w = 1 / L1**2
    re = 1 / (20 * K); u = w / re**4; Le = 1 / np.sqrt(u)
    iota = int(rng.choice([1, -1]))
    mode = rng.random()
    if mode < 0.5:      # test (b): small e
        r = float(rng.choice([0.1, 0.05, 0.02])); y = rng.uniform(-1, 1, m + 1)
        if rng.random() < .5:      # structured: y close to a branch of the network at z=0:  y_j = +- y_{j+1}
            y = np.array([rng.choice([-1, 1]) for _ in range(m + 1)]) * np.linspace(1, rng.random(), m + 1)
        y *= r / np.max(np.abs(y)); e = rng.uniform(-1, 1, m + 1); e *= rng.random() * r / (2 * K) / np.max(np.abs(e)); e = np.clip(e, -re, re)
    else:
        e = rng.uniform(-1, 1, m + 1); e *= re * rng.choice([1, 0.3, 0.1]) / np.max(np.abs(e)); y = rng.uniform(-.1, .1, m + 1) * rng.random()
    xi = xi_from(e, y, m)
    # mesh: resolve both L_e and L_1 -> graded mesh by varying h
    M = 240
    edges = np.concatenate([np.linspace(0, min(6 * Le, L1), 121), min(6 * Le, L1) + (L1 - min(6 * Le, L1)) * np.linspace(0, 1, 121)[1:]])
    h = np.diff(edges)[:, None]
    def fun(T, h=h):
        n_ = len(xi); TT = T.reshape(M, n_); nr = np.linalg.norm(TT, axis=1, keepdims=True); t = TT / nr
        X = xi + np.cumsum(h * t, axis=0) - 0.5 * h * t
        c = iota * (t @ nh)[:, None]
        pe = X @ E.T; pa = X @ A.T; pb = X @ B.T
        ca, cb = 1 - np.cos(pa), 1 - np.cos(pb)
        dens = (1 - c) + u * np.sum(1 - np.cos(pe), axis=1, keepdims=True) + w * np.sum(ca * cb, axis=1, keepdims=True)
        I = float(np.sum(h * dens))
        gX = h * (u * np.sin(pe) @ E + w * (np.sin(pa) * cb) @ A + w * (ca * np.sin(pb)) @ B)
        S = np.cumsum(gX[::-1], axis=0)[::-1]
        gt = h * (S - 0.5 * gX) - h * iota * nh
        gT = (gt - np.sum(gt * t, axis=1, keepdims=True) * t) / nr
        sc = np.sqrt(w)
        return I / sc, (gT / sc).ravel()
    res = None
    for start in range(3):
        T0 = np.tile(iota * nh, (M, 1)) + (0 if start == 0 else 0.05 * start) * rng.normal(size=(M, n)) / np.sqrt(M)
        rr = minimize(fun, T0.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=600, maxfun=1000))
        if res is None or rr.fun < res.fun: res = rr
    I = res.fun * np.sqrt(w)
    es, ys = np.max(np.abs(e)), np.max(np.abs(y))
    if es > 0: upd(("a", m), I / (np.sqrt(u) * es**2), (i, L1, iota, round(es / re, 3), round(ys, 3)))
    if ys >= 2 * K * es: upd(("b", m), I * K**4 / (np.sqrt(w) * ys**4), (i, L1, iota, round(es / re, 4), round(ys, 3)))
for k in sorted(best): print(k, "min quotient = %.4g" % best[k][0], " at (i,L1,iota,|e|/r_e,|y|) =", best[k][1])
