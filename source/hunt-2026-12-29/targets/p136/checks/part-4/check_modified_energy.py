# Numerical sanity check (floating point) of the identity
#   d/dt (W + eta E_4) = eta^2 {E_4, H_4}      (F = 0)
# for the cubic system on a generic torus, truncated to a small box, and of the size of g/Omega.
import numpy as np, itertools
rng = np.random.default_rng(1)
G = np.array([[1.0, 0.3371], [0.3371, 1.6180339]])
R = 2
pts = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1)]
idx = {p: i for i, p in enumerate(pts)}
om = np.array([np.array(p) @ G @ np.array(p) for p in pts])
s, Th = 3.0, 1.5
w = np.maximum(om, Th)**s - Th**s
lam = -0.7; eta = 0.05
quads = []
for i, p in enumerate(pts):
    for j, q in enumerate(pts):
        for k, r in enumerate(pts):
            t = (p[0] + q[0] - r[0], p[1] + q[1] - r[1])
            if t in idx: quads.append((i, j, k, idx[t]))
quads = np.array(quads)
n1, n2, m1, m2 = quads.T
Om = om[n1] + om[n2] - om[m1] - om[m2]
g = w[n1] + w[n2] - w[m1] - w[m2]
P = np.array(pts)
form = 2 * np.einsum('ia,ab,ib->i', P[n1] - P[m1], G, P[n1] - P[m2])
print("identity Omega = 2<G(n1-m1), n1-m2>:", np.abs(Om - form).max())
triv = (n1 == m1) | (n1 == m2)
print("nontrivial quadruples with |Omega|<1e-9:", np.sum(~triv & (np.abs(Om) < 1e-9)), " g on trivial ones:", np.abs(g[triv]).max())
coef = np.where(triv, 0.0, g / np.where(triv, 1.0, Om))
def dH4bar(v):   # d/d conj(v_l) of (lam/2) sum v v cv cv
    out = np.zeros(len(v), complex)
    np.add.at(out, m1, (lam / 2) * v[n1] * v[n2] * v[m2].conj())
    np.add.at(out, m2, (lam / 2) * v[n1] * v[n2] * v[m1].conj())
    return out
def rhs(v): return -1j * (om * v + eta * dH4bar(v))
def E4(v): return ((lam / 2) * np.sum(coef * v[n1] * v[n2] * v[m1].conj() * v[m2].conj()))
def W(v): return np.sum(w * np.abs(v)**2)
def dE4(v):
    db = np.zeros(len(v), complex); d = np.zeros(len(v), complex)
    np.add.at(db, m1, (lam / 2) * coef * v[n1] * v[n2] * v[m2].conj())
    np.add.at(db, m2, (lam / 2) * coef * v[n1] * v[n2] * v[m1].conj())
    np.add.at(d, n1, (lam / 2) * coef * v[n2] * v[m1].conj() * v[m2].conj())
    np.add.at(d, n2, (lam / 2) * coef * v[n1] * v[m1].conj() * v[m2].conj())
    return d, db
v = (rng.normal(size=len(pts)) + 1j * rng.normal(size=len(pts))) * np.exp(-0.5 * np.sqrt(om))
h = 1e-5
def step(v, h):
    k1 = rhs(v); k2 = rhs(v + h / 2 * k1); k3 = rhs(v + h / 2 * k2); k4 = rhs(v + h * k3)
    return v + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
vp, vm = step(v, h), step(v, -h)
lhsW = (W(vp) - W(vm)) / (2 * h)
lhs = ((W(vp) + eta * E4(vp)) - (W(vm) + eta * E4(vm))) / (2 * h)
d, db = dE4(v); hb = dH4bar(v)
br = -1j * np.sum(d * hb - db * hb.conj())     # {E4,H4} = -i sum (d_v E4 d_cv H4 - d_cv E4 d_v H4)
print("E4 imaginary part:", abs(E4(v).imag))
print("dW/dt =", lhsW, "  d(W+eta E4)/dt =", lhs.real, "  eta^2 {E4,H4} =", eta**2 * br.real)
