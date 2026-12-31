"""Energy identities, checked with the Euler operator (an expression in jets is a total y-derivative iff all
Euler operators vanish).   Sections 3 (3.7)-(3.9),(3.13), 8.2 (Lemma 12), 11 (11.1), 16 (16.2) of NOTE-FLOWS-ARBITRARY-SLICES.md."""
import sympy as sp

s = sp.symbols('s', positive=True)
NMAX = 10

def jet(name, positive0=False, n=NMAX):
    out = [sp.Symbol(name + '0', positive=positive0)]
    out += [sp.Symbol(f'{name}{i}') for i in range(1, n + 1)]
    return out

class J:
    """a small jet-calculus"""
    def __init__(self, jets):
        self.jets = jets
    def dy(self, e):
        r = 0
        for Jt in self.jets:
            for i, v in enumerate(Jt):
                d = sp.diff(e, v)
                if d != 0:
                    assert i + 1 < len(Jt)
                    r += d * Jt[i + 1]
        return r
    def dyk(self, e, k):
        for _ in range(k):
            e = self.dy(e)
        return e
    def euler(self, e, Jt):
        r = 0
        for i, v in enumerate(Jt):
            d = sp.diff(e, v)
            if d != 0:
                r += (-1) ** i * self.dyk(d, i)
        return sp.simplify(sp.expand(sp.simplify(r)))
    def ds(self, e, ev):
        r = sp.diff(e, s)
        for Jt, Js in ev:
            for i, v in enumerate(Jt):
                d = sp.diff(e, v)
                if d != 0:
                    r += d * self.dyk(Js, i)
        return r

def is_total(Jc, e, msg, ibp=None):
    for Jt in Jc.jets:
        z = Jc.euler(e, Jt)
        assert z == 0, (msg, Jt[0], z)
    print(msg, 'ok')

c = jet('c', True)
q = jet('q')
f = jet('f')
f1 = jet('fa')
Jc = J([c, q, f, f1])
dy = Jc.dy
lam = c[0] ** (-2)
c_s = sp.Rational(1, 2) * c[0] * c[2] - c[1] ** 2
q_s = c[0] * q[2] - 2 * c[1] * q[1]
l = sp.sqrt(s * c[0])
D = lambda v: l * dy(v)
a = l * c[1] / c[0]
k = s * c[2]
W = s / c[0]
gamma = 1 + k / 2 - a ** 2

# Lemma 12, first identity  d/ds int lam q^2 = -2 int c lam q'^2
e = Jc.ds(lam * q[0] ** 2, [(c, c_s), (q, q_s)]) + 2 * c[0] * lam * q[1] ** 2
is_total(Jc, sp.expand(e), 'Lemma 12: d/ds int lam q^2 = -2 int c lam q_y^2')

# Lemma 12: d/dn int W f^2
N2 = sp.Symbol('N2')
f_n = D(D(f[0])) - sp.Rational(3, 2) * a * D(f[0]) - 2 * k * f[0] - N2 * f[0] + N2 * f1[0]
lhs = s * Jc.ds(W * f[0] ** 2, [(c, c_s), (f, f_n / s)])
rhs = W * ((2 - gamma) * f[0] ** 2 - 2 * D(f[0]) ** 2 - 2 * a * f[0] * D(f[0]) - 4 * k * f[0] ** 2
           - 2 * N2 * f[0] ** 2 + 2 * N2 * f[0] * f1[0])
is_total(Jc, sp.expand(sp.simplify(lhs - rhs)), 'Lemma 12: d/dn int W f^2 (with (2-gamma) in place of 2)')

# Prop 16: energy identity in the direction t (static case).  om, Fd arbitrary functions
om = jet('om')
Fd = jet('Fd')
J2 = J([c, om, Fd])
dy2 = J2.dy
lamJ = c[0] ** (-2)
om_sigma = c[0] * om[2] - 2 / lamJ * dy2(c[0] * lamJ * Fd[0])
lhs = -J2.ds(lamJ * om[0] ** 2, [(c, c_s), (om, -om_sigma)])     # d/dsigma = - d/ds
rhs = -2 * c[0] * lamJ * (om[1] - Fd[0]) ** 2 + 2 * c[0] * lamJ * Fd[0] ** 2
is_total(J2, sp.expand(sp.simplify(lhs - rhs)), '(11.1): d/dsigma int lam om^2')

# the function q satisfies (9.2) with F replaced by q':  d_sigma q = c q'' - (2/lam)(c lam q')'
e = -q_s - (c[0] * q[2] - 2 / lam * dy(c[0] * lam * q[1]))
assert sp.simplify(e) == 0
print('<xi,q_s> satisfies (9.2) with F = <xi, dot G> ok')

# ---------------- Section 3, weighted by rho = w J ------------------------------------------------------
w = jet('w', True)
Jw = jet('j', True)
al = jet('al', True)
vf = jet('vf')      # frak v
d = jet('d')        # killing rate
F = jet('F')
J3 = J([c, w, Jw, al, vf, d, F])
dy3 = J3.dy
D3 = lambda v: l * dy3(v)
L3 = lambda v: s * dy3(c[0] * dy3(v))
w_n = L3(w[0]) - d[0] * w[0]
J_n = -L3(Jw[0]) + vf[0] * Jw[0]
al_n = D3(D3(al[0])) - sp.Rational(3, 2) * a * D3(al[0]) - 2 * k * al[0]
ev = [(c, c_s), (w, w_n / s), (Jw, J_n / s), (al, al_n / s)]
rho = w[0] * Jw[0]
r = D3(Jw[0]) / Jw[0]
rb = D3(w[0]) / w[0] + a / 2
rh = r + rb
efr = sp.Rational(4, 3) - a ** 2
pfr = sp.Rational(2, 3) - k
V = (efr + pfr) / 2
# (3.13)
lhs = s * J3.ds(rho * al[0], ev)
br = (-sp.Rational(4, 3) + vf[0] - d[0] + efr / 2 + pfr + 2 * rh * rb + a * rh + 2 * D3(rb))
is_total(J3, sp.expand(sp.simplify(lhs - rho * al[0] * br)), '(3.13)')
# (3.8)
lhs = s * J3.ds(rho * r ** 2, ev)
rhs = rho * ((vf[0] - d[0] + V) * r ** 2 + 2 * r * D3(vf[0]) + 2 * D3(r) ** 2)
is_total(J3, sp.expand(sp.simplify(lhs - rhs)), '(3.8)')
# (3.9)
lhs = s * J3.ds(rho * rb ** 2, ev)
rhs = rho * ((vf[0] - d[0] + V) * rb ** 2 + rb * D3(V - 2 * d[0]) - 2 * D3(rb) ** 2)
is_total(J3, sp.expand(sp.simplify(lhs - rhs)), '(3.9)')
