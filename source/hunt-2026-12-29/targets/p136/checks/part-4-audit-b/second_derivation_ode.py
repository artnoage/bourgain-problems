# Numerical test of the second derivation of the confinement estimate (AUDIT-PART-4-B.md, Section 4):
# for zdot = X_{eta h_0 + eta^2 h_1}(z), h_0 = lam M^2 - (lam/2)|J|^2, h_1 a real sum of resonant sextics,
#   (1/2)|J-J*|^2 |_0^t = (eta/lam) [h_1 - sum_{N*} rho_k h_1^k]_0^t + (eta^3/lam) int {sum_{N*} rho_k h_1^k , h_1}
#                         + i eta^2 int sum_{k not in N*} (k.J*) h_1^k .
# (for these h_0,h_1 there are no further terms.)  d=2, all |n|<=3, resonances S=0, N* defined by |k.J*|>12r.
import itertools
from collections import defaultdict
import numpy as np
rng = np.random.default_rng(7)
R = 3
pts = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1) if a * a + b * b <= R * R]
n = len(pts)
cls = defaultdict(list)
for t in itertools.combinations_with_replacement(range(n), 3):
    P = [pts[i] for i in t]
    cls[(sum(p[0] for p in P), sum(p[1] for p in P), sum(p[0] ** 2 for p in P),
         sum(p[0] * p[1] for p in P), sum(p[1] ** 2 for p in P))].append(t)
A = []; B = []
for L in cls.values():
    for a, b in itertools.combinations(L, 2):
        if not set(a) & set(b): A.append(a); B.append(b)
A = np.array(A); B = np.array(B)
m = len(A)
c = rng.normal(size=m) + 1j * rng.normal(size=m)
A2 = np.concatenate([A, B]); B2 = np.concatenate([B, A]); c2 = np.concatenate([c, c.conj()])
K = np.zeros((2 * m, n))
for i in range(2 * m):
    for x in A2[i]: K[i, x] -= 1
    for x in B2[i]: K[i, x] += 1
lam = 1.3; eta = 0.02


def mons(z): return c2 * np.prod(z[A2], axis=1) * np.prod(z.conj()[B2], axis=1)


def dbar(z, w=None):
    """d h/d zbar for h=sum w_k h_1^k with constant w"""
    zA = np.prod(z[A2], axis=1) * c2
    if w is not None: zA = zA * w
    zb = z.conj()[B2]
    out = np.zeros(n, complex)
    for t in range(3):
        o = [s for s in range(3) if s != t]
        np.add.at(out, B2[:, t], zA * zb[:, o[0]] * zb[:, o[1]])
    return out


def field(z):
    J = np.abs(z) ** 2
    return -1j * (eta * (2 * lam * J.sum() - lam * J) * z + eta ** 2 * dbar(z))


def rk4(z, h):
    k1 = field(z); k2 = field(z + h / 2 * k1); k3 = field(z + h / 2 * k2); k4 = field(z + h * k3)
    return z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


z = (rng.normal(size=n) + 1j * rng.normal(size=n)) * np.exp(-0.35 * np.array([np.hypot(*p) for p in pts]))
z /= np.sqrt((np.abs(z) ** 2).sum())
z *= 1.2
J0 = np.abs(z) ** 2
Js = J0 + rng.normal(size=n) * 0.002
r = 0.004
Ns = np.abs(K @ Js) > 12 * r


def rest_terms(z):
    J = np.abs(z) ** 2; h = mons(z); kJ = K @ J; kJs = K @ Js
    rho = np.where(Ns, kJs / np.where(Ns, kJ, 1), 0)
    G = h.sum() - (rho * h).sum()
    # {sum rho h, h_1} = -i sum_l (d_l G1 dbar_l h1 - dbar_l G1 d_l h1) ; G1,h1 real => = 2 Im( d_l G1 * dbar_l h1 )
    dG = dbar(z, rho)
    fac = np.where(Ns, -rho / np.where(Ns, kJ, 1), 0) * h
    dG = dG + (K.T @ fac) * z
    dh = dbar(z)
    br = 2 * np.imag(np.sum(dG.conj() * dh))
    far = (1j * (kJs * h)[~Ns].sum())
    return G, br, far


print("modes", n, "harmonics", 2 * m, "in N*:", int(Ns.sum()), " min |k.J| on N*:", np.abs((K @ J0)[Ns]).min())
T = 400.0; steps = 40000; h = T / steps
G0, b0, f0 = rest_terms(z)
Ib = 0.0; If = 0.0
prev = (b0, f0)
half0 = 0.5 * ((J0 - Js) ** 2).sum()
mx = 0
for s in range(steps):
    zm = rk4(z, h / 2); z1 = rk4(zm, h / 2)
    _, bm, fm = rest_terms(zm); G, b1, f1 = rest_terms(z1)
    Ib += h / 6 * (prev[0] + 4 * bm + b1); If += h / 6 * (prev[1] + 4 * fm + f1)
    prev = (b1, f1); z = z1
    if (s + 1) % 8000 == 0:
        J = np.abs(z) ** 2
        lhs = 0.5 * ((J - Js) ** 2).sum() - half0
        rhs = eta / lam * (G - G0) + eta ** 3 / lam * Ib + eta ** 2 * If
        print("t=%6.1f  lhs=%.12e  rhs=%.12e  diff=%.1e  imag(rhs)=%.1e  min|k.J|(N*)=%.4f" % ((s + 1) * h, lhs, rhs.real, abs(lhs - rhs.real), abs(np.imag(rhs)), np.abs((K @ J)[Ns]).min()))
