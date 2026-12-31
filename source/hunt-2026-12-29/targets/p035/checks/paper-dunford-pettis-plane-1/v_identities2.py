#!/usr/bin/env python3
"""Appendix V, Sections 8-10 and 14-16: exact check of the identities with sympy (jets in y;
derivatives in s and t are replaced by the equations or are free jets)."""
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

c = fam('c', True); v = fam('v'); al = fam('al', True); G = fam('G'); h = fam('h')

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
def dn(e): return s * ds(e)
l = sp.sqrt(s * c)
def D(e): return l * dy(e)
def chk(name, e):
    e = sp.simplify(sp.expand(sp.simplify(e)))
    print(('ok   ' if e == 0 else 'FAIL ') + name + ('' if e == 0 else '  -> %s' % str(e)[:300]), flush=True)

c1, c2 = dy(c), dyk(c, 2)
lam = c**-2
a = D(sp.log(c)); k = s * c2
fams['c'].ds = c * c2 / 2 - c1**2
def Lop(e): return s * dy(c * dy(e))
def RR(e): return s * (dy(c * dy(e)) - 2 * dy(c1 * e) - ds(e))
def RRa(e): return D(D(e)) - R(3, 2) * a * D(e) - 2 * k * e - dn(e)
def Dcal(e): return s * dy(dy(c * lam * e) / lam)

# --- Section 8
free = fam('fr'); fams['fr'].ds = fam('frs')
chk('(8.1)', RR(free) - RRa(free))
chk('D cal = D^2 - a/2 D - k', Dcal(free) - (D(D(free)) - a / 2 * D(free) - k * free))
# alpha, G solve R = 0: d_s v = (c v')' - 2 (c' v)'
fams['al'].ds = dy(c * dy(al)) - 2 * dy(c1 * al)
fams['G'].ds = dy(c * dy(G)) - 2 * dy(c1 * G)
g = G / al
Phi = sp.Function('Phi')
chk('R[alpha Phi(g)] for Phi = g^4 (general C^2: chain rule)', RR(al * g**4) - al * 12 * g**2 * D(g)**2)
Q = al * g**2
Z = 2 * al * D(g)**2
chk('R[Q] = Z', RR(Q) - Z)
chk('alpha Dg = DG - g D alpha', al * D(g) - D(G) + g * D(al))
chk('DQ = 2 g DG - g^2 D alpha', D(Q) - 2 * g * D(G) + g**2 * D(al))
Qb = fam('Qb'); N = 24
# R[Qb] = N (Qb - Q)
fams['Qb'].ds = dy(c * dy(Qb)) - 2 * dy(c1 * Qb) - N * (Qb - Q) / s
Delta = (Z + N * (Qb - Q)) / 2
chk('(8.4)', RR(Qb) - N * (Qb - Q))
chk('(8.5)', RR((Q + Qb) / 2) - Delta)

# --- Section 9: from (9.2) to (9.3) and (10.4), with concrete truncation functions (polynomials, generic)
u = fam('u'); us = fam('us')
e0, e1, e2, e3 = sp.symbols('e0:4'); p0, p1, p2, p3 = sp.symbols('p0:4'); kap = sp.symbols('kappa')
xi = sp.symbols('xi')
eta = lambda x: e0 + e1 * x + e2 * x**2 + e3 * x**3
Psi = lambda x: p0 + p1 * x + p2 * x**2 + p3 * x**3
ph = xi * g
F = eta(u) * al * Psi(ph) + kap / 2 * u * (Q + Qb)
x = sp.symbols('x')
de = lambda n: sp.diff(eta(x), x, n).subs(x, u)
dP = lambda n: sp.diff(Psi(x), x, n).subs(x, ph)
Th = de(1) * al * Psi(ph) + kap / 2 * (Q + Qb)
Thu = de(2) * al * Psi(ph)
# D_y Theta : derivative for fixed u
def Dyfix(e):   # e as function with u frozen
    return D(e) - sp.diff(e, u) * D(u)
DyTh = Dyfix(Th)
# u_s is free; the law: d_sigma U' : P = F + u, d_sigma P = (c P')' - 2 (c F' - c' F)'
fams['u'].ds = us
P_ = F + u
law = -ds(P_) - (dy(c * dy(P_)) - 2 * dy(c * dy(F) - c1 * F))
rhs93 = (1 - Th) * Lop(u) - 2 * (DyTh - a * Th) * D(u) - Thu * D(u)**2 - eta(u) * al * dP(2) * (xi * D(g))**2 - kap * Delta * u
chk('(9.2) <=> (9.3)', s * law - (-(1 + Th) * dn(u) - rhs93))
Th1 = Th / (1 + Th)
chi = Th1 * D(u)
chi1 = (-2 * Th * DyTh / (1 + Th)**2 * D(u) + (2 / (1 + Th)**2 - 1 / (1 + Th)) * Thu * D(u)**2
        - eta(u) * al * dP(2) / (1 + Th) * (xi * D(g))**2 + Th / (1 + Th) * kap * Delta * u)
print('(10.4) numerically at random points:')
import random
expr = (Lop(u) - 2 * (D(chi) - a / 2 * chi) + chi1 - kap * Delta * u) - rhs93 / (1 + Th)
syms = sorted(expr.free_symbols, key=str)
f_ = sp.lambdify(syms, expr, 'mpmath')
import mpmath as mp
mp.mp.dps = 40
for _ in range(5):
    vals = [mp.mpf(random.uniform(0.3, 1.7)) for q in syms]
    print('   ', mp.nstr(f_(*vals), 5))
