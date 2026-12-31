#!/usr/bin/env python3
"""Audit 1 of Part 9: numerical test of Lemma 34.4(a),(b) with weights (item 3 of the proof of Proposition 48.1).

Let eta = I/w^(1/2), t = s/L_1.  To leading order 1-cos(phi) = |tau|^2/2 with the transversal part tau of the unit tangent, in |.|_{c*}, so
    eta = int_0^1 [ 1/2 |x'(t)|_{c*}^2 + (1-cos A(t))(1-cos B(t)) ] dt,      A = a + A_j(x),  B = b + b' t + B_j(x),  x(0) = 0,
where A_j = y_{j+1}-y_j, B_j = y_{j+1}+y_j-d_j.  The least |x'|_{c*}^2 for given A', B' is given by the inverse of the Gram matrix of the two forms
in |.|_c:  M = [[c1+c0, c1-c0],[c1-c0, c1+2 c0]]  (c0 = c_j, c1 = c_{j+1}).  We minimise over paths with free end and compare the minimum with
  text:  eta >= mu^4/(80^4 C^2)          (from (34.11) with weights, mu = min(|a|,|b|))
  mine:  eta >= 0.0006 C^(-1/2) mu^4     (optimisation over the length of the time window).
Also (a):  int_0^1 [e'^2/(2 |e_j|_c^2) + 1 - cos e] dt >= e_0^2/(40 C),  |e_j|_c^2 = c0 + 4 c1.
Numerical illustration, not a proof."""
import numpy as np
from scipy.linalg import solveh_banded
rng = np.random.default_rng(3)

def minpath(a, b, bp, Mi, n=160, starts=1):
    """damped Newton for the discretised functional (midpoint rule) in the unknowns A_i, B_i, i = 1..n; A_0 = a, B_0 = b"""
    h = 1/n; t = np.arange(n + 1)*h; best = np.inf
    for st in range(starts):
        Z = np.stack([np.full(n + 1, a), b + bp*t], 1)
        if st: Z[1:] += rng.normal(0, .05, (1, 2))*t[1:, None]
        def val(Z):
            m = .5*(Z[1:] + Z[:-1]); q = np.diff(Z, axis=0)/h - np.array([0, bp]); return h*(.5*np.einsum("ij,jk,ik->i", q, Mi, q) + (1 - np.cos(m[:, 0]))*(1 - np.cos(m[:, 1]))).sum()
        F = val(Z); lam = 1e-3
        for it in range(300):
            m = .5*(Z[1:] + Z[:-1]); q = np.diff(Z, axis=0)/h - np.array([0, bp]); ca, cb, sa, sb = np.cos(m[:, 0]), np.cos(m[:, 1]), np.sin(m[:, 0]), np.sin(m[:, 1])
            g = np.stack([sa*(1 - cb), (1 - ca)*sb], 1); H = np.empty((n, 2, 2)); H[:, 0, 0] = ca*(1 - cb); H[:, 1, 1] = (1 - ca)*cb; H[:, 0, 1] = H[:, 1, 0] = sa*sb
            p = q @ Mi; gr = np.zeros((n + 1, 2)); gr[:-1] += .5*h*g - p; gr[1:] += .5*h*g + p
            D = np.zeros((n + 1, 2, 2)); D[:-1] += .25*h*H + Mi/h; D[1:] += .25*h*H + Mi/h; O = .25*h*H - Mi/h
            gr = gr[1:]; D = D[1:]; O = O[1:]
            if np.abs(gr).max() < 1e-13: break
            band = np.zeros((4, 2*n)); band[3, 0::2] = D[:, 0, 0]; band[3, 1::2] = D[:, 1, 1]; band[2, 1::2] = D[:, 0, 1]
            band[1, 2::2] = O[:, 0, 0]; band[0, 3::2] = O[:, 0, 1]; band[2, 2::2] = O[:, 1, 0]; band[1, 3::2] = O[:, 1, 1]
            ok = False
            while lam < 1e10:
                bd = band.copy(); bd[3] += lam
                try: st_ = -solveh_banded(bd, gr.ravel()).reshape(n, 2)
                except np.linalg.LinAlgError: lam = max(4*lam, 1e-9); continue
                Zn = Z.copy(); Zn[1:] += st_; Fn = val(Zn)
                if Fn <= F + 1e-16: Z, F = Zn, Fn; lam = max(lam/5, 1e-14); ok = True; break
                lam = max(4*lam, 1e-12)
            if not ok: break
        best = min(best, F)
    return best

def gram(c0, c1): return np.array([[c1 + c0, c1 - c0], [c1 - c0, c1 + 2*c0]], float)
rt, rm, worst = np.inf, np.inf, None; cnt = 0
rows = {}
for C in (1, 2, 4, 16, 64, 256):
    lo_t = lo_m = np.inf; arg = None
    for tr in range(260):
        c0, c1 = [(C, C), (1, C), (C, 1)][tr % 3] if tr < 90 else tuple(np.exp(rng.uniform(0, np.log(C), 2)) if C > 1 else (1, 1))
        a, b = rng.uniform(.002, .25, 2)*rng.choice([-1, 1], 2)
        if tr % 4 == 0: a = b = rng.choice([.25, .1, .02])
        bp = 0.0 if tr % 5 == 0 else rng.choice([-1, 1])*10**rng.uniform(-2, 2.5)
        if rng.random() < .3: bp = -b*rng.uniform(.5, 2.5)
        n = 160 if abs(bp) < 40 else 1200
        e = minpath(a, b, bp, np.linalg.inv(gram(c0, c1)), n); mu = min(abs(a), abs(b)); cnt += 1
        lo_t = min(lo_t, e*80**4*C**2/mu**4); r = e*C**.5/mu**4
        if r < lo_m: lo_m, arg = r, (round(c0, 2), round(c1, 2), round(a, 3), round(b, 3), round(bp, 3), e)
    rows[C] = (lo_t, lo_m, arg); print(f"C={C:4d}: min eta/(mu^4/(80^4 C^2)) = {lo_t:.3g} (text needs >= 1);  min eta C^(1/2)/mu^4 = {lo_m:.4g} (second derivation needs >= 0.0006);  attained at (c_j,c_j+1,a,b,b',eta) = {arg}")
print(cnt, "minimisations")
# the dependence on C of the minimum in the two regimes a = b = mu, b' = 0
for mu in (.25, .1, .02):
    print(f"   mu={mu}: eta/mu^4 for C = 1, 4, 16, 64, 256, 1024, 4096, b'=0:", np.array2string(np.array([minpath(mu, mu, 0., np.linalg.inv(gram(C, C)), 400)/mu**4 for C in (1, 4, 16, 64, 256, 1024, 4096)]), precision=4))
    print(f"            eta/mu^2 for the same C, b' = 60 (fast rotation of the second form):", np.array2string(np.array([minpath(mu, mu, 60., np.linalg.inv(gram(C, C)), 1600)/mu**2 for C in (1, 4, 16, 64, 256, 1024, 4096)]), precision=4))
# (a), exact minimum for small e: e_0^2/2 * tanh(k)/k with k = |e_j|_c
for C in (1, 2, 4, 16, 256): k = (5*C)**.5; print(f"(a) C={C}: min/(e^2) = {0.5*np.tanh(k)/k:.4f} >= 1/(40 C) = {1/(40*C):.4f}")
