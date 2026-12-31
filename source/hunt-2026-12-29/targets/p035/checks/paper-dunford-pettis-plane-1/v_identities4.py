#!/usr/bin/env python3
"""Appendix V, Proposition 21 and Theorem 22, and Appendix G, Lemma G6(i), (G.18), (G.21), the formula for Y_J:
exact check with sympy."""
import sympy as sp
s = sp.symbols('s', positive=True)
NJ = 9
R = sp.Rational
class Fam:
    def __init__(self, name, pos=False):
        self.j = sp.symbols(name + '_0:%d' % NJ, positive=True) if pos else sp.symbols(name + '_0:%d' % NJ)
        self.ds = None; self.dt = None
fams = {}
def fam(name, pos=False):
    fams[name] = Fam(name, pos); return fams[name].j[0]
def dy(e):
    r = 0
    for f in fams.values():
        for i in range(NJ - 1):
            d = sp.diff(e, f.j[i])
            if d != 0: r += d * f.j[i + 1]
    return r
def dyk(e, k):
    for _ in range(k): e = dy(e)
    return e
def tder(e, which):
    r = sp.diff(e, s) if which == 'ds' else 0
    for nme, f in fams.items():
        base = getattr(f, which)
        for i in range(NJ):
            d = sp.diff(e, f.j[i])
            if d != 0:
                assert base is not None, (nme, which)
                r += d * dyk(base, i)
    return r
def ds(e): return tder(e, 'ds')
def dt(e): return tder(e, 'dt')
def chk(name, e):
    e = sp.simplify(sp.expand(sp.simplify(e)))
    print(('ok   ' if e == 0 else 'FAIL ') + name + ('' if e == 0 else '  -> %s' % str(e)[:300]), flush=True)

c = fam('c', True); v = fam('v')
c1, c2 = dy(c), dyk(c, 2); v1 = dy(v)
lam = c**-2
fams['c'].ds = c * c2 / 2 - c1**2
fams['v'].ds = c * dyk(v, 2) / 2 - R(3, 2) * c1 * v1
fams['c'].dt = v1 * c / 2 - v * c1
def Dt(e): return dt(e) + v * dy(e)
# T with T' = FF + u ; FF free function with free t-derivative; u := T' - FF
T = fam('T'); FF = fam('FF'); Tt = fam('Tt'); FFt = fam('FFt')
fams['T'].dt = Tt; fams['FF'].dt = FFt
rhsT = c * dyk(T, 2) - 2 / lam * dy(c * lam * FF)        # = d_sigma T = - d_s T
fams['T'].ds = -rhsT
fams['Tt'].ds = -(sp.expand(sum(sp.diff(rhsT, q) * val for q, val in [])) if False else 0) - dt(rhsT)
u = dy(T) - FF
om = Dt(T)
H = Dt(FF) + v1 * FF / 4 + R(3, 4) * v1 * u
chk('Prop. 21, equation for omega', -ds(om) - (c * dyk(om, 2) - 2 / lam * dy(c * lam * H)))
chk('omega\' - H', dy(om) - H - (Dt(u) + R(3, 4) * v1 * FF + v1 * u / 4))
# energy: d_sigma int lam om^2 = int c lam (-2 om'^2 + 4 om' H)   up to a derivative
e = -ds(lam * om**2) - c * lam * (-2 * dy(om)**2 + 4 * dy(om) * H)
# -(c lam)'' om^2 + 2 lam om (c om'' - 2/lam (c lam H)')
flux = -dy(c * lam) * om**2 + 2 * c * lam * om * dy(om) - 4 * om * c * lam * H
flux2 = flux + 0
rem = sp.simplify(sp.expand(e - dy(-dy(c * lam) * om**2 + c * lam * 2 * om * dy(om)) + dy(4 * om * c * lam * H)))
print('ok   Prop. 21, energy identity' if rem == 0 else 'FAIL energy: ' + str(rem)[:200])
# Theorem 22: algebra
Th, Y, ut, F_, u_, w1 = sp.symbols('Theta Y ut F_ u_ w1')
ee = ut + R(3, 4) * w1 * F_ + w1 * u_ / 4
chk('Theorem 22, decomposition', Th * ut + Y + w1 * F_ / 4 + R(3, 4) * w1 * u_ - (Th * ee + Y + w1 * ((R(1, 4) - R(3, 4) * Th) * F_ + (R(3, 4) - Th / 4) * u_)))
# (E e + Y + v'[..])^2 <= e^2/32 + 4 Y^2 + 8 v'^2 (F^2+u^2) for |Theta| <= 1/8: numerically on a grid (quadratic form)
import itertools, numpy as np
worst = 1e9
for th in np.linspace(-1/8, 1/8, 41):
    q = np.array([th, 1, 1/4 - 3 * th / 4, 3/4 - th / 4])
    M = np.diag([1/32, 4, 8, 8]) - np.outer(q, q)
    worst = min(worst, np.linalg.eigvalsh(M).min())
print('Theorem 22: smallest eigenvalue of the form', worst, '(>= 0 needed)')
# Y: D_t of F - alpha p
al = fam('al', True); G = fam('G'); alt = fam('alt'); Gt = fam('Gt'); uu = fam('uu'); uut = fam('uut'); QQ = fam('QQ'); QQt = fam('QQt')
for a_, b_ in (('al', alt), ('G', Gt), ('uu', uut), ('QQ', QQt)): fams[a_].dt = b_
e0, e1, e2, e3, p0, p1, p2, p3, kap = sp.symbols('e0:4 p0:4 kappa')
x = sp.symbols('x')
eta = e0 + e1 * x + e2 * x**2 + e3 * x**3; Psi = p0 + p1 * x + p2 * x**2 + p3 * x**3
ph = G / al                  # <xi, G>/alpha, one component is enough (linear in xi)
Fsf = eta.subs(x, uu) * al * Psi.subs(x, ph) + kap / 2 * uu * QQ - al * ph      # QQ = Q + Qbar
Theta = sp.diff(eta, x).subs(x, uu) * al * Psi.subs(x, ph) + kap / 2 * QQ
Ycal = (eta.subs(x, uu) * Psi.subs(x, ph) - ph) * Dt(al) + (eta.subs(x, uu) * sp.diff(Psi, x).subs(x, ph) - 1) * (Dt(G) - ph * Dt(al)) + kap / 2 * uu * Dt(QQ)
chk('D_t F = Theta D_t u + Y', Dt(Fsf) - Theta * Dt(uu) - Ycal)
# --- Appendix G
G1 = fam('Ga'); G2 = fam('Gb'); G1t = fam('Gat'); G2t = fam('Gbt')
fams['Ga'].dt = G1t; fams['Gb'].dt = G2t
for nme, g_ in (('al', al), ('Ga', G1), ('Gb', G2)):
    fams[nme].ds = dy(c * dy(g_)) - 2 * dy(c1 * g_)
g1, g2 = G1 / al, G2 / al
z1, z2 = sp.symbols('z1 z2')
Phi = z1**4 + 3 * z1**2 * z2**2 + z2**3 * z1 + 2 * z2**2      # generic polynomial in two variables
l = sp.sqrt(s * c)
def D(e): return l * dy(e)
def RR(e): return s * (dy(c * dy(e)) - 2 * dy(c1 * e) - ds(e))
sub = {z1: g1, z2: g2}
Hes = sum(sp.diff(Phi, p, q).subs(sub) * D(gp) * D(gq) for p, gp in ((z1, g1), (z2, g2)) for q, gq in ((z1, g1), (z2, g2)))
chk('Lemma G6(i): R[alpha Phi(g)] = alpha Phi\'\'(g)[Dg,Dg]', RR(al * Phi.subs(sub)) - al * Hes)
br = (Phi - z1 * sp.diff(Phi, z1) - z2 * sp.diff(Phi, z2)).subs(sub)
chk('(G.21)', Dt(al * Phi.subs(sub)) - br * Dt(al) - sp.diff(Phi, z1).subs(sub) * Dt(G1) - sp.diff(Phi, z2).subs(sub) * Dt(G2))
Th, k_, DJ, D0, u_ = sp.symbols('Th k_ DJ D0 u_')
chk('(G.18)', Th / (1 + Th) * k_ * DJ * u_ - k_ * DJ * u_ - (Th / (1 + Th) * k_ * D0 * u_ - k_ / (1 + Th) * (DJ - D0) * u_ - k_ * D0 * u_))
b_, Qd, Qbd, pd, pbd = sp.symbols('b_ Qd Qbd pd pbd')
chk('Y_J: register part', k_ / 2 * u_ * (Qd / 2 + b_ * pd + Qbd / 2 + b_ * pbd) - (k_ / 4 * u_ * (Qd + Qbd) + k_ * b_ / 2 * u_ * (pd + pbd)))
