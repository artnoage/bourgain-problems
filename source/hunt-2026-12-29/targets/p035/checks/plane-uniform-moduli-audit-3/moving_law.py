"""Numerical solution of the complete law of [V], Part 5, for smooth moving data with crossing strands (period 1).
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


nu = 3
coef = rng.normal(size=(nu, 4, 2))
frq = rng.uniform(-3, 3, size=(nu, 4))


def fvec(t):
    out = np.zeros((nu, N))
    for i in range(nu):
        for j in range(4):
            k = j + 1
            out[i] += coef[i, j, 0] * np.cos(2 * np.pi * k * yg + frq[i, j] * t) / (2 * np.pi * k)
            out[i] += coef[i, j, 1] * np.sin(2 * np.pi * k * yg - frq[i, j] * t) / (2 * np.pi * k)
    return out * scale


scale = 1.0
mx = 0
for t in np.linspace(0, 1, 41):
    f = fvec(t)
    mx = max(mx, np.sqrt(((D1 @ f.T) ** 2).sum(1)).max())
    df = (fvec(t + 1e-4) - fvec(t - 1e-4)) / 2e-4
    mx = max(mx, np.sqrt((df ** 2).sum(0)).max())
scale = 1.0 / mx
xi = rng.normal(size=nu)
xi *= xin / np.linalg.norm(xi)

n0 = np.log(s0)
s1 = s0 * np.exp(-3.0)
kappa = 0.1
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
        return c, al, ph, Q + fw["qb"](s)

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
fw = [solve_forward(t, S * 1.0) for t in tt]
print("forward done", round(time.time() - T00, 1), "s", flush=True)
# check S: |phat| <= A/2 for s>=S/2
c, h, G, al, Q = fw[2]["fields"](S / 2)
print("max|phat| at S/2:", np.abs(xi @ G / al).max(), " A/2 =", A / 2)
law = [solve_law(tt[i], fw[i], S) for i in range(5)]
print("law done", round(time.time() - T00, 1), "s", flush=True)


def at(i, s):
    c, h, G, al, Q = fw[i]["fields"](s)
    qb = fw[i]["qb"](s) if s >= s1 else np.zeros(N)
    return c, h, G, al, Q, qb


def everything(s, with_law=True):
    L = [at(i, s) for i in range(5)]
    v = fw[2]["v"](s)
    d = lambda idx: sum(wt[i] * np.asarray(L[i][idx]) for i in range(5))
    c, h, G, al, Q, qb = L[2]
    lam = c ** -2
    lamt = sum(wt[i] * L[i][0] ** -2 for i in range(5))
    vp = D1 @ v
    r = {}
    r["cont"] = np.abs(lamt + D1 @ (v * lam)).max()
    r["vmax"] = np.abs(v).max()
    Gd = d(2) + v * (D1 @ G.T).T
    ald = d(3) + v * (D1 @ al)
    Qd = d(4) + v * (D1 @ Q)
    qbd = d(5) + v * (D1 @ qb)
    W = s / c
    r.update(vp=vp, Gd=Gd, ald=ald, Qd=Qd, qbd=qbd, W=W, c=c, lam=lam, al=al, G=G, qb=qb, Q=Q, v=v)
    r["Sig0"] = vp ** 2 + (Gd ** 2).sum(0) + ald ** 2
    if with_law:
        U = [law[i](-s) for i in range(5)]
        P = [D1 @ x for x in U]
        ph = [xi @ L[i][2] / L[i][3] for i in range(5)]
        us = [u_of_P(P[i], L[i][3], ph[i], L[i][4] + L[i][5]) for i in range(5)]
        Tq = [U[i] - xi @ L[i][1] for i in range(5)]
        SF = [P[i] - us[i] - xi @ L[i][2] for i in range(5)]
        dd = lambda arr: sum(wt[i] * arr[i] for i in range(5)) + v * (D1 @ arr[2])
        om = dd(Tq)
        ud = dd(us)
        Fd = dd(SF)
        r.update(om=om, u=us[2], F=SF[2], T=Tq[2])
        e = ud + 0.75 * vp * SF[2] + 0.25 * vp * us[2]
        H = Fd + 0.25 * vp * SF[2] + 0.75 * vp * us[2]
        r["e2"] = np.mean(W * e ** 2)
        r["H2"] = np.mean(W * H ** 2)
        r["om2"] = np.mean(lam * om ** 2)
        phh = ph[2]
        u = us[2]
        Y = (eta(u) * Psi(phh) - phh) * ald + (eta(u) * Psip(phh) - 1) * (xi @ Gd - phh * ald) + 0.5 * kappa * u * (Qd + qbd)
        r["Yid"] = np.abs(Fd - (etap(u) * al * Psi(phh) + 0.5 * kappa * (Q + qb)) * ud - Y).max()
        r["rhs22"] = np.mean(W * (Y ** 2 + vp ** 2 * (SF[2] ** 2 + u ** 2)))
        r["phmax"] = np.abs(phh).max()
    return r


def gl(a, b, m, f):
    x, w = np.polynomial.legendre.leggauss(m)
    return (b - a) / 2 * sum(w[i] * f(a + (b - a) * (x[i] + 1) / 2) for i in range(m))


# Lemma 17, 18, 20
Lam = data(t0)[0].mean()
nmin = np.log(1e-7)
nmax = np.log(S)
cells = np.linspace(nmin, nmax, 13)
Ev = Es = 0.0
for a, b in zip(cells[:-1], cells[1:]):
    r = gl(a, b, 10, lambda n: (lambda q: np.array([np.mean(q["W"] * q["vp"] ** 2), np.mean(q["W"] * q["Sig0"])]))(everything(np.exp(n), False)))
    Ev += r[0]
    Es += r[1]
Eq = 0.0
cells = np.linspace(np.log(s1), nmax, 9)
for a, b in zip(cells[:-1], cells[1:]):
    Eq += gl(a, b, 10, lambda n: np.mean(everything(np.exp(n), False)["W"] * everything(np.exp(n), False)["qbd"] ** 2))
lam0, v0 = data(t0)
vS = fw[2]["v"](S)
lS = fw[2]["c"](S) ** -2
print(f"Lambda={Lam:.6f}  mass at S={lS.mean():.6f}")
print(f"Lemma 17: max over s of |continuity residual| = {max(everything(np.exp(n), False)['cont'] for n in np.linspace(-14, 0, 15)):.2e}")
print(f"          max|v| = {max(everything(np.exp(n), False)['vmax'] for n in np.linspace(-14, 0, 15)):.4f}, max|v0|={np.abs(v0).max():.4f}")
print(f"          int int W v'^2 = {Ev:.8f};  int lam0 v0^2 - int lam_S v_S^2 = {np.mean(lam0*v0**2)-np.mean(lS*vS**2):.8f}  (exact identity; <= Lambda)")
print(f"Lemma 18: int int W Sigma_0^2 = {Es:.4f} = {Es/Lam:.3f} Lambda")
print(f"Lemma 20: int int W (D_t Qbar)^2 = {Eq:.4f} = {Eq/Lam:.4f} Lambda")

# Prop 21, Thm 22
print("max |phat| over n (should exceed A for a nontrivial test):", max(everything(np.exp(n))["phmax"] for n in np.linspace(n0, 0, 8)), " A =", A)
for nst in [n0, n0 + 0.5, n0 + 1.0, n0 + 2.0]:
    cells = np.linspace(nst, nmax, 13)
    I = np.zeros(3)
    for a, b in zip(cells[:-1], cells[1:]):
        I += gl(a, b, 8, lambda n: (lambda q: np.array([q["e2"], q["H2"], q["rhs22"]]))(everything(np.exp(n))))
    r = everything(np.exp(nst))
    print(f"n*-n0={nst-n0:.2f}: int lam om^2 = {r['om2']:.10e}; 2 int W e^2 = {2*I[0]:.10e}; 2 int W H^2 = {2*I[1]:.10e};"
          f" defect of (16.2) = {r['om2']+2*I[0]-2*I[1]:.2e};  16*rhs(16.3) = {16*I[2]:.4e};  max|u| = {np.abs(r['u']).max():.4e}; D_tF=Th D_tu+Y residual {r['Yid']:.1e}")
