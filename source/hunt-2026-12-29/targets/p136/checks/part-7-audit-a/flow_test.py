#!/usr/bin/env python3
"""Audit 1 of Part 7: integrate the full system (40.5) for a small chain (m = 1, 2; large eps) with low modes, vector field
computed from the monomials of (40.2), and compare |zeta_n(t)|^2 with kappa (J^0 + Delta(P(t)))_n, P(t) from the reduced system (40.12).
No resonance is assumed: the terms n^2 are integrated as they stand ("lab") or by the exact substitution zeta_n = exp(i n^2 t) z_n ("rot"),
in which the monomials are evaluated with their full phases.  Double precision, DOP853.  Numerical experiment, not a proof."""
import sys, time
import numpy as np
from scipy.integrate import solve_ivp
import check_exact as ce

def build(modes, cells):
    idx = {n: i for i, n in enumerate(modes)}; A, B, C = [], [], []
    for c in cells:
        for ms in ce.terms(c).values():
            for coef, e in ms:
                if not set(e) <= set(modes): continue
                a = np.zeros(len(modes)); b = np.zeros(len(modes))
                for n, (x, y) in e.items(): a[idx[n]] = x; b[idx[n]] = y
                A.append(a); B.append(b); C.append(float(coef.p) / float(coef.q))
    return np.array(A), np.array(B), np.array(C)

def Qp(r, p): return (6*r + 2*p)**2 * (12*r + 2*p)**2 * (6*r - 2*p)**4
def dlQ(r, p): return 4/(6*r + 2*p) + 4/(12*r + 2*p) - 8/(6*r - 2*p)

def reduced_rhs(m, rho, kap, eps, rs):
    r = np.array(rho)
    def H_and_grad(P, X):
        d, y = P[:m+1], P[m+1:]; xd, xy = X[:m+1], X[m+1:]
        gX = np.zeros(2*m+3); gP = P.copy()
        QD, QY = Qp(r[:m+1], d), Qp(r, y); LD, LY = dlQ(r[:m+1], d), dlQ(r, y)
        U = np.empty(m+1); U[:m] = eps/48*kap**22 * QD[:m] * QD[1:]**2; U[m] = eps/48*kap**7 * rs * QY[m+1]
        W = eps/48*kap**38 * QD * QY[:-1]**2 * QY[1:]**2
        e = np.empty(m+1); e[:m] = xd[:m] - 2*xd[1:]; e[m] = xy[m+1]
        aA = xy[1:] - xy[:-1]; aB = xy[1:] + xy[:-1] - xd
        H = 0.5*P @ P + U @ np.cos(e) + W @ (1 - (1-np.cos(aA))*(1-np.cos(aB)))
        se = -U*np.sin(e); gX[:m] += se[:m]; gX[1:m+1] -= 2*se[:m]; gX[2*m+2] += se[m]
        fA = -W*np.sin(aA)*(1-np.cos(aB)); fB = -W*np.sin(aB)*(1-np.cos(aA))
        gX[m+2:] += fA + fB; gX[m+1:2*m+2] += -fA + fB; gX[:m+1] -= fB
        ce_ = np.cos(e); f = W*(1 - (1-np.cos(aA))*(1-np.cos(aB)))
        gP[:m] += U[:m]*ce_[:m]*LD[:m]; gP[1:m+1] += 2*U[:m]*ce_[:m]*LD[1:]; gP[2*m+2] += U[m]*ce_[m]*LY[m+1]
        gP[:m+1] += f*LD; gP[m+1:2*m+2] += 2*f*LY[:-1]; gP[m+2:] += 2*f*LY[1:]
        return H, gP, gX, U, W
    return H_and_grad

def run(nu, m, Np, kap, eps, rho_min, P0, T, frame, seed, tol=1e-12, geo=None):
    rng = np.random.default_rng(seed)
    rho = [max(2.0**-j, rho_min) for j in range(m+2)] if geo is None else [geo**j for j in range(m+2)]
    rs = rho[-1]
    Hg = reduced_rhs(m, rho, kap, eps, rs)
    J = {}; col = {}
    for j in range(m+2):
        c = ce.chain(nu, j)
        for v, use, i in ((ce.D(c), j <= m, j), (ce.Y(c), True, m+1+j)):
            if use:
                t0 = min(v)
                for n, x in v.items(): J[n] = rho[j]*(12 if n - t0 in (4, 7) else 6); col[n] = (i, x)
    J[ce.b(ce.chain(nu, m))] = rs; col[ce.b(ce.chain(nu, m))] = (0, 0)
    E = sorted(J); low = [n for n in range(1, 24*Np+1)]
    modes = low + E
    J0 = np.array([J[n] for n in E]); ci = np.array([col[n][0] for n in E]); cx = np.array([col[n][1] for n in E], float)
    act = lambda P: kap*(J0 + cx*P[ci])
    z0 = np.empty(len(modes), complex)
    if low: z0[:len(low)] = np.sqrt(rng.uniform(0.05, 1.3*6*kap, len(low)))*np.exp(1j*rng.uniform(0, 2*np.pi, len(low)))
    z0[len(low):] = np.sqrt(act(P0))
    A, B, C = build(modes, range(0, ce.chain(nu, m+1)+1))
    n = np.array(modes, float); n2 = n*n; Mmin = np.minimum.outer(n, n)
    def X_P(z):
        lz = np.log(z); val = C*np.exp(A @ lz + B @ lz.conj())
        return -1j*(B.T @ val)/z.conj()
    def lab(t, v):
        z = v[:len(n)] + 1j*v[len(n):]
        dz = 1j*(n2 - 2*(Mmin @ (abs(z)**2)))*z + eps*X_P(z)
        return np.concatenate([dz.real, dz.imag])
    def rot(t, v):
        w = v[:len(n)] + 1j*v[len(n):]; ph = np.exp(1j*np.remainder(n2*t, 2*np.pi)); z = ph*w
        dw = -2j*(Mmin @ (abs(z)**2))*w + eps*X_P(z)*ph.conj()
        return np.concatenate([dw.real, dw.imag])
    ts = np.linspace(0, T, 41); t0 = time.time()
    full = solve_ivp(lab if frame == "lab" else rot, (0, T), np.concatenate([z0.real, z0.imag]), method="DOP853", rtol=tol, atol=tol*1e-2, t_eval=ts)
    k = 2*m+3
    def red(t, v):
        _, gP, gX, _, _ = Hg(v[:k], v[k:]); return np.concatenate([48*kap*gX, -48*kap*gP])
    rd = solve_ivp(red, (0, T), np.concatenate([P0, np.zeros(k)]), method="DOP853", rtol=1e-13, atol=1e-14, t_eval=ts)
    assert full.success and rd.success
    Z = full.y[:len(n)] + 1j*full.y[len(n):]; g = abs(Z)**2
    pred = np.array([act(P) for P in rd.y[:k].T]).T
    err = np.max(abs(g[len(low):] - pred)); dP = np.max(abs(rd.y[:k] - rd.y[:k, :1]), axis=1)
    pos = np.min(pred/(kap*J0[:, None]))
    _, _, _, U, W = Hg(P0, np.zeros(k))
    Hs = [Hg(v[:k], v[k:])[0] for v in rd.y.T]
    lowvar = np.max(abs(g[:len(low)] - g[:len(low), :1])) if low else 0.0
    print(f"nu={nu} m={m} N'={Np} modes={len(modes)} (max {max(modes)}) kappa={kap:.4g} eps={eps:.3g} T={T:.3g} frame={frame}: steps ~{full.nfev//12}, {time.time()-t0:.0f}s")
    print(f"   U_j(P0)={np.array2string(U, precision=3)}  W_j(P0)={np.array2string(W, precision=3)}")
    print(f"   variation of the components of P: {np.array2string(dP, precision=3)};  min action / (kappa J^0) = {pos:.3f};  variation of the low actions {lowvar:.2e}")
    print(f"   max |gamma_n(full) - kappa (J0 + Delta(P))_n| = {err:.2e};  sup |X| = {np.max(abs(rd.y[k:])):.1f};  drift of the reduced H {max(Hs)-min(Hs):.1e}", flush=True)
    return rd.y[:k], g[len(low):], err

if __name__ == "__main__":
    which = sys.argv[1]
    kap = 1/7.0
    if which == "a":      # same reduced orbit, nu = 0, 1, 2, without and with low modes
        P0 = np.array([0.7, 0.31, 0.22, -0.17, 0.12]); T = 2.0
        ref = None
        for nu, Np, fr in ((0, 0, "lab"), (0, 0, "rot"), (1, 1, "rot"), (2, 3, "rot"), (2, 2, "rot")):
            P, g, err = run(nu, 1, Np, kap, 0.12, 0.9, P0, T, fr, 7 + nu)
            if ref is None: ref = g
            print(f"   difference of the actions in E to the first run (other chain, other low modes): {np.max(abs(g - ref)):.2e}")
    if which == "b":      # m = 2
        P0 = np.array([0.62, 0.33, 0.2, 0.25, 0.1, -0.12, 0.08]); T = 2.0
        run(0, 2, 0, kap, 0.12, 0.92, P0, T, "rot", 3)
        run(1, 2, 1, kap, 0.12, 0.92, P0, T, "rot", 4)
        run(1, 2, 1, kap, 0.15, None, P0, T, "rot", 5, geo=0.93)    # geometric reference actions as in Remark 40.5
    if which == "c":      # lab frame with low modes, m = 1, nu = 1
        P0 = np.array([0.7, 0.31, 0.22, -0.17, 0.12])
        run(1, 1, 1, kap, 0.12, 0.9, P0, 1.0, "lab", 8)
    if which == "d":      # other kappa: large actions
        P0 = np.array([0.7, 0.31, 0.22, -0.17, 0.12]); kp = 3.0
        eps = 48*0.05/(kp**38*Qp(1, 0.7)*Qp(1, .22)**2*Qp(0.9, -0.17)**2)
        run(1, 1, 1, kp, eps, 0.9, P0, 0.1, "rot", 9)
