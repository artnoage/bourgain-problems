"""Exact check of the identities of Appendix V by a jet calculus (sympy, rational functions).

Basic objects are jets l_j = (d/dy)^j l of the local length l (c = l^2/s, lambda = c^-2), and jets of the other
functions.  dn(.) = s d/ds uses the evolution equations.  Integral identities: the difference of the integrands
must be a total y-derivative; this is tested with the Euler operator (variational derivatives) for every
dependent variable, evaluated exactly at random rational jets.
"""
import sympy as sp, random, sys, time
from fractions import Fraction

ORD = 9
s = sp.Symbol('s', positive=True)
class Fam:
    def __init__(self, name): self.name = name; self.j = [sp.Symbol(f'{name}_{i}') for i in range(ORD+1)]
FAM = {}
EVO = {}          # name -> expression of s d/ds of the 0-jet
def fam(name):
    FAM[name] = Fam(name); return FAM[name].j[0]
def dy(e):
    e = sp.sympify(e); r = 0
    for f in FAM.values():
        for i in range(ORD):
            if e.has(f.j[i]): r += sp.diff(e, f.j[i])*f.j[i+1]
    return r
def dyk(e, k):
    for _ in range(k): e = dy(e)
    return e
_cache = {}
def evojet(name, i):
    if (name, i) not in _cache:
        _cache[(name, i)] = dyk(EVO[name], i)
    return _cache[(name, i)]
def dn(e):
    e = sp.sympify(e); r = s*sp.diff(e, s)
    for f in FAM.values():
        for i in range(ORD+1):
            if e.has(f.j[i]): r += sp.diff(e, f.j[i])*evojet(f.name, i)
    return r

l = fam('l')
c = l**2/s
D = lambda e: l*dy(e)
# (1.1): dc/ds = c c''/2 - c'^2 ; c = l^2/s  =>  s dl/ds
cs = c*dyk(c, 2)/2 - dy(c)**2
EVO['l'] = s*(s/(2*l))*(cs + l**2/s**2)
lam = c**-2
a = D(sp.log(c)); a = l*dy(c)/c
k = s*dyk(c, 2)
e_ = sp.Rational(4, 3) - a**2
p_ = sp.Rational(2, 3) - k
V = (e_ + p_)/2
gam = dn(l**2)/l**2
L = lambda f: s*dy(c*dy(f))
R = sp.Rational

OK = True
def rnd_subs(expr, rng):
    syms = sorted(expr.free_symbols, key=lambda x: x.name)
    return {x: R(rng.randint(1, 40) if x in (s, l) or x.name in POS else rng.randint(-40, 40), rng.randint(1, 23)) for x in syms}
POS = set()
def zero(name, expr, trials=4):
    """expr == 0 identically?  exact evaluation at random rational jets (rational function identity test)"""
    global OK
    rng = random.Random(7)
    expr = sp.sympify(expr)
    bad = 0
    for _ in range(trials):
        sub = rnd_subs(expr, rng)
        v = expr.xreplace(sub)
        v = sp.simplify(v)
        assert v.is_Rational, (name, v)
        if v != 0: bad += 1
    print(f"{'ok  ' if not bad else 'FAIL'} {name}", flush=True)
    if bad: OK = False
def total_derivative(name, expr, trials=2):
    """int expr dy = 0 over a period: all Euler operators vanish"""
    global OK
    expr = sp.sympify(expr); rng = random.Random(11); bad = []
    for f in FAM.values():
        if not any(expr.has(x) for x in f.j): continue
        E = 0
        for i in range(ORD+1):
            if expr.has(f.j[i]):
                E += (-1)**i*dyk(sp.diff(expr, f.j[i]), i)
        E = sp.sympify(E)
        for _ in range(trials):
            v = sp.simplify(E.xreplace(rnd_subs(E, rng)))
            assert v.is_Rational, (name, v)
            if v != 0: bad.append(f.name); break
    print(f"{'ok  ' if not bad else 'FAIL'} {name}   (integral identity; Euler operators){' '+str(bad) if bad else ''}", flush=True)
    if bad: OK = False

T0 = time.time()
# ---------------------------------------------------------------- Section 1
y_ = None
zero('(0) equation of lambda: s d lambda/ds = s (lambda^{1/2})\'\'', dn(lam) - s*dyk(1/c, 2))
f = fam('f'); g = fam('g'); EVO['f'] = 0; EVO['g'] = 0
ft = fam('ft'); EVO['ft'] = 0
zero("l' = a/2", dy(l) - a/2)
zero("s c' = l a", s*dy(c) - l*a)
zero('(1.2) L = D^2 + a/2 D', L(f) - (D(D(f)) + a/2*D(f)))
zero('(1.2) Da = k - a^2/2 = e/2 - p', sp.Abs(0) + (D(a) - (k - a**2/2))**2 + (D(a) - (e_/2 - p_))**2)
zero('(1.2) gamma = 1 + k/2 - a^2 = e - p/2', (gam - (1 + k/2 - a**2))**2 + (gam - (e_ - p_/2))**2)
zero('(1.2) gamma - Da = V', gam - D(a) - V)
zero('(1.2) dn D = D dn + gamma/2 D  (on a function f(y))', dn(D(f)) - gam/2*D(f))
zero('(lf)\' = (D + a/2) f', dy(l*f) - D(f) - a/2*f)
total_derivative('(1.3) int (Df)g = - int f (D+a/2) g', D(f)*g + f*(D(g) + a/2*g))
total_derivative('(1.3) int (Lf)g = int f Lg', L(f)*g - f*L(g))
# ---------------------------------------------------------------- Section 2
zero('dn k = D^2k/2 - 5/4 a Dk + k - 3/2 k^2', dn(k) - (D(D(k))/2 - R(5, 4)*a*D(k) + k - R(3, 2)*k**2))
zero('(2.2)', dn(p_) - (D(D(p_))/2 - R(5, 4)*a*D(p_) - R(3, 2)*k*p_))
Gc = 2*lam - dn(lam)
zero('G = 2 lambda gamma', Gc - 2*lam*gam)
zero('dG/ds = (c G/2)\'\'', dn(Gc) - s*dyk(c*Gc/2, 2))
zero('De = -2a Da', D(e_) + 2*a*D(a))
m = fam('m'); EVO['m'] = s*(c*FAM['m'].j[2] - 2*dy(c)*FAM['m'].j[1])
al = FAM['m'].j[1]
zero('dn m = D^2 m - 5/2 a Dm', dn(m) - (D(D(m)) - R(5, 2)*a*D(m)))
zero('(2.3)', dn(al) - (D(D(al)) - R(3, 2)*a*D(al) - 2*k*al))
Yv = sp.Symbol('Y')     # the coordinate y itself
FAM['Y'] = Fam('Y'); FAM['Y'].j[0] = Yv
y0 = FAM['Y'].j[0]; EVO['Y'] = 0
Qop = lambda F: dn(F) - D(D(F)) + R(5, 2)*a*D(F)
Y1 = {FAM['Y'].j[1]: 1, **{FAM['Y'].j[i]: 0 for i in range(2, ORD+1)}}
zero('Q y = 2 a l', (Qop(y0) - 2*a*l).xreplace(Y1))
zero('Q l = (V/2 + a^2) l', Qop(l) - (V/2 + a**2)*l)
x = m - y0; z = x/l
zero('(2.4) Q(l^2)', Qop(l**2) - l**2*(R(2, 3) + a**2 + p_/2))
zero('(2.4) Q(x^2)', (Qop(x**2) + 4*a*l*x + 2*D(x)**2).xreplace(Y1))
zero('Dx = l(alpha-1), Dz = alpha-1-a z/2', ((D(x) - l*(al - 1))**2 + (D(z) - (al - 1 - a*z/2))**2).xreplace(Y1))
zero('(2.5) Q(z^2)', (Qop(z**2) - (-4*a*z - 2*(al-1)**2 + 4*a*z*(al-1) - z**2*(V + R(7, 2)*a**2))).xreplace(Y1))
zero('(2.5) Q(alpha)', Qop(al) - (a*D(al) + (2*p_ - R(4, 3))*al))
zero('dn log c = k/2 - a^2 = Da/2 - 3/4 a^2', (dn(c)/c - (k/2 - a**2))**2 + (dn(c)/c - (D(a)/2 - R(3, 4)*a**2))**2)
zero('dn a = D^2a/2 - 3/2 a Da + gamma/2 a', dn(a) - (D(D(a))/2 - R(3, 2)*a*D(a) + gam/2*a))
zero('dn a = D^2a/2 - 5/4 a Da + a/2 - 3/8 a^3', dn(a) - (D(D(a))/2 - R(5, 4)*a*D(a) + a/2 - R(3, 8)*a**3))
zero('(2.9)', dn(e_) - (a*D(p_) - a*D(e_)/2 + 3*a**2*(e_/2 - p_) - gam*a**2))
# ---------------------------------------------------------------- Section 3
w = fam('w'); J = fam('J'); d = fam('d'); v = fam('v'); EVO['d'] = 0; EVO['v'] = 0; POS |= {'w_0', 'J_0'}
EVO['w'] = L(w) - d*w; EVO['J'] = -L(J) + v*J
r = D(J)/J; rb = D(w)/w + a/2; rh = r + rb; rho = w*J
zero('(3.3) (D+a/2)(rho f) = rho(rh f + Df)', D(rho*f) + a/2*rho*f - rho*(rh*f + D(f)))
zero('(3.4)', dn(r) - (-L(r) - 2*r*D(r) + V/2*r + D(v)))
ff = V - 2*d
zero('(3.5)', dn(rb) - (D(D(rb)) - a/2*D(rb) + 2*rb*D(rb) + V/2*rb + D(ff)/2))
EVO['f'] = FAM['ft'].j[0]       # f = F(y,n) with free derivative ft
total_derivative('(3.7)', dn(rho*f) - rho*((v - d)*f + L(f) + 2*r*D(f) + dn(f)))
total_derivative('(3.8)', dn(rho*r**2) - rho*((v - d + V)*r**2 + 2*r*D(v) + 2*D(r)**2))
total_derivative('(3.9)', dn(rho*rb**2) - rho*((v - d + V)*rb**2 + rb*D(ff) - 2*D(rb)**2))
total_derivative('(3.13)', dn(rho*al) - rho*al*(-R(4, 3) + v - d + e_/2 + p_ + 2*rh*rb + a*rh + 2*D(rb)))
total_derivative('(3.11) int rho rh^4 = -3 int rho rh^2 D rh', rho*rh**4 + 3*rho*rh**2*D(rh))
# ---------------------------------------------------------------- Section 4, 6
u = fam('u'); cb = fam('cb'); ch = fam('ch'); EVO['cb'] = 0; EVO['ch'] = 0
EVO['u'] = -(L(u) + cb)
zero('(4.2)', dn(D(u)) - (-L(D(u)) + V/2*D(u) - D(cb)))
total_derivative('(5.1) second formula', f*(D(g) - a/2*g) + (D(f) + a*f)*g)
print('elapsed', round(time.time()-T0, 1), 's')
print('ALL OK' if OK else 'SOME FAILED')
