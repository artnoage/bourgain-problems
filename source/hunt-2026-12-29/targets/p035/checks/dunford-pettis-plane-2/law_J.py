"""Numerical solution of the law (G.13) of NOTE-LAW-FOR-RARE-LABELS.md, Section 7, for smooth moving data with crossing strands (period 1); the register depends on J.
Adapted from my program moving_law.py (audit AUDIT-PLANE-UNIFORM-MODULI-3).

Checks: Lemma 17 (continuity equation at positive s, |v|<=1, energy), Lemma 18, Lemma 20 (energies), Prop. 21 (16.2), Thm 22 (16.3).
Everything in y is spectral (Fourier), in s: Radau with tight tolerances; d/dt by 4th order central differences.
"""
import sys, time
import numpy as np
from scipy.integrate import solve_ivp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 96
A = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
t0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.37
xin = float(sys.argv[5]) if len(sys.argv) > 5 else 2.5
K1 = float(sys.argv[6]) if len(sys.argv) > 6 else 60.0
dt = float(sys.argv[7]) if len(sys.argv) > 7 else 2e-3
s0 = float(sys.argv[8]) if len(sys.argv) > 8 else 2e-3
width = float(sys.argv[9]) if len(sys.argv) > 9 else 1.0   # Psi leaves the identity on [A, A(1+width)]
rng = np.random.default_rng(seed)
yg = np.arange(N) / N
kk = np.fft.fftfreq(N, 1.0 / N)
F_ = np.fft.fft(np.eye(N), axis=0)
k1 = 2j * np.pi * kk
k1n = k1.copy()
if N % 2 == 0:
    k1n[N // 2] = 0
D1 = np.real(np.fft.ifft(k1n[:, None] * F_, axis=0))
D2 = np.real(np.fft.ifft((k1 ** 2)[:, None] * F_, axis=0))
RT, AT = 1e-10, 1e-12

# ---------------- data: moving bumps, crossing, plus a background at rest; f with values in R^nu
K = 5
w_ = rng.uniform(0.2, 1.0, K)
pos = rng.uniform(0, 1, K)
om_ = rng.uniform(2, 6, K)
amp = rng.uniform(0.5, 1.0, K)
phs = rng.uniform(0, 2 * np.pi, K)
kap_b = 12.0


def Yk(t):
    return pos + amp / om_ * np.sin(om_ * t + phs), amp * np.cos(om_ * t + phs)


def data(t):
    Y, V = Yk(t)
    b = np.exp(kap_b * (np.cos(2 * np.pi * (yg[:, None] - Y[None, :])) - 1)) * w_[None, :]
    lam = b.sum(1) + 0.05
    v = (b * V[None, :]).sum(1) / lam
    return lam, v


nlab = 3                      # index 0: x=0 ; 1,2: two functions, for each of the labels m=1,2
rngf = np.random.default_rng(100 + seed)
coef = rngf.normal(size=(5, 4, 2))
frq = rngf.uniform(-2, 2, size=(5, 4))


def fscal(t):
    """f_*, f^{1,1}, f^{1,2}, f^{2,1}, f^{2,2}  (rows)"""
    out = np.zeros((5, N))
    for i in range(5):
        for j in range(3):
            k = j + 1
            out[i] += coef[i, j, 0] * np.cos(2 * np.pi * k * yg + frq[i, j] * t) / (2 * np.pi * k)
            out[i] += coef[i, j, 1] * np.sin(2 * np.pi * k * yg - frq[i, j] * t) / (2 * np.pi * k)
    return out * scale[:, None]


scale = np.ones(5)
mx = np.zeros(5)
for t in np.linspace(0, 1, 81):
    mx = np.maximum(mx, np.abs((D1 @ fscal(t).T).T).max(1))
    mx = np.maximum(mx, np.abs(fscal(t + 1e-4) - fscal(t - 1e-4)).max(1) / 2e-4)
scale = 1.0 / mx
pr = np.array([[0.97, 0.02, 0.01], [0.95, 0.03, 0.02]])           # pi_m(i)
eta_ = np.array([pr[m, 1:].sum() for m in range(2)])               # (G.1) holds with these numbers (|x|<=1)
etab = np.sqrt(eta_).sum()
beta = 1 / (etab * np.sqrt(eta_))
wgt = np.array([1.0, np.sqrt(beta[0] * pr[0, 1]), np.sqrt(beta[0] * pr[0, 2]), np.sqrt(beta[1] * pr[1, 1]), np.sqrt(beta[1] * pr[1, 2])]) / np.sqrt(2)
nu = 5


def fvec(t):
    return fscal(t) * wgt[:, None]


JJ = (int(sys.argv[10]) if len(sys.argv) > 10 else 1, int(sys.argv[11]) if len(sys.argv) > 11 else 1)


def make_xi(J):
    x = np.zeros(5); x[0] = np.sqrt(2)
    for m in range(2):
        if J[m]:
            x[1 + 2 * m + J[m] - 1] = np.sqrt(2) / np.sqrt(beta[m] * pr[m, J[m]])
    return x


xi = make_xi(JJ)
bb = 1 / 6.0
dl = 0.2


def PhiJ(z):
    """a smooth convex function of z=(z1,z2), a stand-in for (G.8): sum of tau^2 (sqrt(1+z^2/tau^2)-1) and a smooth maximum of z_m^2"""
    ta = 0.3
    e = np.exp((z ** 2 - 1) / dl)
    e0 = np.exp(-1 / dl)
    return (ta ** 2 * (np.sqrt(1 + z ** 2 / ta ** 2) - 1)).sum(0) + 2 * dl * (np.log(e0 + e.sum(0)) - np.log(3 * e0))


def gJ(G, al):
    return np.array([G[1 + 2 * m + JJ[m] - 1] / wgt[1 + 2 * m + JJ[m] - 1] / al if JJ[m] else 0 * al for m in range(2)])


n0 = np.log(s0)
s1 = s0 * np.exp(-3.0)
import os
kappa = float(os.environ.get("KAPPA", "0.1"))
A1 = K1 * A


def smoothstep(x):  # C^infty step 0->1 on [0,1]
    x = np.clip(x, 0, 1)
    with np.errstate(divide="ignore", over="ignore"):
        a = np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0.0)
        b = np.where(x < 1, np.exp(-1 / np.maximum(1 - x, 1e-300)), 0.0)
    return a / (a + b)


# Psi: odd, Psi(p)=p for |p|<=A, Psi'=1-step((|p|-A)/A) : then |Psi|<=2A
GLx, GLw = np.polynomial.legendre.leggauss(24)


def Psip(p):
    return 1 - smoothstep((np.abs(p) - A) / (A * width))


def Psi(p):
    ap = np.abs(p)
    ex = np.clip(ap - A, 0, A * width)
    # integral of Psip from A to A+ex
    q = (ex[..., None] * (GLx + 1) / 2)
    I = (Psip(A + q) * GLw).sum(-1) * ex / 2
    return np.sign(p) * (np.minimum(ap, A) + I)


def eta(u):
    return 1 - smoothstep((np.abs(u) / A1 - 0.5) / 0.5)


def etap(u):
    h = 1e-5 * A1
    return (eta(u + h) - eta(u - h)) / (2 * h)


def solve_forward(t, Smax):
    lam0, v0 = data(t)
    c0 = lam0 ** -0.5

    def fc(s, c):
        return 0.5 * c * (D2 @ c) - (D1 @ c) ** 2

    def jc(s, c):
        return 0.5 * np.diag(D2 @ c) + 0.5 * c[:, None] * D2 - 2 * (D1 @ c)[:, None] * D1

    solc = solve_ivp(fc, (0, Smax), c0, method="Radau", jac=jc, rtol=RT, atol=AT, dense_output=True)
    C = solc.sol

    def lin(b2, b1, src=None):
        def f(s, x):
            c = C(s)
            cp = D1 @ c
            r = b2 * c * (D2 @ x) + b1 * cp * (D1 @ x)
            if src is not None:
                r = r + src(s, c, cp)
            return r

        def jac(s, x):
            c = C(s)
            cp = D1 @ c
            return b2 * c[:, None] * D2 + b1 * cp[:, None] * D1

        return f, jac

    out = {"c": C}
    f, j = lin(0.5, -1.5)
    out["v"] = solve_ivp(f, (0, Smax), v0, method="Radau", jac=j, rtol=RT, atol=AT, dense_output=True).sol
    f, j = lin(1.0, -2.0)
    fv = fvec(t)
    out["h"] = [solve_ivp(f, (0, Smax), fv[i], method="Radau", jac=j, rtol=RT, atol=AT, dense_output=True).sol for i in range(nu)]
    f, j = lin(1.0, -2.0, src=lambda s, c, cp: -2 * cp)
    out["x"] = solve_ivp(f, (0, Smax), np.zeros(N), method="Radau", jac=j, rtol=RT, atol=AT, dense_output=True).sol

    def fields(s):
        c = C(s)
        h = np.array([q(s) for q in out["h"]])
        G = (D1 @ h.T).T
        al = 1 + D1 @ out["x"](s)
        Q = (G ** 2).sum(0) / al
        return c, h, G, al, Q

    def fq(s, q):
        c, h, G, al, Q = fields(s)
        cp = D1 @ c
        return D1 @ (c * (D1 @ q)) - 2 * (D1 @ (cp * q)) - 24 * (q - Q) / s

    def jq(s, q):
        c = C(s)
        cp = D1 @ c
        return D1 @ (c[:, None] * D1) - 2 * (D1 @ np.diag(cp)) - 24 / s * np.eye(N)

    q0 = fields(s1)[4]
    out["qb"] = solve_ivp(fq, (s1, Smax), q0, method="Radau", jac=jq, rtol=RT, atol=AT, dense_output=True).sol

    def phiJ(s):
        c, h, G, al, Q = fields(s)
        return al * PhiJ(gJ(G, al))

    def fqp(s, q):
        c = C(s)
        cp = D1 @ c
        return D1 @ (c * (D1 @ q)) - 2 * (D1 @ (cp * q)) - 24 * (q - phiJ(s)) / s

    out["phi"] = phiJ
    out["phib"] = solve_ivp(fqp, (s1, Smax), phiJ(s1), method="Radau", jac=jq, rtol=RT, atol=AT, dense_output=True).sol
    out["fields"] = fields
    return out


def Fu(u, al, ph, Qs):
    return eta(u) * al * Psi(ph) + 0.5 * kappa * u * Qs


def u_of_P(P, al, ph, Qs):
    """solve F(u)+u = P pointwise (contraction, |Theta|<=1/8)"""
    u = P - al * Psi(ph)
    base = al * Psi(ph)
    for _ in range(100):
        un = u - (Fu(u, al, ph, Qs) + u - P) / (1 + etap(u) * base + 0.5 * kappa * Qs)
        if np.max(np.abs(un - u)) < 1e-15:
            u = un
            break
        u = un
    return u


def solve_law(t, fw, S):
    def coef(s):
        c, h, G, al, Q = fw["fields"](s)
        ph = (xi @ G) / al
        return c, al, ph, 0.5 * (Q + fw["qb"](s)) + bb * (fw["phi"](s) + fw["phib"](s))

    def rhs(sig, U):
        s = -sig
        c, al, ph, Qs = coef(s)
        cp = D1 @ c
        P = D1 @ U
        u = u_of_P(P, al, ph, Qs)
        F = P - u
        return c * (D2 @ U) - 2 * c * (D1 @ F) + 2 * cp * F

    def jac(sig, U):
        s = -sig
        c, al, ph, Qs = coef(s)
        cp = D1 @ c
        P = D1 @ U
        u = u_of_P(P, al, ph, Qs)
        Th = etap(u) * al * Psi(ph) + 0.5 * kappa * Qs
        dF = (Th / (1 + Th))[:, None] * D1
        return c[:, None] * D2 - 2 * c[:, None] * (D1 @ dF) + 2 * cp[:, None] * dF

    c, h, G, al, Q = fw["fields"](S)
    U0 = xi @ h
    return solve_ivp(rhs, (-S, -s0), U0, method="Radau", jac=jac, rtol=RT, atol=AT, dense_output=True, max_step=S / 20).sol


S = 1.0
tt = [t0 - 2 * dt, t0 - dt, t0, t0 + dt, t0 + 2 * dt]
wt = np.array([1, -8, 0, 8, -1]) / (12 * dt)
T00 = time.time()
fw = [solve_forward(t, S) for t in tt]
law = [solve_law(tt[i], fw[i], S) for i in range(5)]
print(f"N={N} A={A} K1={K1} kappa={kappa} seed={seed} J={JJ} s0={s0} etab={etab:.3f}; solved in {time.time()-T00:.0f} s", flush=True)
c, h, G, al, Q = fw[2]["fields"](S / 2)
print("max|phat_J| at S/2:", round(np.abs(xi @ G / al).max(), 5), "<= A/2 =", A / 2)


def everything(s, with_law=True):
    L = [fw[i]["fields"](s) for i in range(5)]
    late = s >= s1 * (1 - 1e-12)
    qb = [fw[i]["qb"](s) if late else np.zeros(N) for i in range(5)]
    pb = [fw[i]["phib"](s) if late else np.zeros(N) for i in range(5)]
    p = [fw[i]["phi"](s) for i in range(5)]
    v = fw[2]["v"](s)
    vp = D1 @ v
    c, h, G, al, Q = L[2]
    dd = lambda arr: sum(wt[i] * np.asarray(arr[i]) for i in range(5)) + v * (D1 @ np.asarray(arr[2]).T).T
    W = s / c
    lam = c ** -2
    Gd, ald, Qd = dd([x[2] for x in L]), dd([x[3] for x in L]), dd([x[4] for x in L])
    qbd, pd, pbd = dd(qb), dd(p), dd(pb)
    r = dict(W=W, lam=lam, c=c, al=al, v=v, vp=vp)
    r["Sig0"] = vp ** 2 + (Gd ** 2).sum(0) + ald ** 2
    r["en"] = np.array([np.mean(W * vp ** 2), np.mean(W * r["Sig0"]), np.mean(W * qbd ** 2), np.mean(W * pd ** 2), np.mean(W * pbd ** 2)])
    # (G.21)
    g = gJ(G, al)
    hh = 1e-5
    gr = np.array([(PhiJ(g + hh * np.array([[1.0], [0.0]])) - PhiJ(g - hh * np.array([[1.0], [0.0]]))) / (2 * hh),
                   (PhiJ(g + hh * np.array([[0.0], [1.0]])) - PhiJ(g - hh * np.array([[0.0], [1.0]]))) / (2 * hh)])
    dG = np.array([Gd[1 + 2 * m + JJ[m] - 1] / wgt[1 + 2 * m + JJ[m] - 1] if JJ[m] else 0 * al for m in range(2)])
    r["G21"] = np.abs(pd - (PhiJ(g) - (gr * g).sum(0)) * ald - (gr * dG).sum(0)).max()
    QJ, QbJ = 0.5 * Q + bb * p[2], 0.5 * qb[2] + bb * pb[2]
    if late:
        r["order"] = min(QJ.min(), (QbJ - QJ).min(), (al - QbJ).min())
    if with_law:
        QQ = [0.5 * (L[i][4] + qb[i]) + bb * (p[i] + pb[i]) for i in range(5)]
        U = [law[i](-s) for i in range(5)]
        P = [D1 @ x for x in U]
        ph = [xi @ L[i][2] / L[i][3] for i in range(5)]
        us = [u_of_P(P[i], L[i][3], ph[i], QQ[i]) for i in range(5)]
        T = [U[i] - xi @ L[i][1] for i in range(5)]
        SF = [P[i] - us[i] - xi @ L[i][2] for i in range(5)]
        om, ud, Fd = dd(T), dd(us), dd(SF)
        u, F, phh = us[2], SF[2], ph[2]
        e = ud + 0.75 * vp * F + 0.25 * vp * u
        H = Fd + 0.25 * vp * F + 0.75 * vp * u
        Y0 = (eta(u) * Psi(phh) - phh) * ald + (eta(u) * Psip(phh) - 1) * (xi @ Gd - phh * ald) + 0.25 * kappa * u * (Qd + qbd)
        Th = etap(u) * al * Psi(phh) + 0.5 * kappa * QQ[2]
        r["Yid"] = np.abs(Fd - Th * ud - Y0 - 0.5 * kappa * bb * u * (pd + pbd)).max()
        r["Yold"] = np.abs(Fd - Th * ud - Y0 - 0.25 * kappa * u * (Qd + qbd)).max()
        r["law"] = np.array([np.mean(W * e ** 2), np.mean(W * H ** 2), np.mean(W * (Y0 ** 2 + vp ** 2 * (F ** 2 + u ** 2))), np.mean(W * (pd ** 2 + pbd ** 2))])
        r["om2"] = np.mean(lam * om ** 2)
        r["phmax"], r["umax"], r["Upmax"], r["Thmax"] = np.abs(phh).max(), np.abs(u).max(), np.abs(P[2]).max(), np.abs(Th).max()
    return r


def gl(a, b, m, f):
    x, w = np.polynomial.legendre.leggauss(m)
    return (b - a) / 2 * sum(w[i] * f(a + (b - a) * (x[i] + 1) / 2) for i in range(m))


Lam = data(t0)[0].mean()
nmax = np.log(S)
E = 0
cells = np.linspace(np.log(s1), nmax, 11)
for a, b in zip(cells[:-1], cells[1:]):
    E = E + gl(a, b, 10, lambda n: everything(np.exp(n), False)["en"])
print("int_{n1}^{log S} int W (v'^2, Sigma_0^2, (D_t barQ)^2, dphi_J^2, dbarphi_J^2) / Lambda =", np.round(E / Lam, 5))
ns = np.linspace(np.log(s1) + 1e-9, nmax, 25)
print("min over the grid of Q_J, barQ_J-Q_J, alpha-barQ_J:", f"{min(everything(np.exp(n), False)['order'] for n in ns):.2e}",
      ";  max residual of (G.21):", f"{max(everything(np.exp(n), False)['G21'] for n in ns):.1e}")
rr = [everything(np.exp(n)) for n in np.linspace(n0, 0, 12)]
print("max|phat_J| =", round(max(r["phmax"] for r in rr), 4), " A =", A, "; max|u| =", f"{max(r['umax'] for r in rr):.3e}", "; max|Theta| =", f"{max(r['Thmax'] for r in rr):.3f}",
      "; max|U'| =", round(max(r["Upmax"] for r in rr), 4))
for nst in [n0, n0 + 0.5, n0 + 1.0, n0 + 2.0]:
    cells = np.linspace(nst, nmax, 13)
    I = 0
    for a, b in zip(cells[:-1], cells[1:]):
        I = I + gl(a, b, 8, lambda n: everything(np.exp(n))["law"])
    r = everything(np.exp(nst))
    print(f"n*-n0={nst-n0:.2f}: int lam om^2 = {r['om2']:.10e}; 2 intW e^2 = {2*I[0]:.10e}; 2 intW H^2 = {2*I[1]:.10e}; defect of (16.2) = {r['om2']+2*I[0]-2*I[1]:.1e};"
          f" 32*first integral = {32*I[2]:.3e}; residual of D_tF=Theta D_tu+Y_J: {r['Yid']:.1e} (with the old Y instead: {r['Yold']:.1e})", flush=True)
