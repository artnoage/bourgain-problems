#!/usr/bin/env python3
"""Audit 1 of Part 9: the example system of Proposition 48.1 with weights,  H = 1/2 sum c_k P_k^2 - V(X),
   V = u sum (1-cos e_j) + w sum (1-cos A_j)(1-cos B_j)   (Lambda = 1),
treated by the variational method of Section 34: the metric is L(X,v) = (1+2V(X))^{1/2} |v|_{c*} (Maupertuis, energy 1/2).
The broken line 0 = g_0 -> g_1 -> ... -> g_{N+1}, g_{i+1} = g_i + 2 pi Lf 2^m v_i, is taken as start of a damped Newton descent for the discretized
length, written with z = d_0 as the independent variable.  Output: whether the descent ends in a curve which passes the lattice points in G (|y|,|e|
small), and the distance of P = dL/dv from mu_i c^{-1} v_i on the segments.  Then: the barrier, i.e. the increase of the minimal length if the curve
is forced through g_i + xi with |y(xi)|_oo = 1/10.  (Lf replaces the condition 2^{-m} <= c_* K_c^{-15} Lambda^{-2} w^{1/2}.)
Numerical illustration, not a proof.   Usage: chain_min.py m Lf u w c_1,...,c_{m+1} [h]"""
import sys, time
import numpy as np
from scipy.linalg import solveh_banded

def setup(m, u, w, cw):
    k = 2*m + 3; ck = np.concatenate([cw[:m+1], cw]); I = np.eye(k); d = I[:m+1]; y = I[m+1:]
    E = np.array([d[j] - 2*d[j+1] for j in range(m)] + [y[m+1]]); A = y[1:] - y[:-1]; B = y[1:] + y[:-1] - d
    EE = np.einsum("ja,jb->jab", E, E); AA = np.einsum("ja,jb->jab", A, A); BB = np.einsum("ja,jb->jab", B, B); AB = np.einsum("ja,jb->jab", A, B); AB = AB + AB.transpose(0, 2, 1)
    def V(X, der=True):
        e, a, b = X @ E.T, X @ A.T, X @ B.T; ca, cb, sa, sb = np.cos(a), np.cos(b), np.sin(a), np.sin(b)
        v = (u*(1 - np.cos(e))).sum(1) + (w*((1 - ca)*(1 - cb))).sum(1)
        if not der: return v
        g = (u*np.sin(e)) @ E + (w*sa*(1 - cb)) @ A + (w*(1 - ca)*sb) @ B
        h = np.einsum("ij,jab->iab", u*np.cos(e), EE) + np.einsum("ij,jab->iab", w*ca*(1 - cb), AA) + np.einsum("ij,jab->iab", w*(1 - ca)*cb, BB) + np.einsum("ij,jab->iab", w*sa*sb, AB)
        return v, g, h
    return k, ck, E, A, B, V

def length(X, V, ck):
    dX = np.diff(X, axis=0); return (np.sqrt(1 + 2*V(0.5*(X[1:] + X[:-1]), False))*np.sqrt((dX**2/ck).sum(1))).sum()

def minimise(X, V, ck, fixed, itmax=400, verbose=False):
    """X: (M+1) x k with equidistant z = X[:,0]; the nodes with fixed = True (at least the ends) do not move; returns the minimiser (z stays fixed)"""
    X = X.copy(); M = len(X) - 1; b = X.shape[1] - 1; h = np.diff(X[:, 0])[:, None]; Ci = 1/ck; lam = 1e-3; F = length(X, V, ck)
    free = ~fixed
    for it in range(itmax):
        mid = 0.5*(X[1:] + X[:-1]); qp = np.diff(X, axis=0)/h; v, g, hv = V(mid); g = g[:, 1:]; hv = hv[:, 1:, 1:]
        S = np.sqrt((qp**2*Ci).sum(1)); R = np.sqrt(1 + 2*v); cq = qp[:, 1:]*Ci[1:]
        Gq = (S/R)[:, None]*g; Gp = (R/S)[:, None]*cq
        Gqq = (S/R)[:, None, None]*hv - (S/R**3)[:, None, None]*g[:, :, None]*g[:, None, :]
        Gpp = (R/S)[:, None, None]*np.diag(Ci[1:]) - (R/S**3)[:, None, None]*cq[:, :, None]*cq[:, None, :]
        Gqp = (1/(R*S))[:, None, None]*g[:, :, None]*cq[:, None, :]; H3 = h[:, :, None]
        gr = np.zeros((M + 1, b)); gr[:-1] += h*0.5*Gq - Gp; gr[1:] += h*0.5*Gq + Gp
        D = np.zeros((M + 1, b, b)); sy = 0.5*(Gqp + Gqp.transpose(0, 2, 1))
        D[:-1] += H3*0.25*Gqq - sy + Gpp/H3; D[1:] += H3*0.25*Gqq + sy + Gpp/H3
        O = H3*0.25*Gqq + 0.5*(Gqp - Gqp.transpose(0, 2, 1)) - Gpp/H3                    # block (i, i+1)
        gr[fixed] = 0; D[fixed] = np.eye(b); O[fixed[:-1] | fixed[1:]] = 0
        if np.abs(gr).max() < 1e-11: break
        n = (M + 1)*b; band = np.zeros((2*b, n)); idx = np.arange(M + 1)*b
        for p in range(b):
            for q in range(p, b): band[2*b - 1 - (q - p), idx + q] = D[:, p, q]
            for q in range(b): band[2*b - 1 - (b + q - p), idx[1:] + q] = O[:, p, q]
        while True:
            bd = band.copy(); bd[2*b - 1] += lam*np.where(np.repeat(free, b), np.repeat(D.reshape(M + 1, -1)[:, ::b+1].mean(1), b), 0)
            try: st = -solveh_banded(bd, gr.ravel(), lower=False).reshape(M + 1, b)
            except np.linalg.LinAlgError: lam = max(4*lam, 1e-8); continue
            mx = np.abs(st).max(); st *= min(1, 0.5/mx) if mx > 0 else 1
            Xn = X.copy(); Xn[:, 1:] += st; Fn = length(Xn, V, ck)
            if Fn <= F + 1e-13*abs(F): X, F = Xn, Fn; lam = max(lam/5, 1e-14); break
            lam = max(4*lam, 1e-12)
            if lam > 1e8: return X, F, it, np.abs(gr).max()
    return X, F, it, np.abs(gr).max()

def theta(x, m):
    t = [x]
    for q in range(m + 1): t.append(min(t[-1], 2.0**-q - t[-1]))
    return t

def chain(m, Lf, cw):
    N = 2**(m - 1); vs = [np.array([2.0**-q for q in range(m + 1)] + theta(i/2**m, m)) for i in range(N + 1)]; g = [np.zeros(2*m + 3)]
    for v in vs: g.append(g[-1] + 2*np.pi*Lf*2**m*v)
    return N, vs, np.array(g)

if __name__ == "__main__":
    m, Lf = int(sys.argv[1]), int(sys.argv[2]); u, w = float(sys.argv[3]), float(sys.argv[4]); cw = np.array([1.0] + [float(x) for x in sys.argv[5].split(",")]); hh = float(sys.argv[6]) if len(sys.argv) > 6 else 0.1
    k, ck, E, A, B, V = setup(m, u, w, cw); N, vs, g = chain(m, Lf, cw)
    nseg = int(round(2*np.pi*Lf*2**m/hh)); Mz = nseg*(N + 1)
    X = np.concatenate([g[i] + np.outer(np.arange(nseg)/nseg, g[i+1] - g[i]) for i in range(N + 1)] + [g[-1:]]); fixed = np.zeros(Mz + 1, bool); fixed[[0, -1]] = True
    t0 = time.time(); F0 = length(X, V, ck); Xm, F, it, res = minimise(X, V, ck, fixed)
    print(f"m={m} Lf={Lf} u={u} w={w} weights={cw.tolist()} (C={cw.max():g}), step {2*np.pi*Lf*2**m/nseg:.3f}: L_1 = w^-1/2 = {w**-.5:.1f}, |g_1-g_0|_c* = {np.sqrt(((g[1]-g[0])**2/ck).sum()):.1f};  Newton {it} steps, gradient {res:.1e}, {time.time()-t0:.0f}s")
    print(f"   length of the broken line {F0:.6f}, of the minimiser {F:.6f}, of the straight segment g_0 g_(N+1) in |.|_c* {np.sqrt(((g[-1]-g[0])**2/ck).sum()):.6f}")
    mid = 0.5*(Xm[1:] + Xm[:-1]); dX = np.diff(Xm, axis=0); nrm = np.sqrt((dX**2/ck).sum(1)); P = np.sqrt(1 + 2*V(mid, False))[:, None]*dX/ck/nrm[:, None]
    big = 0
    for i in range(N + 1):
        sl = slice(i*nseg, (i + 1)*nseg); Pi = vs[i]/ck/np.sqrt((vs[i]**2/ck).sum()); Pw = vs[i]/np.sqrt((vs[i]**2).sum())
        dev = np.sqrt((ck*(P[sl] - Pi)**2).sum(1)); devw = np.sqrt((ck*(P[sl] - Pw)**2).sum(1)); big = max(big, dev.max()); xi = Xm[i*nseg] - g[i]
        print(f"   segment {i}: max |P-mu_i c^-1 v_i|_c = {dev.max():.4f}, in the middle third {dev[nseg//3:2*nseg//3].max():.1e};  (min |P - v_i/|v_i||_c = {devw.min():.3f})"
              + (f";  at g_{i}: |y(xi)|_oo = {np.abs(xi[m+1:2*m+2]).max():.4f}, |e(xi)|_oo = {np.abs(E @ xi).max():.4f}" if i else ""))
    sig = (dX[:, 0]/P[:, 0]).sum()
    print(f"   sigma_1 = {sig:.2f}, sigma_1/(Lf 4^m) = {sig/(Lf*4**m):.3f};  P_y0 from {P[0, m+1]:.4f} to {P[-1, m+1]:.4f}, mu_N/2 = {0.5/np.sqrt((vs[-1]**2/ck).sum()):.4f};  bound (48.1) 13 (K w^1/2)^(1/3) = {13*((m+2)*np.sqrt(w))**(1/3):.2f}")
    # barrier: force the curve through g_i + xi, |y(xi)|_oo = 1/10, e(xi) = 0 (and one xi with |e| = r_e, y = 0)
    if big < 0.7:
        rng = np.random.default_rng(1); re = (w/u)**.25; best = {}
        T = np.vstack([np.eye(k)[:1], E, np.eye(k)[m+1:2*m+2]])                        # coordinates (z, e, y)
        for i in range(1, N + 1):
            for tr in range(8 if m < 3 else 4):
                if tr < 2*(m + 1) and tr < 6: y = np.zeros(m + 1); y[tr//2] = 0.1*(-1)**tr; e = np.zeros(m + 1); nm = "y = +-1/10 unit"
                else: y = rng.uniform(-.1, .1, m + 1); y *= .1/np.abs(y).max(); e = rng.uniform(-re, re, m + 1); nm = "random boundary"
                xi = np.linalg.solve(T, np.concatenate([[0], e, y])); X1 = Xm.copy(); q = i*nseg; z = np.arange(len(X1)); bump = np.clip(1 - np.abs(z - q)*hh*np.sqrt(w), 0, None)[:, None]
                X1 = X1 + bump*(g[i] + xi - Xm[q]); fx = fixed.copy(); fx[q] = True; _, F1, _, r1 = minimise(X1, V, ck, fx); best[(i, tr)] = (F1 - F)/np.sqrt(w)
        vals = np.array(list(best.values())); print(f"   barrier: (min length through g_i + xi  -  min length)/w^(1/2) over {len(vals)} points xi of the boundary of G: min {vals.min():.3e}, max {vals.max():.3e}; c_2 K_c^-4/25 of the proof = {1e-4*160**-4/(cw.max()**2*(m+2)**4)/25:.1e}")
