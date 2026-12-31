#!/usr/bin/env python3
"""End-to-end experiment (not a proof): H = |P|^2/2 - V(X), U_j = u, W_j = w constant, energy 1/2.
Jacobi length int sqrt(1+2V)|dX|.  Unknown: transversal coordinates at the heights z_k = k h.
Start from the broken line through g_0,...,g_{N+1}; Newton with banded Cholesky (a successful Cholesky
factorisation of the Hessian at the end = strict local minimum of the discrete functional).
Output: corner displacements xi_i = X(z(g_i)) - g_i, deviation max |P - P_i|, energy check, drift of P."""
import numpy as np, sys, time
from scipy.linalg import cholesky_banded, cho_solve_banded
m = int(sys.argv[1]); u = float(sys.argv[2]); w = float(sys.argv[3]); h0 = float(sys.argv[4])
i_a = int(sys.argv[5]) if len(sys.argv) > 5 else 0
i_b = int(sys.argv[6]) if len(sys.argv) > 6 else 2**(m - 1)
n = 2 * m + 3; D = n - 1
Yc = lambda j: m + 1 + j
E = np.zeros((m + 1, n)); A = np.zeros((m + 1, n)); B = np.zeros((m + 1, n))
for j in range(m): E[j, j] = 1; E[j, j + 1] = -2
E[m, Yc(m + 1)] = 1
for j in range(m + 1):
    A[j, Yc(j + 1)] = 1; A[j, Yc(j)] = -1
    B[j, Yc(j + 1)] = 1; B[j, Yc(j)] = 1; B[j, j] = -1
def vdir(i):
    th = [i / 2**m]
    for j in range(m + 1): th.append(min(th[-1], 2.0**-j - th[-1]))
    return np.concatenate([2.0**-np.arange(m + 1), th])
I = list(range(i_a, i_b + 1)); Lz = 2 * np.pi * 2**m
Mseg = int(np.ceil(Lz / h0)); h = Lz / Mseg
G = [np.zeros(n)]
for i in I: G.append(G[-1] + Lz * vdir(i))
X = np.concatenate([G[k] + np.arange(Mseg)[:, None] * h * vdir(i) for k, i in enumerate(I)] + [G[-1][None]])
NP = len(X); nfree = NP - 2
print(f"m={m} n={n} segments={len(I)} points={NP} unknowns={nfree*D} h={h:.4f}", flush=True)
def value(X):
    Mi = 0.5 * (X[1:] + X[:-1]); De = X[1:] - X[:-1]; L = np.linalg.norm(De, axis=1)
    pe, pa, pb = Mi @ E.T, Mi @ A.T, Mi @ B.T
    V = u * np.sum(1 - np.cos(pe), 1) + w * np.sum((1 - np.cos(pa)) * (1 - np.cos(pb)), 1)
    F = np.sqrt(1 + 2 * V)
    return np.sum(F * L - L0), V, F, De, L, pe, pa, pb
L0 = 0.0
_, _, _, _, Lini, *_ = value(X); L0 = Lini.copy()
def grad_hess(X, hess=True):
    S, V, F, De, L, pe, pa, pb = value(X)
    ca, cb, sa, sb = 1 - np.cos(pa), 1 - np.cos(pb), np.sin(pa), np.sin(pb)
    dV = u * np.sin(pe) @ E + w * (sa * cb) @ A + w * (ca * sb) @ B
    dF = dV / F[:, None]
    T = De / L[:, None]
    fM = (dF * L[:, None])[:, 1:]; fD = (F[:, None] * T)[:, 1:]
    g = np.zeros((NP, D)); g[:-1] += 0.5 * fM - fD; g[1:] += 0.5 * fM + fD
    if not hess: return S, g[1:-1]
    E1, A1, B1 = E[:, 1:], A[:, 1:], B[:, 1:]
    d2V = np.einsum('ka,ai,aj->kij', u * np.cos(pe), E1, E1, optimize=True) \
        + w * np.einsum('ka,ai,aj->kij', np.cos(pa) * cb, A1, A1, optimize=True) \
        + w * np.einsum('ka,ai,aj->kij', ca * np.cos(pb), B1, B1, optimize=True)
    c = w * np.einsum('ka,ai,aj->kij', sa * sb, A1, B1, optimize=True); d2V += c + np.swapaxes(c, 1, 2)
    dV1 = dV[:, 1:]; T1 = T[:, 1:]
    fMM = (d2V / F[:, None, None] - np.einsum('ki,kj->kij', dV1, dV1) / (F**3)[:, None, None]) * L[:, None, None]
    fMD = np.einsum('ki,kj->kij', dF[:, 1:], T1)
    fDD = (F / L)[:, None, None] * (np.eye(D)[None] - np.einsum('ki,kj->kij', T1, T1))
    sy = 0.5 * (fMD + np.swapaxes(fMD, 1, 2))
    Haa = 0.25 * fMM - sy + fDD; Hbb = 0.25 * fMM + sy + fDD
    Hab = 0.25 * fMM + 0.5 * fMD - 0.5 * np.swapaxes(fMD, 1, 2) - fDD        # d/db d/da : rows a, cols b
    diag = np.zeros((NP, D, D)); diag[:-1] += Haa; diag[1:] += Hbb
    return S, g[1:-1], diag[1:-1], Hab[1:-1]
def banded(diag, off, lam):
    # lower banded storage, bandwidth 2D-1
    N = nfree * D; ab = np.zeros((2 * D, N), order='F')
    for c in range(D):
        for r in range(c, D): ab[r - c, c::D] = diag[:, r, c]
        for r in range(D): ab[D + r - c, c::D][:nfree - 1] = off[:, c, r]
    ab[0] += lam
    return ab
lam = 1e-3; t0 = time.time(); S = value(X)[0]
for it in range(400):
    S, g, dg, of = grad_hess(X)
    gn = np.max(np.abs(g))
    if it % 5 == 0 or gn < 1e-10: print(f"it {it} S-S0={S:.10f} |g|={gn:.3e} lam={lam:.1e} t={time.time()-t0:.0f}", flush=True)
    if gn < 1e-10: break
    while True:
        try:
            cb_ = cholesky_banded(banded(dg, of, lam), lower=True, overwrite_ab=True, check_finite=False)
            st = -cho_solve_banded((cb_, True), g.ravel(), check_finite=False).reshape(nfree, D)
            mx = np.max(np.abs(st)); tt = min(1.0, 0.3 / mx) if mx > 0 else 1.0
            Xn = X.copy(); Xn[1:-1, 1:] += tt * st
            Sn = value(Xn)[0]
            if Sn <= S + 1e-13 * abs(S) + 1e-11: break
        except np.linalg.LinAlgError: pass
        lam = max(lam * 4, 1e-12)
        if lam > 1e6: raise SystemExit("no step")
    X = Xn; lam = lam / 4 if lam > 1e-14 else 0.0
S, g, dg, of = grad_hess(X)
try:
    cholesky_banded(banded(dg, of, 0.0), lower=True, overwrite_ab=True, check_finite=False); pd = True
except np.linalg.LinAlgError: pd = False
_, V, F, De, L, *_ = value(X); P = F[:, None] * De / L[:, None]
print("final |g| =", np.max(np.abs(g)), " Hessian positive definite:", pd, " total length - broken line =", S)
xim = 0; ym = 0; em = 0
for k in range(1, len(I)):
    xi = X[k * Mseg] - G[k]; em = max(em, np.max(np.abs(E @ xi))); ym = max(ym, np.max(np.abs(xi[m + 1:2 * m + 2]))); xim = max(xim, np.linalg.norm(xi))
print(f"corner displacements: max|xi|={xim:.4f}  max|e|={em:.4f}  max|y|={ym:.4f}")
dev = 0
for k, i in enumerate(I):
    vh = vdir(i); vh = vh / np.linalg.norm(vh)
    dev = max(dev, np.max(np.linalg.norm(P[k * Mseg:(k + 1) * Mseg] - vh, axis=1)))
print(f"max over segments of |P - P_i| = {dev:.4f}")
print("P_{y_0} at start, end:", P[0, m + 1], P[-1, m + 1], "   |P(end)-P(0)| =", np.linalg.norm(P[-1] - P[0]))
print("min dz/dsigma =", np.min(P[:, 0]), "  sigma-length =", np.sum(L / F), " bound 4 pi 2^m (#segments) =", 4 * np.pi * 2**m * len(I))
np.save(f"chain_m{m}.npy", X[::4])
