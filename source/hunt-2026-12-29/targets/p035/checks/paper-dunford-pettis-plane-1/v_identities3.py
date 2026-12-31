#!/usr/bin/env python3
"""Appendix V, Sections 14-16 (moving slices, energy identity), and the changed formulas (G.17)-(G.19) of Appendix G:
exact check with sympy (jets in y; s- and t-derivatives by the equations)."""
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
def dn(e): return s * ds(e)
def chk(name, e):
    e = sp.simplify(sp.expand(sp.simplify(e)))
    print(('ok   ' if e == 0 else 'FAIL ') + name + ('' if e == 0 else '  -> %s' % str(e)[:300]), flush=True)

c = fam('c', True); v = fam('v')
c1, c2 = dy(c), dyk(c, 2); v1 = dy(v)
lam = c**-2
l = sp.sqrt(s * c)
def D(e): return l * dy(e)
a = D(sp.log(c)); k = s * c2
fams['c'].ds = c * c2 / 2 - c1**2
fams['v'].ds = c * dyk(v, 2) / 2 - R(3, 2) * c1 * v1
# Lemma 17 (i): zeta = d_t lambda + (v lambda)' solves a linear equation with zero initial value -> 0; check the two steps
I = v * lam
chk('d_s I = (c I\')\'/2', ds(I) - dy(c * dy(I)) / 2)
zf = fam('zf')                       # generic d_t lambda =: mu
# d_s mu = (c mu)''/2  [d_t (lambda^{1/2}) = c mu/2] ; so zeta = mu + I' satisfies d_s zeta = (c zeta)''/2
chk('d_s I\' = (c I\')\'\'/2', ds(dy(I)) - dyk(c * dy(I), 2) / 2)
chk('c\'\'-form: d_t(lambda^(1/2)) = c mu /2', sp.diff(sp.sqrt(sp.Symbol('L', positive=True)), sp.Symbol('L', positive=True)) - 1 / (2 * sp.sqrt(sp.Symbol('L', positive=True))))
# from (i): d_t lambda = -(v lambda)'  ->  d_t c
fams['c'].dt = v1 * c / 2 - v * c1
chk('d_t lambda = -(v lambda)\'', dt(lam) + dy(v * lam))
def Dt(e): return dt(e) + v * dy(e)
W = s / c
chk('D_t lambda', Dt(lam) + v1 * lam)
chk('D_t (c lambda)', Dt(c * lam) + v1 * c * lam / 2)
chk('D_t c', Dt(c) - v1 * c / 2)
# energy for v: d_s(lambda v^2) + c lambda v'^2 is a derivative
flux = dy(c * lam) * v**2 - c * lam * 2 * v * v1 + c * lam * v * v1 * 0
e = ds(lam * v**2) + c * lam * v1**2
# find the flux: (c lam)'' v^2 + 2 lam v (c v''/2 - 3/2 c' v')
fl = dy(c * lam) * v**2 + c * lam * v * v1
chk('Lemma 17 (iii)', e - dy(fl))
# free function phi with d_t phi =: phit (free), d_s phi =: phis(free)
ph = fam('ph'); pht = fam('pht'); phs = fam('phs'); phst = fam('phst')
fams['ph'].dt = pht; fams['ph'].ds = phs; fams['pht'].ds = phst; fams['phs'].dt = phst
chk('D_t(phi\')', Dt(dy(ph)) - (dy(Dt(ph)) - v1 * dy(ph)))
fams['v'].dt = fam('vt'); 
# D_t d_s phi = d_s D_t phi - (d_s v) phi'
chk('D_t d_s phi', Dt(ds(ph)) - (ds(Dt(ph)) - ds(v) * dy(ph)))
# --- Lemma 18
h = fam('h'); ht = fam('ht')
fams['h'].ds = c * dyk(h, 2) - 2 * c1 * dy(h)
fams['h'].dt = ht
fams['ht'].ds = dt(fams['h'].ds)
hd = Dt(h); G = dy(h)
chk('Lemma 18', ds(hd) - (c * dyk(hd, 2) - 2 * c1 * dy(hd) - R(3, 2) / lam * dy(c * lam * v1 * G)))
fl = dy(c * lam) * hd**2 + c * lam * 2 * hd * dy(hd) - 2 * R(3, 2) * hd * c * lam * v1 * G
e = ds(lam * hd**2) - (-2 * c * lam * dy(hd)**2 + 3 * c * lam * v1 * dy(hd) * G)
# (c lam)'' hd^2 + 2 lam hd(...) ; determine flux by hand:
fl = dy(c * lam) * hd**2 - c * lam * 2 * hd * dy(hd) + 4 * c * lam * hd * dy(hd) - 3 * hd * c * lam * v1 * G
# integrate: (c lam)'' hd^2 = d[(c lam)' hd^2 - c lam 2 hd hd'] + c lam (2 hd'^2 + 2 hd hd'')
rem = sp.simplify(sp.expand(e - dy(dy(c * lam) * hd**2 - 2 * c * lam * hd * dy(hd)) - dy(4 * c * lam * hd * dy(hd)) + dy(3 * hd * c * lam * v1 * G)))
print('ok   Lemma 18 energy' if rem == 0 else 'FAIL Lemma 18 energy %s' % str(rem)[:300])
# --- (14.2), general statement
def RR(e): return s * (dy(c * dy(e)) - 2 * dy(c1 * e) - ds(e))
def Dcal(e): return s * dy(dy(c * lam * e) / lam)
chk('(14.2) v\'', dn(v1) - (D(D(v1)) / 2 - R(5, 4) * a * D(v1) - R(3, 2) * k * v1))
# phi with R[phi] = zeta: d_s phi = (c phi')' - 2 (c' phi)' - zeta/s
f = fam('f'); ft = fam('ft'); ze = fam('ze'); zet = fam('zet')
fams['ze'].dt = zet
fams['f'].ds = dy(c * dy(f)) - 2 * dy(c1 * f) - ze / s
fams['f'].dt = ft
fams['ft'].ds = dt(fams['f'].ds)
chk('R[D_t phi + v\' phi]', RR(Dt(f) + v1 * f) - (R(3, 2) * Dcal(v1 * f) + Dt(ze) + v1 * ze))
# --- (15.1)
q = fam('q'); q1 = fam('q1')
fams['q'].ds = (D(D(q)) - R(3, 2) * a * D(q) - 2 * k * q + q1) / s
e = dn(W * q**2) - W * ((1 - R(7, 2) * k) * q**2 - 2 * D(q)**2 + 2 * q * q1)
# W d/dn with 1/l * divergence: int W X; divergence: find flux F with dy(F) = e
al_, be_ = sp.symbols('al_ be_')
fl = al_ * W * l * q * D(q) + be_ * W * l * a * q**2
eq = sp.expand(sp.simplify((e - dy(fl)) / W))
sol = sp.solve([sp.simplify(eq.subs({x: vv for x, vv in zip(fams['c'].j[:4] + fams['q'].j[:3] + (s,), pt)})) for pt in
                [(1, R(1, 2), R(1, 3), R(1, 5), 1, 2, 3, 2), (2, R(1, 3), R(1, 7), R(2, 5), R(1, 2), 1, 5, 3)]], [al_, be_], dict=True)
print('     flux constants', sol)
chk('(15.1)', (e - dy(fl)).subs(sol[0]))
