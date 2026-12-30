"""Formula (5.2): on a simulated orbit H=F_2^q (phases Psi_a = omega(Phi(G(y+a/2))) + A tanh G'(...) as in the construction)
the energy sum over ordered quadruples a1+a2+a3+a4=0 with a_i = a, i=1..4, is compared with C4*kappa*e(Psi_a) (here C4*kappa=1),
e(psi)=pi(1+xi^2)^2 (m1+m2+m3+m4)(xi).  Cot-clusters."""
import numpy as np
from math import pi
rng = np.random.default_rng(5)
q = 12; N = 1 << q
# ---- phases with law mu:  M(psi)=(1+cos(3psi)/2)/(2pi), cdf u = (psi + sin(3psi)/6)/(2pi)
grid = np.linspace(-pi, pi, 200001); cdf = (grid + np.sin(3 * grid) / 6) / (2 * pi) + .5
def wht(v):
    v = v.astype(float).copy(); h = 1
    while h < len(v):
        w = v.reshape(-1, 2, h); v = np.stack([w[:, 0] + w[:, 1], w[:, 0] - w[:, 1]], 1).reshape(-1); h *= 2
    return v
def gadget(q):
    n = 1 << (q - 1); g = wht(rng.standard_normal(n)) / np.sqrt(n); G = np.empty(2 * n); G[0::2] = g; G[1::2] = -g; return G
from math import erf
Phi = np.vectorize(lambda x: .5 * (1 + erf(x / 2 ** .5)))
u = Phi(gadget(q)); Psi = np.interp(u, cdf, grid)
xi = 1 / np.tan(Psi)
# ---- the 1D profiles (same formulas as Lemma 4.1), fine grid
h = 0.002; L = 6.0
X = np.arange(-round(L / h), round(L / h) + 1) * h; n = len(X)
def bump(x):
    y = np.zeros_like(x); k = np.abs(x) < 1; y[k] = np.exp(-1 / (1 - x[k] ** 2)); return y
from numpy.fft import rfft, irfft
def conv(f, g):
    m = 2 * n; s = irfft(rfft(f, m) * rfft(g, m), m) * h; return s[n // 2:n // 2 + n]
r = bump(X / .5); r /= r.sum() * h
wgt = pi * (1 + X ** 2) ** 2
a = np.where(np.abs(X) <= 2, np.sin(pi * X / 2) - 1.3 * np.sin(pi * X) + .7 * np.sin(1.5 * pi * X), 0)
beta = np.where(np.abs(X) <= 2, np.sin(pi * X / 2), 0); lin = lambda f: (X * f / wgt).sum() * h
a -= beta * lin(a) / lin(beta); a /= np.abs(a).max(); at = a / wgt
atp = np.maximum(at, 0); hh = conv(conv(at, r), r); hh = .5 * (hh - hh[::-1]); I = np.cumsum(hh) * h; I = .5 * (I + I[::-1]); I[np.abs(X) > 3] = 0
R0 = 1.1 * np.abs(I).max() * np.where(np.abs(X) <= 3, 1, np.where(np.abs(X) >= 4, 0, .5 * (1 + np.cos(pi * (np.abs(X) - 3)))))
Bp = I + R0; Bm = R0; b0 = R0.sum() * h
eps = .25
rho = np.zeros(n); k = (X > eps) & (X < 2 * eps); rho[k] = np.exp(-1 / (1 - ((X[k] - 1.5 * eps) / (.5 * eps)) ** 2)); rho /= rho.sum() * h
qq = np.where(rho > 0, rho / (2 * b0 * np.where(X == 0, 1, X)), 0)
f = lambda tab, x: np.interp(x, X, tab, left=0, right=0)
c = (np.where(rho > 0, rho / (2 * np.where(X == 0, 1, X)), 0)).sum() * h
half = np.where(rho > 0, rho / (2 * np.where(X == 0, 1, X)), 0)
m1 = atp + c * Bp; m2 = r * atp.sum() * h + conv(Bp, half[::-1]); m3 = r * atp.sum() * h + c * Bm; m4 = conv(conv(atp, r), r)[::-1] + conv(Bm, half)
e_cont = wgt * (m1 + m2 + m3 + m4)
print("sup |e(psi)-e(-psi)-a| =", np.abs(e_cont - e_cont[::-1] - a).max(), " sup e =", e_cont.max())
delta = .3
tau = lambda t: np.maximum(1 - np.abs(t), 0)
def m3d(x1, x2, x3): return f(atp, x1) * f(r, x2) * f(r, x3) + f(Bp, x1) * f(Bm, x3) * f(qq, -x1 - x2)
dens = pi * (1 + xi ** 2)
A = np.arange(N)
# sites with |xi|<=5 only matter
S = A[np.abs(xi) <= 5]
def total(a):
    tot = []
    x = xi[a]
    for i in range(4):
        # two free sites p,q in S ; the fourth is a^p^q
        acc = 0.
        for blk in np.array_split(S, 16):
            P, Q = np.meshgrid(blk, S, indexing='ij'); R = a ^ P ^ Q
            xp, xq, xr = xi[P], xi[Q], xi[R]
            if i == 0: v = m3d(np.full_like(xp, x), xp, xq); s = x + xp + xq + xr
            if i == 1: v = m3d(xp, np.full_like(xp, x), xq); s = x + xp + xq + xr
            if i == 2: v = m3d(xp, xq, np.full_like(xp, x)); s = x + xp + xq + xr
            if i == 3: v = m3d(xp, xq, xr); s = x + xp + xq + xr
            acc += (v * dens[P] * dens[Q] * dens[R] * tau(s / delta) / delta).sum()
        tot.append(acc / N ** 2 * dens[a] * (1 + x * x))
    return tot
sm4 = conv(m4, np.where(np.abs(X) < delta, tau(X / delta) / delta, 0))
print("site   Psi_a    xi_a     e_a (sum over quadruples)   e(Psi_a) (Lemma 4.1)   the four parts i=1..4 : sum | continuum (m4 smoothed)")
chosen = [a for a in rng.permutation(S) if abs(xi[a]) < 4.6][:12]
err = []
for a0 in chosen:
    t = total(a0); w = pi * (1 + xi[a0] ** 2) ** 2
    ct = [w * f(mm, xi[a0]) for mm in (m1, m2, m3, sm4)]
    err.append(sum(t) - sum(ct))
    print(f"{a0:5d} {Psi[a0]:7.3f} {xi[a0]:7.3f}  {sum(t):9.3f}  {f(e_cont, xi[a0]):9.3f}   " + " ".join(f"{p:7.2f}|{c_:7.2f}" for p, c_ in zip(t, ct)))
print("rms deviation", np.sqrt(np.mean(np.square(err))))
