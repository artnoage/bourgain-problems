"""Independent CAS check of the identities in [V], Sections 1 (needed ones), 14, 15, 16.
Jet calculus: every function is given by symbols for its y-derivatives; total derivatives Dy, ds, dt act on the jets.
c = lambda^(-1/2); lambda = c^(-2).  Free data: c, v, h (one coordinate), ht = d_t h, T, Tt, F (sans-serif F), Ft, ...
"""
import sympy as sp

MAX = 9
half = sp.Rational(1, 2)


class Jets:
    def __init__(self):
        self.sym = {}
        self.idx = {}
        self.dsrule = {}
        self.dtrule = {}
        self.cache_s = {}
        self.cache_t = {}

    def new(self, name):
        for i in range(MAX + 1):
            s = sp.Symbol(f"{name}{i}", positive=True) if (name, i) == ("c", 0) else sp.Symbol(f"{name}{i}")
            self.sym[(name, i)] = s
            self.idx[s] = (name, i)
        return self.sym[(name, 0)]

    def Dy(self, e, k=1):
        for _ in range(k):
            r = 0
            for s in e.free_symbols:
                if s in self.idx:
                    n, i = self.idx[s]
                    if i + 1 > MAX:
                        raise RuntimeError("jet order too small " + n)
                    r += sp.diff(e, s) * self.sym[(n, i + 1)]
                elif s == S:
                    pass
            e = r
        return e

    def _rule(self, which, s):
        n, i = self.idx[s]
        cache = self.cache_s if which == "s" else self.cache_t
        rule = self.dsrule if which == "s" else self.dtrule
        if (n, i) not in cache:
            if n not in rule:
                raise RuntimeError(f"no d{which} rule for {n}")
            cache[(n, i)] = sp.expand(self.Dy(rule[n], i)) if i else rule[n]
        return cache[(n, i)]

    def ds(self, e):
        r = sp.diff(e, S)
        for s in e.free_symbols:
            if s in self.idx:
                r += sp.diff(e, s) * self._rule("s", s)
        return r

    def dt(self, e):
        r = 0
        for s in e.free_symbols:
            if s in self.idx:
                r += sp.diff(e, s) * self._rule("t", s)
        return r


S = sp.Symbol("s", positive=True)
J = Jets()
c = J.new("c")
v = J.new("v")
h = J.new("h")
ht = J.new("ht")
Fi = J.new("F")
Ft = J.new("Ft")
T = J.new("T")
Tt = J.new("Tt")
ph = J.new("ph")      # general solution of R[phi]=zeta
pht = J.new("pht")
ze = J.new("ze")
zet = J.new("zet")
y = lambda f, k=1: J.Dy(f, k)
lam = c ** (-2)
S1 = lambda e: sp.simplify(sp.together(sp.expand(e)))


def is0(e, name):
    r = S1(e)
    print(("OK   " if r == 0 else "FAIL ") + name + ("" if r == 0 else f"   residual {r}"))
    return r == 0


# flow in s
J.dsrule["c"] = half * c * y(c, 2) - y(c) ** 2
J.dsrule["v"] = half * c * y(v, 2) - sp.Rational(3, 2) * y(c) * y(v)
J.dsrule["h"] = c * y(h, 2) - 2 * y(c) * y(h)
# flow in t (Lemma 17(i)):  d_t lam = -(v lam)'  <=>  d_t c = v'c/2 - v c'
J.dtrule["c"] = half * y(v) * c - v * y(c)
J.dtrule["h"] = ht
J.dtrule["T"] = Tt
J.dtrule["F"] = Ft
J.dtrule["ph"] = pht
J.dtrule["ze"] = zet

Dt = lambda e: J.dt(e) + v * y(e)

print("== Section 1")
is0(J.ds(lam) - y(c * lam, 2), "d_s lam = (lam^{1/2})'' equivalent to (1.1)")
is0(y(c * lam) + y(c) * lam, "(c lam)' = -c' lam")

print("== Lemma 17")
I_ = v * lam
is0(J.ds(I_) - half * y(c * y(I_)), "d_s I = (c I')'/2, I = v lam")
# d_s (d_t lam + I') = ((c/2) zeta)''   for arbitrary d_t lam: use an independent symbol
z0 = J.new("z")
J.dtrule_save = dict(J.dtrule)
# d_t(lam^{1/2}) = (c/2) d_t lam:
dl = sp.Symbol("dl")
is0(sp.diff(lam ** half, c) * (dl / sp.diff(lam, c)) - half * c * dl, "d_t(lam^{1/2}) = (c/2) d_t lam")
is0(J.dt(lam) + y(v * lam), "consistency: rule d_t c = v'c/2 - v c' is d_t lam = -(v lam)'")
# compatibility of the two flows: d_t d_s c = d_s d_t c needs d_t v ; no v_t appears in d_t (rhs)?
# d_t (c c''/2 - c'^2) uses only d_t c; d_s (v'c/2 - v c') uses d_s v, d_s c
is0(J.dt(J.dsrule["c"]) - J.ds(J.dtrule["c"]), "flows in s and t commute on c (this *forces* the equation of v)")

en = J.ds(lam * v ** 2) + c * lam * y(v) ** 2
flux = y(c * lam) * v ** 2 + c * lam * v * y(v) + 0
# find flux: verify by explicit candidate
# d/ds int lam v^2 = int (c lam)'' v^2 + 2 lam v (c v''/2 - 3/2 c' v')
flux = y(c * lam) * v ** 2 - 2 * c * lam * v * y(v) + 3 * c * lam * v * y(v)
is0(en - y(flux), "Lemma 17(iii): d_s(lam v^2) + c lam v'^2 is a y-derivative")

print("== (14.1)")
is0(Dt(lam) + y(v) * lam, "D_t lam")
is0(Dt(c * lam) + half * y(v) * c * lam, "D_t(c lam)")
is0(Dt(c) - half * y(v) * c, "D_t c")
is0(Dt(y(h)) - (y(Dt(h)) - y(v) * y(h)), "D_t(phi')")

print("== Lemma 18")
J.dsrule["ht"] = J.dt(J.dsrule["h"])
is0(J.dt(J.dsrule["h"]) - J.ds(ht), "d_t d_s h = d_s d_t h (definition)")
hdot = ht + v * y(h)
is0(J.ds(hdot) + J.ds(v) * 0 - (J.dt(J.dsrule["h"]) + J.ds(v) * y(h) + v * y(J.dsrule["h"])), "d_s hdot expansion")
G = y(h)
rhs18 = c * y(hdot, 2) - 2 * y(c) * y(hdot) - sp.Rational(3, 2) / lam * y(c * lam * y(v) * G)
is0(J.ds(hdot) - rhs18, "Lemma 18 equation")
en = J.ds(lam * hdot ** 2) + 2 * c * lam * y(hdot) ** 2 - 3 * c * lam * y(v) * y(hdot) * G
flux = y(c * lam) * hdot ** 2 + 2 * c * lam * hdot * y(hdot) - 2 * 0 - 3 * hdot * c * lam * y(v) * G
# (c lam)'' hd^2 + 2 lam hd(c hd'' - 2 c' hd') = d_y[(c lam)' hd^2 - 2 c lam hd hd' + ... ]
# try the general form and solve for the coefficients
al, be, gm = sp.symbols("al be gm")
cand = al * y(c * lam) * hdot ** 2 + be * c * lam * hdot * y(hdot) + gm * hdot * c * lam * y(v) * G
sol = sp.solve(sp.Poly(sp.expand(sp.together(en - y(cand)) * c ** 6), *[s for s in (en - y(cand)).free_symbols if s not in (al, be, gm)]).coeffs(), [al, be, gm], dict=True)
print("OK   Lemma 18 energy: flux coefficients" if sol else "FAIL Lemma 18 energy", sol)
Gdot = Dt(G)
is0(Gdot - (y(hdot) - y(v) * G), "Gdot = hdot' - v'G")

print("== arc length: scriptD, (14.2), general rule, (15.1)")
l2 = S * c
# D = l d_y ; D^2 f = l^2 f'' + (l^2)'/2 f' ; a D f = (l c'/c) l f' = s c' f' ; k = s c''
D2 = lambda f: l2 * y(f, 2) + half * y(l2) * y(f)
aD = lambda f: S * y(c) * y(f)
k = S * y(c, 2)
scD = lambda f: S * y(y(c * lam * f) / lam)
is0(scD(h) - (D2(h) - half * aD(h) - k * h), "scriptD phi = D^2 phi - (a/2) D phi - k phi")
R = lambda f: S * (y(c * y(f)) - 2 * y(y(c) * f) - J.ds(f))
is0(R(y(h)), "R[G] = 0")
w = y(v)
is0(S * J.ds(w) - (half * D2(w) - sp.Rational(5, 4) * aD(w) - sp.Rational(3, 2) * k * w), "(14.2) first equation")
is0(R(Gdot + y(v) * G) - sp.Rational(3, 2) * scD(y(v) * G), "(14.2) second equation")
Rf = lambda f: S * (y(c * y(f)) - 2 * y(y(c) * f)) - S * J.ds(f)
is0(S * (y(c * y(h)) - 2 * y(y(c) * h)) - (D2(h) - sp.Rational(3, 2) * aD(h) - 2 * k * h), "(8.1): the two forms of R")
J.dsrule["ph"] = y(c * y(ph)) - 2 * y(y(c) * ph) - ze / S
J.dsrule["pht"] = J.dt(J.dsrule["ph"])
phd = pht + v * y(ph)
zed = zet + v * y(ze)
J.dsrule["ze"] = sp.Integer(0)
is0(R(phd + y(v) * ph) - (sp.Rational(3, 2) * scD(y(v) * ph) + zed + y(v) * ze), "general rule after (14.2)")

# (15.1)
W = S / c
ph1 = J.new("q1")
xi = J.new("xi")
J.dsrule["xi"] = (D2(xi) - sp.Rational(3, 2) * aD(xi) - 2 * k * xi + ph1) / S
e1 = S * J.ds(W * xi ** 2) - W * ((1 - sp.Rational(7, 2) * k) * xi ** 2 - 2 * l2 * y(xi) ** 2 + 2 * xi * ph1)
cand = al * W * l2 * xi * y(xi) + be * W * S * y(c) * xi ** 2
ee = sp.expand(sp.together(e1 - y(cand)) * c ** 4)
sol = sp.solve(sp.Poly(ee, *[s for s in ee.free_symbols if s not in (al, be)]).coeffs(), [al, be], dict=True)
print("OK   (15.1): flux coefficients" if sol else "FAIL (15.1)", sol)

print("== Section 16")
J.dsrule["T"] = -(c * y(T, 2) - 2 / lam * y(c * lam * Fi))
J.dsrule["Tt"] = J.dt(J.dsrule["T"])
u = y(T) - Fi
om = Tt + v * y(T)
H = (Ft + v * y(Fi)) + y(v) * Fi / 4 + sp.Rational(3, 4) * y(v) * u
is0(-J.ds(om) - (c * y(om, 2) - 2 / lam * y(c * lam * H)), "Prop. 21: equation of omega")
Dtu = Dt(u)
e = Dtu + sp.Rational(3, 4) * y(v) * Fi + y(v) * u / 4
is0(y(om) - H - e, "omega' - H = D_t u + 3/4 v'F + 1/4 v'u")
lhs = -J.ds(lam * om ** 2) + 2 * c * lam * e ** 2 - 2 * c * lam * H ** 2
flux = -y(c * lam) * om ** 2 + 2 * c * lam * om * y(om) - 4 * om * c * lam * H
is0(lhs - y(flux), "Prop. 21: energy identity up to a y-derivative")

print("== Theorem 22: H = Theta e + Y + v'[(1/4-3/4 Th)F + (3/4 - 1/4 Th)u]")
Th, Du, YY, vp, FF, uu = sp.symbols("Th Du YY vp FF uu")
ee_ = Du + sp.Rational(3, 4) * vp * FF + vp * uu / 4
is0(Th * Du + YY + vp * FF / 4 + sp.Rational(3, 4) * vp * uu
    - (Th * ee_ + YY + vp * ((sp.Rational(1, 4) - sp.Rational(3, 4) * Th) * FF + (sp.Rational(3, 4) - Th / 4) * uu)), "decomposition")
# D_t F formula
eta, psi, psip, al0, ald, p, gd, kap, Qs, Qsd, thu = sp.symbols("eta psi psip al0 ald p gd kap Qs Qsd thu")
# F = eta(u) al Psi(p) + kap/2 u Qs ;  al p = G ; D_t(al p) = gd => al D_t p = gd - p ald
Dtp = (gd - p * ald) / al0
etap = sp.Symbol("etap")
DtFull = etap * Du * al0 * psi + eta * ald * psi + eta * al0 * psip * Dtp + kap / 2 * Du * Qs + kap / 2 * uu * Qsd - gd
Theta = etap * al0 * psi + kap / 2 * Qs
Ycal = (eta * psi - p) * ald + (eta * psip - 1) * (gd - p * ald) + kap / 2 * uu * Qsd
is0(DtFull - Theta * Du - Ycal, "D_t(F - <xi,G>) = Theta D_t u + Y")
print("constant in Thm 22: 4*max((11/32)^2+(25/32)^2) =", 4 * ((sp.Rational(11, 32)) ** 2 + (sp.Rational(25, 32)) ** 2), "<= 8;  2*(1/8)^2 =", 2 * sp.Rational(1, 64))
