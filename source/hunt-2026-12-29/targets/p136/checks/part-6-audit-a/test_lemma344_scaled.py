#!/usr/bin/env python3
"""Lemma 34.4 in scaled variables s = L_1 t (limit of small slopes, exact as sqrt(w) -> 0):
   eta = I/sqrt(w) = int_0^1 [ |psi'|^2/2 + R sum(1-cos e_j) + sum (1-cos A_j)(1-cos B_j) ] dt ,  psi' _|_ n_i, psi(0)=0,
   phases at  xi + psi(t) + iota t L n_i  (L = L_1 as a free parameter: slow, moderate and fast phases), R = u/w = r_e^-4 .
Minimise over psi.  (a): eta >= sqrt(R)|e|^2/40 ;  (b): eta >= c_1 K^-4 |y|^4  if |y| >= 2K|e| ; also the quantities of (34.11)."""
import numpy as np, sys
from scipy.optimize import minimize
from test_lemma344_forms import forms, vdir, xi_from
seed = int(sys.argv[1]); ntest = int(sys.argv[2])
rng = np.random.default_rng(seed)
best = {}
def upd(key, val, info):
    if key not in best or val < best[key][0]: best[key] = (val, info)
for trial in range(ntest):
    m = int(rng.integers(1, 4)) if rng.random() < .8 else 6
    K = m + 2; n, E, A, B = forms(m)
    i = int(rng.integers(0, 2**(m - 1) + 1)); v = vdir(i, m); nh = v / np.linalg.norm(v)
    L = float(rng.choice([0, 0.3, 1, 3, 10, 40])); iota = int(rng.choice([1, -1]))
    re = 1 / (20 * K); R = re**-4
    if rng.random() < 0.7:
        r = float(rng.choice([0.1, 0.05, 0.02])); y = rng.uniform(-1, 1, m + 1)
        k = rng.random()
        if k < .3: y = np.array([rng.choice([-1, 1]) for _ in range(m + 1)]) * np.linspace(1, rng.random(), m + 1)
        elif k < .6: y = np.linspace(1, 0.2 * rng.random(), m + 1)
        y *= r / np.max(np.abs(y)); e = rng.uniform(-1, 1, m + 1) * rng.choice([0, 1]); e *= rng.random() * min(r / (2 * K), re) / max(np.max(np.abs(e)), 1e-300)
    else:
        e = rng.uniform(-1, 1, m + 1); e *= re * rng.choice([1, .3]) / np.max(np.abs(e)); y = rng.uniform(-.1, .1, m + 1) * rng.choice([0, 1])
    xi = xi_from(e, y, m)
    le = re**2                                        # L_e/L_1
    edges = np.concatenate([np.linspace(0, 8 * le, 61), 8 * le + (1 - 8 * le) * np.linspace(0, 1, 241)[1:]])
    h = np.diff(edges)[:, None]; tm = 0.5 * (edges[1:] + edges[:-1])[:, None]; M = len(h)
    drift = xi + iota * L * tm * nh
    Pi = np.eye(n) - np.outer(nh, nh)
    sh = np.sqrt(h)
    def fun(U):                                       # U = sqrt(h) psi'
        U = U.reshape(M, n) @ Pi
        dps = U / sh
        X = drift + np.cumsum(h * dps, axis=0) - 0.5 * h * dps
        pe, pa, pb = X @ E.T, X @ A.T, X @ B.T
        ca, cb = 1 - np.cos(pa), 1 - np.cos(pb)
        val = 0.5 * np.sum(U * U) + np.sum(h * (R * np.sum(1 - np.cos(pe), axis=1, keepdims=True) + np.sum(ca * cb, axis=1, keepdims=True)))
        gX = h * (R * np.sin(pe) @ E + (np.sin(pa) * cb) @ A + (ca * np.sin(pb)) @ B)
        S = np.cumsum(gX[::-1], axis=0)[::-1]
        g = U + sh * (S - 0.5 * gX)
        return val, (g @ Pi).ravel()
    res = None
    for start in range(3):
        U0 = (0 if start == 0 else 0.3 * start) * rng.normal(size=(M, n)) * sh * np.max(np.abs(xi))
        rr = minimize(fun, U0.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=3000, maxfun=4000, ftol=1e-15, gtol=1e-12))
        if res is None or rr.fun < res.fun: res = rr
    eta = res.fun; es, ys = np.max(np.abs(e)), np.max(np.abs(y))
    if es > 1e-12: upd(("a", m), eta / (np.sqrt(R) * es**2), (i, L, iota, round(es / re, 3), round(ys, 3)))
    if ys >= 2 * K * es and ys > 0:
        upd(("b", m), eta / ys**4, (i, L, iota, round(es / re, 4), round(ys, 3)))
        # (34.11): min(|a|,|b|) <= 80 eta^(1/4)
        a, b = A @ xi, B @ xi
        upd(("34.11", m), eta**0.25 / max(1e-300, np.max(np.minimum(np.abs(a), np.abs(b)))), (i, L, iota))
for k in sorted(best): print(k, "min quotient = %.4g" % best[k][0], best[k][1])
