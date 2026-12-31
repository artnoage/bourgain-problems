#!/usr/bin/env python3
"""Audit 1 of Part 9: end-to-end experiment with WEIGHTS, i.e. with blocks of different lengths beta_0 < beta_1 <= ...

1. Reduced system (51.4) without V_3:  H = 1/2 sum c_k P_k^2 + sum U_j(P) cos e_j + sum W_j(P)[1-(1-cos A_j)(1-cos B_j)],  c_j = beta_j/beta_0,
   U_j, W_j with the powers of kappa and the products of (51.4).  An orbit X(0) = 0 -> g_1 -> ... -> g_{N+1}, g_{i+1} = g_i + 2 pi Lf 2^m v_i, of
   energy 1/2 above the value at (0,0) is computed as a boundary value problem and compared with P ~ mu_i c^{-1} v_i, mu_i = 1/|v_i|_{c*}.
2. Full system: the Hamiltonian sum (2 pi n)^3 I_n - 3 sum I_n^2 + eps P(v) with the monomials of (49.4), (35.4) for the vectors D_j, Y_j built from
   the Thue-Morse sequence with these beta_j; initial value: phases 0, actions kappa (J^0 + Delta(P(0))).  t = sigma/(24 beta_0 kappa).
The numbers (A1)-(A4') are far from being satisfied (the segments are longer by the factor Lf instead).  An illustration of signs, factors and of
the role of the weights, not a proof.  Usage: chain_weights.py m eps Lf beta_0,beta_1,... [full]"""
import sys, time
import numpy as np
from scipy.integrate import solve_bvp, solve_ivp

m = int(sys.argv[1]); eps = float(sys.argv[2]); Lf = int(sys.argv[3]); be = [int(x) for x in sys.argv[4].split(",")]
TOL = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-6
do_full = len(sys.argv) > 5 and sys.argv[5].startswith("full"); lab = len(sys.argv) > 5 and sys.argv[5] == "full-lab"
assert len(be) == m + 2
RB = float(sys.argv[7]) if len(sys.argv) > 7 else 0.995
kap = 1/6.0; rho = np.array([1.0] + [RB**i for i in range(1, m + 2)]); Jb = 6.0
b0 = be[0]; c = np.array(be)/b0; k = 2*m + 3; bea = np.array(be, float)
ck = np.concatenate([c[:m+1], c])                                    # weights of d_0..d_m, y_0..y_{m+1}
c0 = eps/(24*b0)
r_ = rho[:, None]; B_ = bea[:, None]
lQ = lambda j, p: 0.5*B_[j]*np.log(36*r_[j]**2 - 4*p**2)               # log of prod_{n in S} (6 rho_j +- 2 p)
dQ = lambda j, p: -B_[j]*p/(9*r_[j]**2 - p**2)
jd, jy = np.arange(m + 1), np.arange(m + 2)

def parts(y):
    Pd, Py, d, yy = y[:m+1], y[m+1:k], y[k:k+m+1], y[k+m+1:]
    lD, lY, gD, gY = lQ(jd, Pd), lQ(jy, Py), dQ(jd, Pd), dQ(jy, Py)
    lk = np.log(kap)
    U = np.empty_like(Pd)
    U[:m] = c0*np.exp((B_[:m] + 2*B_[1:m+1] - 2)*lk + lD[:m] + 2*lD[1:])
    U[m] = c0*np.exp((B_[m+1] - 1)*lk + lY[m+1])*Jb
    W = c0*np.exp((3*B_[:m+1] + 2*B_[1:m+2] - 2)*lk + lD + 2*lY[:-1] + 2*lY[1:])
    e = np.empty_like(Pd); e[:m] = d[:m] - 2*d[1:]; e[m] = yy[m+1]
    A = yy[1:] - yy[:-1]; BB = yy[1:] + yy[:-1] - d
    return Pd, Py, gD, gY, U, W, e, A, BB

def H(y):
    Pd, Py, _, _, U, W, e, A, BB = parts(y)
    return 0.5*(c[:m+1, None]*Pd**2).sum(0) + 0.5*(c[:, None]*Py**2).sum(0) + (U*np.cos(e)).sum(0) + (W*(1 - (1 - np.cos(A))*(1 - np.cos(BB)))).sum(0)

def rhs0(y):
    Pd, Py, gD, gY, U, W, e, A, BB = parts(y)
    uc = U*np.cos(e); f = W*(1 - (1 - np.cos(A))*(1 - np.cos(BB)))
    gPd = c[:m+1, None]*Pd + f*gD; gPd[:m] += uc[:m]*gD[:m]; gPd[1:] += 2*uc[:m]*gD[1:]
    gPy = c[:, None]*Py; gPy[:-1] += 2*f*gY[:-1]; gPy[1:] += 2*f*gY[1:]; gPy[m+1] += uc[m]*gY[m+1]
    se = -U*np.sin(e); a = -W*np.sin(A)*(1 - np.cos(BB)); b = -W*np.sin(BB)*(1 - np.cos(A))
    gd = -b; gd[:m] += se[:m]; gd[1:] -= 2*se[:m]
    gy = np.zeros_like(Py); gy[1:] += a + b; gy[:-1] += b - a; gy[m+1] += se[m]
    return np.vstack([-gd, -gy, gPd, gPy])

# test of the gradients by differences
rng = np.random.default_rng(0); y0 = rng.uniform(-.4, .4, 2*k); h = 1e-6
num = np.array([(H((y0 + h*e_)[:, None]) - H((y0 - h*e_)[:, None]))[0]/(2*h) for e_ in np.eye(2*k)])
an = rhs0(y0[:, None])[:, 0]
assert np.allclose(np.concatenate([-num[k:], num[:k]]), an, atol=1e-8), "gradient"

def theta(x):
    t = [x]
    for q in range(m + 1): t.append(min(t[-1], 2.0**-q - t[-1]))
    return t
N = 2**(m - 1); vs = [np.array([2.0**-q for q in range(m + 1)] + theta(i/2**m)) for i in range(N + 1)]
g = [np.zeros(k)]
for v in vs: g.append(g[-1] + 2*np.pi*Lf*2**m*v)
nst = lambda v: np.sqrt((v**2/ck).sum())
mu = [1/nst(v) for v in vs]; Pi = [mu_*v/ck for mu_, v in zip(mu, vs)]
ln = np.array([nst(v) for v in vs])*2*np.pi*Lf*2**m; cut = np.concatenate([[0], np.cumsum(ln)]); tot = cut[-1]
Hc = H(np.zeros((2*k, 1)))[0]
# initial guess: the minimal chain for the constants u_j = U_j, w_j = W_j taken at the mean of the points P_i (chain_min.py)
from chain_min import setup, minimise
_, _, _, _, U, W, _, _, _ = parts(np.concatenate([np.mean(Pi, axis=0), np.zeros(k)])[:, None])
_, ck_, E_, A_, B_f, Vf = setup(m, U[:, 0], W[:, 0], c); assert np.allclose(ck_, ck)
nseg = int(round(2*np.pi*Lf*2**m/0.08)); Xg = np.concatenate([g[i] + np.outer(np.arange(nseg)/nseg, g[i+1] - g[i]) for i in range(N + 1)] + [g[-1][None]])
fx = np.zeros(len(Xg), bool); fx[[0, -1]] = True; Xm, F_, it_, res_ = minimise(Xg, Vf, ck, fx); print(f"   (start: minimal chain for constant U_j = {np.round(U[:, 0], 4)}, W_j = {np.round(W[:, 0], 4)}: {it_} Newton steps, gradient {res_:.0e})")
mid = .5*(Xm[1:] + Xm[:-1]); dX = np.diff(Xm, axis=0); Pm_ = np.sqrt(1 + 2*Vf(mid, False))[:, None]*dX/ck/np.sqrt((dX**2/ck).sum(1))[:, None]
ds = dX[:, 0]/Pm_[:, 0]; sg = np.concatenate([[0], np.cumsum(ds)]); smid = .5*(sg[1:] + sg[:-1])
s = sg/sg[-1]; X0 = Xm.T; P0 = np.array([np.interp(sg, smid, Pm_[:, q]) for q in range(k)])
bc = lambda a, b, p: np.concatenate([a[k:], b[k:] - g[-1], [H(a[:, None])[0] - Hc - 0.5]])
t0 = time.time()
sol = solve_bvp(lambda s_, y, p: rhs0(y)*p[0], bc, s, np.vstack([P0, X0]), p=[sg[-1]], tol=TOL, max_nodes=150000, verbose=0)
print(f"m={m} eps={eps} Lf={Lf} beta={be} weights c={c.tolist()}: {sol.message.strip()} nodes {sol.x.size}, {time.time()-t0:.0f}s; sigma_1={sol.p[0]:.5f}, sum |g_(i+1)-g_i|_c* = {tot:.5f}")
P = lambda x: sol.sol(x)[:k]; X = lambda x: sol.sol(x)[k:]
yy = sol.sol(np.linspace(0, 1, 4001)); E = H(yy) - Hc
_, _, _, _, U, W, _, _, _ = parts(np.concatenate([P(0.0), np.zeros(k)])[:, None])
print("   U_j at the start", np.round(U[:, 0], 4), " W_j", np.round(W[:, 0], 4), f"; energy - 1/2 along the orbit: {abs(E - .5).max():.1e};  min d(d_0)/dsigma = {rhs0(yy)[k].min():.3f}")
# the crossing times of z = d_0 through z(g_i), and the averages of P over the segments
z = yy[k]; ts = np.linspace(0, 1, 4001); tc = [0.0] + [float(np.interp(g[i][0], z, ts)) for i in range(1, N + 1)] + [1.0]
# the true points P_i of 34.1 for the present h(P) = H(P,0) - H(0,0): grad h(P_i) = mu_i v_i, h(P_i) = 1/2 (Newton)
Pt = []
for i in range(N + 1):
    p_, mu_ = Pi[i].copy(), mu[i]
    def eq(q): r_ = rhs0(np.concatenate([q[:k], np.zeros(k)])[:, None])[k:, 0]; return np.concatenate([r_ - q[k]*vs[i], [H(np.concatenate([q[:k], np.zeros(k)])[:, None])[0] - Hc - .5]])
    q_ = np.concatenate([p_, [mu_]])
    for _ in range(50):
        F_ = eq(q_); Jm = np.array([(eq(q_ + 1e-6*e_) - eq(q_ - 1e-6*e_))/2e-6 for e_ in np.eye(k + 1)]).T; q_ = q_ - np.linalg.solve(Jm, F_)
        if abs(F_).max() < 1e-12: break
    Pt.append(q_[:k])
for i in range(N + 1):
    seg = np.linspace(tc[i], tc[i+1], 2001); Pm = np.trapezoid(P(seg), seg, axis=1)/(tc[i+1] - tc[i])
    dev = np.sqrt((ck[:, None]*(P(seg) - Pt[i][:, None])**2).sum(0)); wrong = vs[i]/np.linalg.norm(vs[i])
    print(f"   segment {i}: mean P = {np.round(Pm, 3)}   mu_i c^-1 v_i = {np.round(Pi[i], 3)}   max|P-P_i|_c (P_i for the full h) = {dev.max():.3f}, middle third {dev[667:1334].max():.1e}  (|mean - mu_i c^-1 v_i|_c = {np.sqrt((ck*(Pm-Pi[i])**2).sum()):.3f}, |mean - v_i/|v_i||_c = {np.sqrt((ck*(Pm-wrong)**2).sum()):.3f})"
          + (f"   |X(tau_i)-g_i|_inf = {np.abs(X(tc[i]) - g[i]).max():.3f}" if i else ""))
Pa, Pb = P(0.0), P(1.0)
print(f"   P_y0: start {Pa[m+1]:.4f}, end {Pb[m+1]:.4f};  mu_N/2 = {mu[-1]/2:.4f};  sigma_1/(Lf 4^m) = {sol.p[0]/(Lf*4**m):.3f} (bounds 3 and 4 pi)")

if do_full:
    tau = lambda a: -1 if bin(a).count("1") & 1 else 1
    s_ = np.concatenate([[0], np.cumsum([2*b + 1 for b in be])]); nn = lambda i: 2*i + 1
    D = [{nn(int(s_[j]) + a): 2*tau(a) for a in range(be[j])} for j in range(m + 1)]
    Y = [{nn(int(s_[j]) + be[j] + a): 2*tau(a) for a in range(be[j])} for j in range(m + 2)]
    bmode = nn(int(s_[m]) + 2*be[m])
    J, col = {bmode: Jb}, {bmode: (0, 0)}
    for i, v in enumerate(D + Y):
        for n, x in v.items(): J[n] = 6*rho[i if i <= m else i - m - 1]; col[n] = (i, x)
    modes = sorted(J); idx = {n: i for i, n in enumerate(modes)}; M = len(modes); n = np.array(modes, float)
    J0 = np.array([J[q] for q in modes]); ci = np.array([col[q][0] for q in modes]); cx = np.array([col[q][1] for q in modes], float)
    # monomials zeta^a zetabar^b with real coefficient; P = - sum (1/2)(zeta^k I^pre + c.c.)
    A, B, C = [], [], []
    def add(coef, pre, *t):
        kv = np.zeros(M); pr = np.zeros(M)
        for q, v in t:
            for n_, x in v.items(): kv[idx[n_]] += q*x
        for v, q in pre:
            for n_ in v: pr[idx[n_]] += q
        assert all(sum(int(kv[i])*modes[i]**r for i in range(M)) == 0 for r in (0, 1, 2, 3))
        for sg in (1, -1): A.append(np.maximum(sg*kv, 0) + pr); B.append(np.maximum(-sg*kv, 0) + pr); C.append(-0.5*coef)
    for j in range(m): add(1, [], (1, D[j]), (-2, D[j+1]))
    add(1, [([bmode], 1)], (1, Y[m+1]))
    for j in range(m + 1):
        add(1, [(D[j], 1), (Y[j], 1), (Y[j+1], 1)], (1, Y[j+1]), (-1, Y[j])); add(1, [(Y[j], 1), (Y[j+1], 1)], (1, Y[j+1]), (1, Y[j]), (-1, D[j]))
        add(-.5, [(Y[j], 2)], (2, Y[j+1]), (-1, D[j])); add(-.5, [(Y[j+1], 2)], (1, D[j]), (-2, Y[j]))
    A, B, C = np.array(A), np.array(B), np.array(C)
    om = (2*np.pi*n)**3
    T = sol.p[0]/(24*b0*kap); act = kap*(J0 + cx*Pa[ci]); assert act.min() > 0
    def f(t, v):
        w = v[:M] + 1j*v[M:]; ph = np.exp(-1j*np.remainder(om*t, 2*np.pi)) if lab else 1.0; ze = ph*w; lz = np.log(ze)
        val = C*np.exp(A @ lz + B @ lz.conj())
        dH = -6*abs(w)**2*ze + eps*(B.T @ val)/ze.conj()               # dH/d zetabar_n without the linear part (rotating frame)
        dw = -1j*dH*(np.conj(ph) if lab else 1.0)
        return np.concatenate([dw.real, dw.imag])
    S = np.zeros((k, M))                                                # the vectors S_k
    for i_, v in enumerate(D + Y):
        for n_, x in v.items(): S[i_, idx[n_]] = x
    Sn = (S**2).sum(1); assert np.allclose(S @ S.T, np.diag(4*b0*ck)) and np.allclose(S @ J0, 0)
    # (i) the two vector fields at random points: I = kappa (J0 + Delta(P)), theta = random with S_k.theta = X_k
    rg = np.random.default_rng(5); worst = 0
    for _ in range(200):
        p_ = rg.uniform(-.8, .8, k); x_ = rg.uniform(-3, 3, k); th = rg.uniform(-3, 3, M); th += S.T @ ((x_ - S @ th)/Sn)
        act_ = kap*(J0 + p_ @ S); w = np.sqrt(act_)*np.exp(1j*th); lz = np.log(w); val = C*np.exp(A @ lz + B @ lz.conj())
        dw = -1j*(-6*act_*w + eps*(B.T @ val)/w.conj()); dI = 2*(w.conj()*dw).real; dth = (dw/w).imag
        r_red = rhs0(np.concatenate([p_, x_])[:, None])[:, 0]*24*b0*kap    # d/dt
        worst = max(worst, abs(dI - kap*(r_red[:k] @ S)).max()/kap, abs(S @ dth - r_red[k:]).max())
    print(f"   FULL vector field against (51.4) at 200 random points: max difference {worst:.1e} ({M} modes up to {modes[-1]}, block lengths {[2*b+1 for b in be]})")
    # (ii) windows of the orbit (the orbit is hyperbolic, so one cannot follow it numerically over its full length)
    t1 = time.time(); er = 0
    for xa in np.linspace(0, 1, 13)[:-1]:
        pa, xx = P(xa), X(xa); act = kap*(J0 + pa @ S); th = S.T @ (xx/Sn); z0 = np.sqrt(act)*np.exp(1j*th)
        xb = min(1.0, xa + 12/sol.p[0]); tt = np.linspace(xa, xb, 25)*T
        r = solve_ivp(f, (tt[0], tt[-1]), np.concatenate([(z0*np.exp(1j*np.remainder(om*tt[0], 2*np.pi)) if lab else z0).real, (z0*np.exp(1j*np.remainder(om*tt[0], 2*np.pi)) if lab else z0).imag]), method="DOP853", rtol=1e-11, atol=1e-13, t_eval=tt)
        I = r.y[:M]**2 + r.y[M:]**2; pred = kap*(J0[:, None] + S.T @ P(tt/T)); er = max(er, abs(I - pred).max()/kap)
    print(f"   FULL system in 12 windows of sigma-length 12 along the orbit ({'lab phases (2 pi n)^3 t' if lab else 'rotating frame'}): max |I_n/kappa - (J^0+Delta(P))_n| = {er:.1e}, {time.time()-t1:.0f}s")
