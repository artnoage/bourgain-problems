"""
Lemma 10(b) and Lemma 12(a) in the quasi-norm n(.) with s = 1/10, 3 modes, P with all monomials of degree 4,5,6, p = 6
(so that Z_6 contributes to r_j), beta = 0, n_* = 1+3/4, kappa = 1/16.  A = 1e-30 ... 1e-90 (the quasi-norm with
sigma = 2 converges only if e^2 tau/a < 1, i.e. for very small A; this is what "A small" means here).

Prints the local exponents d log n(.)/ d log A of
   xi'_j - xi_j            claimed >= 2
   r_j                     claimed >= 2
   r_j - r_j(0)            claimed >= n_* - 2 kappa + 1
   omega_j^B - omega_j^B(0) claimed >= n_* - 2 kappa
"""
import itertools, math
from math import factorial
import numpy as np

n, s, kap, p = 3, 0.1, 1 / 16, 6
nst = 1 + (p - 3) / 4
rng = np.random.default_rng(11)
lam = np.array([1.2345678, -0.7391, 2.4142])
B = np.array([[1.3, 0.05, -0.04], [0.05, -1.1, 0.03], [-0.04, 0.03, 1.7]])


def pbr(G, H):
    r = {}
    for (a, b), g in G.items():
        for (a2, b2), h in H.items():
            for j in range(n):
                c = a[j] * b2[j] - b[j] * a2[j]
                if c:
                    k = (tuple(x + y - (i == j) for i, (x, y) in enumerate(zip(a, a2))),
                         tuple(x + y - (i == j) for i, (x, y) in enumerate(zip(b, b2))))
                    r[k] = r.get(k, 0) - 1j * c * g * h
    return r


def padd(A, C, c=1):
    r = dict(A)
    for k, v in C.items():
        r[k] = r.get(k, 0) + c * v
    return r


deg = lambda k: sum(k[0]) + sum(k[1])
P = {}
for dg in (4, 5, 6):
    for e in itertools.product(range(dg + 1), repeat=2 * n):
        if sum(e) != dg:
            continue
        a, b = e[:n], e[n:]
        if a < b and rng.random() < (0.6 if dg == 4 else 0.25):
            c = rng.normal() + 1j * rng.normal()
            P[(a, b)] = c
            P[(b, a)] = np.conj(c)
        elif a == b and dg == 6:
            P[(a, b)] = rng.normal() + 0j
for i in range(n):
    for j in range(n):
        a = tuple((k == i) + (k == j) for k in range(n))
        P[(a, a)] = P.get((a, a), 0) + B[i, j] / 2
Nl = {(tuple(int(i == j) for i in range(n)),) * 2: lam[j] + 0j for j in range(n)}
Pn = {m: {k: v for k, v in P.items() if deg(k) == m} for m in (4, 5, 6)}
F, Z, Y = {}, {}, {}
for m in (4, 5, 6):
    y = dict(Pn[m])
    if m == 6:                      # only the brackets with two quartic terms reach degree 6
        y = padd(y, pbr(padd(Z[4], Y[4], -1), F[4]), 0.5)
        y = padd(y, pbr(Pn[4], F[4]))
    Y[m] = y
    Z[m] = {k: v for k, v in y.items() if k[0] == k[1]}
    F[m] = {k: 1j * v / np.dot(np.subtract(k[0], k[1]), lam) for k, v in y.items() if k[0] != k[1]}
print("smallest divisor:", min(abs(np.dot(np.subtract(k[0], k[1]), lam)) for m in F for k in F[m]))
FB = padd(padd(F[4], F[5]), F[6])
DMAX = 8                             # terms of degree > 8 of xi'_j are O(a^{9/2}) and are left out
xi = []
for j in range(n):
    t = {(tuple(int(i == j) for i in range(n)),) * 2: 1.0 + 0j}
    tot = {}
    for k in range(1, 4):
        t = {q: v for q, v in pbr(t, FB).items() if deg(q) <= DMAX}
        tot = padd(tot, t, (-1) ** k / factorial(k))
    xi.append(tot)                   # xi'_j - J_j
Jp = [padd({(tuple(int(i == j) for i in range(n)),) * 2: 1.0 + 0j}, xi[j]) for j in range(n)]


def pmul(G, H):
    r = {}
    for (a, b), g in G.items():
        for (a2, b2), h in H.items():
            k = (tuple(x + y for x, y in zip(a, a2)), tuple(x + y for x, y in zip(b, b2)))
            if deg(k) <= DMAX:
                r[k] = r.get(k, 0) + g * h
    return r


rj = []
for j in range(n):
    r = {}
    for m in range(n):
        r = padd(r, xi[m], B[j, m])
    for (a, b), c in Z[6].items():
        if a[j]:
            t = {((0,) * n, (0,) * n): c * a[j]}
            for i in range(n):
                for _ in range(a[i] - (i == j)):
                    t = pmul(t, Jp[i])
            r = padd(r, t)
    rj.append(r)

th = np.array([0.7, 2.1, -1.3])
KM = 150


def series(G, x0, z):
    """coefficients of eta^alpha, alpha_i < KM, of G(u), u_i = sqrt(x0_i (1+z_i eta_i)) e^{-i th_i}"""
    ee = {}
    for (a, b), c in G.items():
        e = tuple(x + y for x, y in zip(a, b))
        ee[e] = ee.get(e, 0) + c * np.exp(-1j * np.dot(np.subtract(a, b), th))
    ser = np.zeros((KM,) * n, complex)
    for e, c in ee.items():
        f = []
        for i in range(n):
            co = np.empty(KM)
            cur = x0[i] ** (e[i] / 2)
            for m in range(KM):
                co[m] = cur
                cur *= (e[i] / 2 - m) / (m + 1) * z[i]
            f.append(co)
        ser += c * f[0][:, None, None] * f[1][None, :, None] * f[2][None, None, :]
    return ser


al = np.indices((KM,) * n).sum(0)
wgt = np.exp(2 * s * al)


def nn(ser, drop0=False):
    m = np.abs(ser) ** s
    if drop0:
        m = m.copy()
        m[0, 0, 0] = 0
    return (m * wgt).sum() ** (1 / s)


prev = None
cj = np.array([1.0, 0.6, 0.35])
for A in (1e-30, 1e-40, 1e-50, 1e-60, 1e-70):
    a = A * cj
    tau = a ** (nst - 2 * kap)
    x0 = a * np.array([0.8, 0.7, 0.9])
    v0 = x0 * np.diag(B)
    z = tau / v0
    row = []
    for j in range(n):
        sx = series(xi[j], x0, z)
        sr = series(rj[j], x0, z)
        lin = np.zeros((KM,) * n, complex)
        for m in range(n):
            idx = [0] * n
            idx[m] = 1
            lin[tuple(idx)] += B[j, m] * x0[m] * z[m]
        row += [nn(sx), nn(sr), nn(sr, True), nn(sr + lin, True)]
    row = np.array(row)
    if prev is not None:
        ex = np.log(row / prev) / math.log(1e-10)
        print("A=%.0e exponents (xi'-xi, r, r-r(0), om-om(0)):" % A, "; ".join(" ".join("%.3f" % v for v in ex[4 * j:4 * j + 4]) for j in range(n)),
              " claimed 2.000 2.000 %.3f %.3f" % (nst - 2 * kap + 1, nst - 2 * kap), flush=True)
    prev = row
