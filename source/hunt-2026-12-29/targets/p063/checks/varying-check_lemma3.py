"""Direct numerical test of Lemma 3 (main term versus the form), of inequality (A) in the second derivation,
and exact check of the 4x4 Jacobian in Wang's Lemma 3.2 written for a general pair (i,j).  Sanity checks only."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np
import sympy as sp

e = lambda t: np.exp(2j * np.pi * t)

# ---------- curve, weight, functions
alpha = lambda y: y**2
dalpha = lambda y: 2 * y
lo, hi = 0.65, 1.15  # alpha' in [1.3,2.3]
w = lambda y: np.where((y > lo) & (y < hi), np.exp(1 - 1 / np.maximum(1e-9, 1 - ((2 * y - lo - hi) / (hi - lo)) ** 2)), 0.0)

lam = 6.0
# resonant-ish test functions: frequencies near (1, -alpha'(y0), alpha'(y0)-1)*lam/2.3 with chirps
y0 = 0.9
f0 = lam / 2.3
F = [
    lambda x: np.exp(-((x - 0.9) ** 2) / 0.5) * e(f0 * (x - 0.9) + 0.6 * (x - 0.9) ** 2),
    lambda x: np.exp(-((x - 0.9) ** 2) / 0.6) * e(-f0 * dalpha(y0) * (x - 0.9) - 0.3 * (x - 0.9) ** 2),
    lambda x: np.exp(-(x**2) / 0.4) * e(f0 * (dalpha(y0) - 1) * x),
]
kap = [lambda y: np.ones_like(y), lambda y: -dalpha(y), lambda y: dalpha(y) - 1]
pi = [lambda x, y: x + alpha(y), lambda x, y: x + y, lambda x, y: x]

x = np.linspace(-2.6, 2.6, 521)
dx = x[1] - x[0]
y = np.linspace(lo, hi, 161)
dy = y[1] - y[0]
X, Y = np.meshgrid(x, y, indexing="ij")
form = (F[0](X + alpha(Y)) * F[1](X + Y) * F[2](X) * w(Y)).sum() * dx * dy
nrm = [np.sqrt((np.abs(g(np.linspace(-6, 6, 4001))) ** 2).sum() * 12 / 4000) for g in F]
print("form =", form, "  norms", [round(float(v), 3) for v in nrm])

# ---------- theta, c(beta)
s = np.linspace(-1, 1, 121)
ds = s[1] - s[0]
th = lambda z: np.where(np.abs(z) < 1, np.exp(-1 / np.maximum(1e-9, 1 - z**2)), 0.0)
tt = np.linspace(-2, 2, 401)
dt = tt[1] - tt[0]
S, T = np.meshgrid(s, tt, indexing="ij")
c = lambda b: (th(S + b * T) * th(S + T) * th(S)).sum() * ds * dt


def main_term(r):
    zmax = 2.3 * r * lam + 5.0
    z = np.linspace(-zmax, zmax, 321)
    dz = z[1] - z[0]
    tot = 0.0
    for yy in y:
        if w(np.array(yy)) == 0:
            continue
        prod = np.ones((x.size, z.size), complex)
        for i in range(3):
            p = pi[i](x, yy)
            M = F[i](p[:, None] + r * s[None, :]) * th(s)[None, :]
            E = np.exp(-2j * np.pi * np.outer(s, kap[i](np.array(yy)) * z)) * ds
            prod *= M @ E
        tot += w(np.array(yy)) / c(dalpha(yy)) * prod.sum() * dz * dx * dy
    return tot


prev = None
for r in (0.4, 0.2, 0.1, 0.05):
    m = main_term(r)
    err = abs(m - form)
    print(f"r={r:5.3f}  main term={m:.6f}  |main-form|={err:.2e}  bound shape (1+lam r)*omega(2r)+mod w ~ {(1+lam*r)*4*r:.2f}" + ("" if prev is None else f"  ratio {prev/err:.2f}"))
    prev = err

# ---------- inequality (A): |form|^2 <= ||F^k||^2 (|I|+r) * int int (1/M) int (1-|t|/M) G conj G
rng = np.random.default_rng(3)
for trial in range(4):
    a = rng.normal(size=(3, 6)) + 1j * rng.normal(size=(3, 6))
    fr = rng.uniform(-8, 8, size=(3, 6))
    H = [lambda u, i=i: np.exp(-(u - 0.5) ** 2) * (a[i][:, None] * e(fr[i][:, None] * u.ravel()[None, :])).sum(0).reshape(u.shape) for i in range(3)]
    k = trial % 3
    i, j = [q for q in range(3) if q != k]
    off = [alpha(y), y, 0 * y]
    xx = np.linspace(-4, 5, 1801)
    dxx = xx[1] - xx[0]
    G = H[i](xx[:, None] + (off[i] - off[k])[None, :]) * H[j](xx[:, None] + (off[j] - off[k])[None, :]) * w(y)[None, :]
    lhs = abs((H[k](xx[:, None]) * G).sum() * dxx * dy) ** 2
    nk = (np.abs(H[k](xx)) ** 2).sum() * dxx
    for mr in (4, 16, 48):  # window r = mr*dy
        r = mr * dy
        W = np.maximum(0, r - np.abs(y[:, None] - y[None, :])) / r**2
        rhs = nk * (hi - lo + r) * (np.einsum("xa,ab,xb->", G, W, G.conj()).real) * dxx * dy * dy
        assert lhs <= rhs * (1 + 1e-6), (trial, mr, lhs, rhs)
print("(A) holds in all random trials")

# ---------- Jacobian of (p1,p2,q1,q2) -> (pi_k(p_a,q_b)), rows (11),(12),(21),(22)
P = sp.symbols("P11 P12 P21 P22")
Q = sp.symbols("Q11 Q12 Q21 Q22")
J = sp.Matrix([[P[0], 0, Q[0], 0], [P[1], 0, 0, Q[1]], [0, P[2], Q[2], 0], [0, P[3], 0, Q[3]]])
d = sp.expand(J.det())
print("det =", d)
assert sp.expand(d - (P[0] * P[3] * Q[1] * Q[2] - P[1] * P[2] * Q[0] * Q[3])) == 0 or sp.expand(d + (P[0] * P[3] * Q[1] * Q[2] - P[1] * P[2] * Q[0] * Q[3])) == 0
al, k1, k2, k3 = sp.symbols("al k1 k2 k3")
# kappa_1 dpi_1 + kappa_2 dpi_2 + kappa_3 dpi_3 = 0
dxs, dys = sp.symbols("dx dy")
assert sp.expand(1 * (dxs + al * dys) + (-al) * (dxs + dys) + (al - 1) * dxs) == 0
print("sum kappa_i dpi_i = 0, so d pi_k/dp : d pi_k/dq = kappa_i : kappa_j; det = 0 <=> Phi(p1-q1)+Phi(p2-q2)=Phi(p1-q2)+Phi(p2-q1) (mod signs)")
