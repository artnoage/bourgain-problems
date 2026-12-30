#!/usr/bin/env python3
"""Alternating maximisation of Pi(y)/M(y).
Step 1: f = extremal map for y (SOCP).  Step 2: for this f minimise the quadrature value of M(y) subject to <f,y>=1 (one LP).
The ratio (with the quadrature value of M) is nondecreasing.  At the end M is re-evaluated with a finer quadrature."""
import numpy as np, sys, time, scipy.sparse as sp
from scipy.optimize import linprog
from hh import *

def lp_minM(M, f, dirs, wts):
    """min_y sum_j wts_j ||y dirs_j||  s.t. <f,y>=1;  y = (y_1..y_n) signed measures of mass 0"""
    n = f.shape[1]; q = len(dirs); ne = M.ne; nv = M.nv
    DT = M.D.T.tocsr()[1:]                     # drop the base vertex (mass 0 is automatic: y0 = -sum)
    nvr = nv-1
    f0 = f-f[0]
    # variables: y (nvr*n), then x_j^+, x_j^- (ne each)
    blocks_y = sp.vstack([sp.hstack([d[i]*sp.identity(nvr) for i in range(n)]) for d in dirs])
    X = sp.block_diag([sp.hstack([DT, -DT])]*q)
    A = sp.vstack([sp.hstack([-blocks_y, X]), sp.hstack([sp.csr_matrix(f0[1:].T.reshape(1, -1)), sp.csr_matrix((1, 2*ne*q))])]).tocsc()
    b = np.zeros(A.shape[0]); b[-1] = 1
    c = np.concatenate([np.zeros(nvr*n)]+[w*np.concatenate([M.len, M.len]) for w in wts])
    bd = np.zeros((len(c), 2)); bd[:, 1] = np.inf; bd[:nvr*n, 0] = -np.inf
    res = linprog(c, A_eq=A, b_eq=b, bounds=bd, method='highs-ipm', options=dict(time_limit=1500))
    assert res.status == 0, res.message
    Yr = res.x[:nvr*n].reshape(n, nvr).T
    Y = np.vstack([-Yr.sum(0), Yr])
    return res.fun, Y

def dirs_for(n, q, rng):
    if n == 2:
        th = (np.arange(q)+rng.random())*np.pi/q; return np.stack([np.cos(th), np.sin(th)], 1)
    if n == 3:
        i = np.arange(q)+.5; zc = 1-i/q; ph = np.pi*(1+5**.5)*i; rr = np.sqrt(1-zc**2); return np.stack([rr*np.cos(ph), rr*np.sin(ph), zc], 1)
    g = rng.normal(size=(q, n)); return g/np.linalg.norm(g, axis=1)[:, None]

if __name__ == '__main__':
    k1, n, q, sub, iters, seed = [int(x) for x in sys.argv[1:7]]
    base = float(sys.argv[7]) if len(sys.argv) > 7 else 2.
    rng = np.random.default_rng(seed)
    r = [base**-(k) for k in range(1, k1+1)]
    Nt = int(round(sub/r[-1]))
    M = Model(binary(k1), r, 1., Nt)
    Y = rng.normal(size=(M.nv, n)); Y -= Y.mean(0)
    if seed % 2 == 1:   # smooth start
        t = np.arange(Nt+1)/Nt
        for i in range(n):
            for c in range(M.m): Y[np.arange(Nt+1)*M.m+c, i] = sum(rng.normal()*np.cos(np.pi*p*t+rng.uniform(0, 6)) for p in range(1, 2+Nt//2))
        Y -= Y.mean(0)
    hist = []
    t0 = time.time(); last = 0
    for it in range(iters):
        P, f = M.Pi(Y)
        dirs = dirs_for(n, q, rng); w = np.full(q, E_abs_gauss(n)/q)
        val, Y = lp_minM(M, f, dirs, w)
        hist.append(1/val)
        if it > 2 and abs(hist[-1]-last) < 2e-4: break
        last = hist[-1]
    P, f = M.Pi(Y)
    if n <= 3: m, _, _ = M_quad(M, Y, nq=200 if n == 2 else 400)
    else: m, _, _ = M_quad(M, Y, nq=600, rng=np.random.default_rng(12345))
    print("k1=%d n=%d base=%g Nt=%d seed=%d: quadrature ratios %s ; final Pi/M (fine quadrature) = %.4f   [%.0fs]" % (k1, n, base, Nt, seed, " ".join("%.4f" % x for x in hist), P/m, time.time()-t0), flush=True)
    np.savez("rm_k%d_n%d_b%g_N%d_s%d.npz" % (k1, n, base, Nt, seed), Y=Y, f=f, ratio=P/m)
