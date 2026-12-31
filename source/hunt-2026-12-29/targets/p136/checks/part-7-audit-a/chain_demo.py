#!/usr/bin/env python3
"""Audit 1 of Part 7: end-to-end experiment for m = 1.  An orbit X(0) = 0 -> g_1 = 2 pi L 2^m v_0 -> g_2 = g_1 + 2 pi L 2^m v_1 of the reduced
Hamiltonian with the exact Benjamin-Ono amplitudes (energy 1/2 above the value at (0,0)), found as a boundary value problem; then the FULL
system (40.5) is integrated from the initial value (40.10), for nu = 0 and for nu = 1 with random low modes.  The numbers (A1)-(A4) are far from
being satisfied (the segments are longer by the factor L instead); so this is an illustration of signs, directions and of the claim, not a proof."""
import sys, time
import numpy as np
from scipy.integrate import solve_bvp, solve_ivp
import check_exact as ce
from flow_test import reduced_rhs, build

m = 1; k = 2*m + 3; kap = 1/7.0; eps = float(sys.argv[1]); L = int(sys.argv[2]); rho = [1.0, 0.9, 0.9]
Hg = reduced_rhs(m, rho, kap, eps, rho[-1])
v0 = np.array([1, .5, 0, 0, 0]); v1 = np.array([1, .5, .5, .5, 0]); g1 = 2*np.pi*L*2*v0; g2 = g1 + 2*np.pi*L*2*v1
Hc = Hg(np.zeros(k), np.zeros(k))[0]
def grads(y):
    """vectorized gradients of the reduced H, written a second time, for m = 1; y has the rows P (5) and X (5)"""
    Q = lambda r, p: (6*r + 2*p)**2*(12*r + 2*p)**2*(6*r - 2*p)**4
    lq = lambda r, p: 4/(6*r + 2*p) + 4/(12*r + 2*p) - 8/(6*r - 2*p)
    p0, p1, q0, q1, q2, d0, d1, y0, y1, y2 = y; r0, r1, r2 = rho; c = eps/48
    U0 = c*kap**22*Q(r0, p0)*Q(r1, p1)**2; U1 = c*kap**7*rho[-1]*Q(r2, q2)
    W0 = c*kap**38*Q(r0, p0)*Q(r0, q0)**2*Q(r1, q1)**2; W1 = c*kap**38*Q(r1, p1)*Q(r1, q1)**2*Q(r2, q2)**2
    S, C_ = np.sin, np.cos; e0 = d0 - 2*d1; A0, B0, A1, B1 = y1 - y0, y1 + y0 - d0, y2 - y1, y2 + y1 - d1
    f0, f1 = 1 - (1 - C_(A0))*(1 - C_(B0)), 1 - (1 - C_(A1))*(1 - C_(B1))
    gP = np.array([p0 + lq(r0, p0)*(U0*C_(e0) + W0*f0), p1 + lq(r1, p1)*(2*U0*C_(e0) + W1*f1), q0 + 2*lq(r0, q0)*W0*f0,
                   q1 + 2*lq(r1, q1)*(W0*f0 + W1*f1), q2 + lq(r2, q2)*(U1*C_(y2) + 2*W1*f1)])
    a0, b0, a1, b1 = -W0*S(A0)*(1 - C_(B0)), -W0*S(B0)*(1 - C_(A0)), -W1*S(A1)*(1 - C_(B1)), -W1*S(B1)*(1 - C_(A1))
    gX = np.array([-U0*S(e0) - b0, 2*U0*S(e0) - b1, -a0 + b0, a0 + b0 - a1 + b1, -U1*S(y2) + a1 + b1])
    return gP, gX
_y = np.random.default_rng(0).uniform(-.4, .4, (2*k, 3)); _g = grads(_y)
for _i in range(3):
    _, _gP, _gX, _, _ = Hg(_y[:k, _i], _y[k:, _i]); assert np.allclose(_g[0][:, _i], _gP, rtol=1e-12) and np.allclose(_g[1][:, _i], _gX, rtol=1e-12, atol=1e-15)
def rhs(s, y, p):
    gP, gX = grads(y); return np.vstack([-gX, gP]) * p[0]
def bc(a, b, p): return np.concatenate([a[k:], b[k:] - g2, [Hg(a[:k], a[k:])[0] - Hc - 0.5]])
s = np.linspace(0, 1, 801); l0, l1 = np.linalg.norm(g1), np.linalg.norm(g2 - g1); sc = l0/(l0 + l1)
X0 = np.where(s < sc, np.outer(g1, s/sc), g1[:, None] + np.outer(g2 - g1, (s - sc)/(1 - sc)))
w = 0.5*(1 + np.tanh((s - sc)*40)); P0 = np.outer(v0/np.linalg.norm(v0), 1 - w) + np.outer(v1/np.linalg.norm(v1), w)
sol = solve_bvp(rhs, bc, s, np.vstack([P0, X0]), p=[l0 + l1], tol=1e-9, max_nodes=200000)
print(f"eps={eps} L={L}: BVP {sol.message.strip()}, nodes {sol.x.size}, sigma_1 = {sol.p[0]:.6f}")
Pa, Pb = sol.y[:k, 0], sol.y[:k, -1]; mu0, muN = Pa[0], Pb[0]
_, _, _, U, W = Hg(Pa, np.zeros(k)); print("   U_j =", U, " W_j =", W)
print("   P at the start", np.round(Pa, 4), "  mu v_0 with mu = sqrt(1/|v_0|^2) =", round(1/np.linalg.norm(v0), 4))
print("   P at the end  ", np.round(Pb, 4), "  mu v_1 with mu = sqrt(1/|v_1|^2) =", round(1/np.linalg.norm(v1), 4))
q1, q3 = sol.sol(sc/2)[:k], sol.sol(sc + (1 - sc)/2)[:k]; print("   P in the middle of the two segments", np.round(q1, 4), np.round(q3, 4))

def full(nu, Np, seed):
    rng = np.random.default_rng(seed); J = {}; col = {}
    for j in range(m + 2):
        c = ce.chain(nu, j)
        for v, use, i in ((ce.D(c), j <= m, j), (ce.Y(c), True, m + 1 + j)):
            if use:
                t0 = min(v)
                for n, x in v.items(): J[n] = rho[j]*(12 if n - t0 in (4, 7) else 6); col[n] = (i, x)
    J[ce.b(ce.chain(nu, m))] = rho[-1]; col[ce.b(ce.chain(nu, m))] = (0, 0)
    E = sorted(J); low = list(range(1, 24*Np + 1)); modes = low + E
    J0 = np.array([J[n] for n in E]); ci = np.array([col[n][0] for n in E]); cx = np.array([col[n][1] for n in E], float)
    z0 = np.empty(len(modes), complex)
    if low: z0[:len(low)] = np.sqrt(rng.uniform(0, 1.2*6*kap, len(low)))*np.exp(1j*rng.uniform(0, 2*np.pi, len(low)))
    z0[len(low):] = np.sqrt(kap*(J0 + cx*Pa[ci]))                      # (40.10): all phases in E are 0
    A, B, C = build(modes, range(0, ce.chain(nu, m + 1) + 1)); n = np.array(modes, float); n2 = n*n; Mmin = np.minimum.outer(n, n)
    def rot(t, v):
        w_ = v[:len(n)] + 1j*v[len(n):]; ph = np.exp(1j*np.remainder(n2*t, 2*np.pi)); z = ph*w_; lz = np.log(z)
        val = C*np.exp(A @ lz + B @ lz.conj())
        dw = -2j*(Mmin @ (abs(z)**2))*w_ + eps*(-1j*(B.T @ val)/z.conj())*ph.conj()
        return np.concatenate([dw.real, dw.imag])
    T = sol.p[0]/(48*kap); ts = np.linspace(0, T, 201); t0 = time.time()
    r = solve_ivp(rot, (0, T), np.concatenate([z0.real, z0.imag]), method="DOP853", rtol=1e-12, atol=1e-14, t_eval=ts)
    Z = r.y[:len(n)] + 1j*r.y[len(n):]; g = abs(Z)**2; ge = g[len(low):]
    pred = np.array([kap*(J0 + cx*P[ci]) for P in sol.sol(ts/T)[:k].T]).T
    y0 = [i for i, n_ in enumerate(E) if n_ in ce.Y(ce.chain(nu, 0))]
    print(f"   FULL system nu={nu}, N'={Np}: T = sigma_1/(48 kappa) = {T:.4f}, {time.time()-t0:.0f}s; max |gamma_n - kappa(J0 + Delta(P(t)))_n| = {np.max(abs(ge - pred)):.2e}")
    print(f"      change of gamma_n / kappa for the eight modes n = {[E[i] for i in y0]}: {np.round((ge[y0, -1] - ge[y0, 0])/kap, 4)}")
    if low: print("      max change of a low action:", np.max(abs(g[:len(low)] - g[:len(low), :1])), flush=True)
full(int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
