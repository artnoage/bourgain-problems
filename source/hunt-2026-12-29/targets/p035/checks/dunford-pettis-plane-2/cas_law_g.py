"""CAS checks for the audit AUDIT-DUNFORD-PETTIS-PLANE-2 (Sections 4 and 7 of NOTE-LAW-FOR-RARE-LABELS.md, and the second derivation in the mass coordinate).
Jet calculus: every function is given by symbols for its y-derivatives, Dy, ds, dt act on the jets.  c = lam^(-1/2).
"""
import sympy as sp

MAX = 8
half = sp.Rational(1, 2)
S = sp.Symbol("s", positive=True)
N = sp.Symbol("N", positive=True)


class Jets:
    def __init__(self):
        self.sym, self.idx, self.dsrule, self.dtrule, self.cs, self.ct = {}, {}, {}, {}, {}, {}

    def new(self, name):
        for i in range(MAX + 1):
            s = sp.Symbol(f"{name}_{i}", positive=(name in ("c", "al") and i == 0) or None)
            self.sym[(name, i)] = s
            self.idx[s] = (name, i)
        return self.sym[(name, 0)]

    def Dy(self, e, k=1):
        for _ in range(k):
            r = 0
            for s in e.free_symbols:
                if s in self.idx:
                    n, i = self.idx[s]
                    r += sp.diff(e, s) * self.sym[(n, i + 1)]
            e = r
        return e

    def rule(self, which, s):
        n, i = self.idx[s]
        cache = self.cs if which == "s" else self.ct
        rl = self.dsrule if which == "s" else self.dtrule
        if (n, i) not in cache:
            cache[(n, i)] = sp.expand(self.Dy(rl[n], i)) if i else rl[n]
        return cache[(n, i)]

    def ds(self, e):
        r = sp.diff(e, S)
        for s in e.free_symbols:
            if s in self.idx:
                r += sp.diff(e, s) * self.rule("s", s)
        return r

    def dt(self, e):
        r = 0
        for s in e.free_symbols:
            if s in self.idx:
                r += sp.diff(e, s) * self.rule("t", s)
        return r


J = Jets()
y = lambda f, k=1: J.Dy(f, k)
bad = 0


def is0(e, name):
    global bad
    r = sp.simplify(sp.together(sp.expand(e)))
    print(("OK   " if r == 0 else "FAIL ") + name + ("" if r == 0 else f"   residual {r}"), flush=True)
    bad += r != 0


c, v = J.new("c"), J.new("v")
lam = c ** (-2)
J.dsrule["c"] = half * c * y(c, 2) - y(c) ** 2
J.dsrule["v"] = half * c * y(v, 2) - sp.Rational(3, 2) * y(c) * y(v)
J.dtrule["c"] = half * y(v) * c - v * y(c)
Dt = lambda e: J.dt(e) + v * y(e)
R = lambda f: S * (y(c * y(f)) - 2 * y(y(c) * f) - J.ds(f))
l2 = S * c
D2 = lambda f: l2 * y(f, 2) + half * y(l2) * y(f)
k = S * y(c, 2)

print("== Section 4: (8.2) for a function of several relative slopes; Q_J, bar Q_J")
al = J.new("al")
Gs = [J.new("Ga"), J.new("Gb")]
for n in ("al", "Ga", "Gb"):
    x = J.sym[(n, 0)]
    J.dsrule[n] = y(c * y(x)) - 2 * y(y(c) * x)
    J.dtrule[n] = J.new(n + "t")
is0(R(al), "R[alpha]=0")
is0(R(Gs[0]), "R[G]=0")
g = [G / al for G in Gs]
# a generic function Phi is replaced by monomials g1^i g2^j; both sides are linear in Phi, and the identity contains Phi only up to second order
z1, z2 = sp.symbols("z1 z2")
for Phi in (z1, z1 ** 2, z1 * z2, z1 ** 2 * z2, z1 ** 3 * z2 ** 2):
    sub = {z1: g[0], z2: g[1]}
    lhs = R(al * Phi.subs(sub, simultaneous=True))
    Dg2 = lambda i, j: l2 * y(g[i]) * y(g[j])
    H = sp.hessian(Phi, (z1, z2)).subs(sub, simultaneous=True)
    is0(lhs - al * sum(H[i, j] * Dg2(i, j) for i in range(2) for j in range(2)), f"R[al Phi(g)] = al Phi''(g)[Dg,Dg],  Phi={Phi}")
    # (G.21)
    dal = Dt(al)
    dG = [Dt(G) for G in Gs]
    Ph = Phi.subs(sub, simultaneous=True)
    gr = [sp.diff(Phi, z).subs(sub, simultaneous=True) for z in (z1, z2)]
    is0(Dt(al * Ph) - ((Ph - sum(gr[i] * g[i] for i in range(2))) * dal + sum(gr[i] * dG[i] for i in range(2))), f"(G.21),  Phi={Phi}")

print("== Section 7: the source Y_J")
eta, etap, psi, psip, a0, ald, p, gd, kap, b, uu, Du = sp.symbols("eta etap psi psip a0 ald p gd kap b uu Du")
Q, Qb, ph, phb, dQ, dQb, dph, dphb = sp.symbols("Q Qb ph phb dQ dQb dph dphb")
QJ, QbJ = Q / 2 + b * ph, Qb / 2 + b * phb
dQJ, dQbJ = dQ / 2 + b * dph, dQb / 2 + b * dphb
Dtp = (gd - p * ald) / a0
Theta = etap * a0 * psi + kap / 2 * (QJ + QbJ)
DtF = etap * Du * a0 * psi + eta * ald * psi + eta * a0 * psip * Dtp + kap / 2 * Du * (QJ + QbJ) + kap / 2 * uu * (dQJ + dQbJ) - gd
Y0 = (eta * psi - p) * ald + (eta * psip - 1) * (gd - p * ald) + kap / 4 * uu * (dQ + dQb)
is0(DtF - Theta * Du - Y0 - kap * b / 2 * uu * (dph + dphb), "D_t F(sf) = Theta D_t u + Y_J^0 + (kappa b/2) u (dphi_J + dbarphi_J)")

print("== (14.3) for bar phi_J:  R[f]=N(f-f1)  ==>  R[D_t f + v'f] = 3/2 scriptD(v'f) + N(D_t f + v'f - D_t f1 - v'f1)")
f, f1 = J.new("f"), J.new("q")
J.dsrule["f"] = y(c * y(f)) - 2 * y(y(c) * f) - N * (f - f1) / S
J.dtrule["f"] = J.new("ft")
J.dtrule["q"] = J.new("qt")
J.dsrule["q"] = J.new("qs")
J.dsrule["ft"] = J.dt(J.dsrule["f"])
scD = lambda F: S * y(y(c * lam * F) / lam)
is0(R(Dt(f) + y(v) * f) - sp.Rational(3, 2) * scD(y(v) * f) - N * (Dt(f) + y(v) * f - Dt(f1) - y(v) * f1), "(14.3)")

print("== mass coordinate z: d_z = c^2 d_y, d_s|z = d_s + c' d_y, d_t|z = D_t; aa = c^-3")
Ds = lambda e: J.ds(e) + y(c) * y(e)
Dz = lambda e: c ** 2 * y(e)
aa = c ** -3
is0(S * Ds(aa) / aa + sp.Rational(3, 2) * k, "s d_s|z log aa = -(3/2) k")
is0(Dt(aa) / aa + sp.Rational(3, 2) * y(v), "D_t log aa = -(3/2) v'")
is0(Ds(v) - Dz(aa * Dz(v)) / 2, "v_s|z = (1/2)(aa v_z)_z")
is0(y(v) - Dz(v) / c ** 2, "v' = lam v_z")
w = f / lam
is0(R(f) - S * lam * (Dz(Dz(aa * w)) - Ds(w)), "R[lam w] = s lam [ (aa w)_zz - w_s|z ]")
is0(Dt(f) + y(v) * f - lam * Dt(w), "D_t f + v'f = lam D_t w")
w1 = f1 / lam
is0(Ds(w) - (Dz(Dz(aa * w)) - N / S * (w - w1)), "bar w_s = (aa bar w)_zz - (N/s)(bar w - w)")
is0(Ds(Dt(w)) - (Dz(Dz(aa * Dt(w) + Dt(aa) * w)) - N / S * (Dt(w) - Dt(w1))), "its D_t-derivative")
# splitting: kk_s = (aa kk_z)_z + (aadot bar w)_z ; r = D_t bar w - kk_z
kk = J.new("kk")
J.dsrule["kk"] = Dz(aa * Dz(kk)) + Dz(Dt(aa) * w) - y(c) * y(kk)
is0(Ds(kk) - (Dz(aa * Dz(kk)) + Dz(Dt(aa) * w)), "definition of k in the mass coordinate")
r = Dt(w) - Dz(kk)
r1 = Dt(w1) - Dz(kk)
is0(Ds(r) - (Dz(Dz(aa * r)) - N / S * (r - r1)), "r_s = (aa r)_zz - (N/s)(r - r1)")
en = Ds(S * aa * r ** 2) - (aa * r ** 2 * (1 - sp.Rational(3, 2) * k) - 2 * S * Dz(aa * r) ** 2 - 2 * N * aa * r * (r - r1))
rs = J.new("rs")
J.dsrule["rs"] = Dz(Dz(aa * rs)) - N / S * (rs - f1) - y(c) * y(rs)
en = Ds(S * aa * rs ** 2) - (aa * rs ** 2 * (1 - sp.Rational(3, 2) * k) - 2 * S * Dz(aa * rs) ** 2 - 2 * N * aa * rs * (rs - f1))
is0(en - Dz(2 * S * aa * rs * Dz(aa * rs)), "d_s(s aa r^2) = aa r^2 (1-3k/2) - 2s (aa r)_z^2 - 2N aa r (r-r1) + d_z[..]")
en2 = Ds(kk ** 2) - (-2 * aa * Dz(kk) ** 2 + 3 * y(v) * aa * w * Dz(kk))
is0(en2 - Dz(2 * aa * kk * Dz(kk) + 2 * Dt(aa) * w * kk), "d_s(k^2) = -2 aa k_z^2 + 3 v' aa bar w k_z + d_z[..]")
print("number of failures:", bad)
