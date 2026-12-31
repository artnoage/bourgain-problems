#!/usr/bin/env python3
"""Appendix V: exact check of the differential identities in Sections 1-4, 8 with sympy.
Every function of (y,s) is represented by jets; time derivatives are replaced by the equations."""
import sympy as sp

s = sp.symbols('s', positive=True)
NJ = 9
c = sp.symbols('c0:%d' % NJ, positive=True)      # c, c', c'', ...
# further unknown functions with their y-jets
def jets(name, n=NJ): return sp.symbols(name + '_0:%d' % n)
m = jets('m'); al = None
w = sp.symbols('w_0:%d' % NJ, positive=True); J = sp.symbols('J_0:%d' % NJ, positive=True)
d = jets('d'); vv = jets('vv')                    # killing rates d, \mathfrak v (free functions)
h = jets('h'); u = jets('u'); chi = jets('chi'); lam_free = jets('lf')

families = [c, m, w, J, d, vv, h, u, chi]

def dy(e):
    r = 0
    for fam in families:
        for i in range(len(fam) - 1):
            r += sp.diff(e, fam[i]) * fam[i + 1]
    return r

def dyk(e, k):
    for _ in range(k): e = dy(e)
    return e

l = sp.sqrt(s * c[0])
def D(e): return l * dy(e)
a = D(sp.log(c[0])); k = s * c[2]
E = sp.Rational(4, 3) - a**2; P = sp.Rational(2, 3) - k
V = (E + P) / 2
def Lop(e): return s * dy(c[0] * dy(e))

# time derivatives d/ds of the zeroth jets
dc = c[0] * c[2] / 2 - c[1]**2
dm = c[0] * m[2] - 2 * c[1] * m[1]
dh = c[0] * h[2] - 2 * c[1] * h[1]
# w, J in the variable n = log s : d_n w = L w - d w, d_n J = - L J + vv J   ->  d/ds = (1/s) d_n
dw = (Lop(w[0]) - d[0] * w[0]) / s
dJ = (-Lop(J[0]) + vv[0] * J[0]) / s

rhs = {0: dc, 1: dm, 2: dw, 3: dJ, 6: dh}
cache = {}
def ds(e):
    r = sp.diff(e, s)
    for idx, base in rhs.items():
        fam = families[idx]
        for i in range(len(fam)):
            de = sp.diff(e, fam[i])
            if de != 0:
                key = (idx, i)
                if key not in cache:
                    cache[key] = dyk(base, i)
                r += de * cache[key]
    # free functions d, vv, u, chi must not be differentiated in time here
    for idx in (4, 5, 7, 8):
        for q in families[idx]:
            assert sp.diff(e, q) == 0, 'free function differentiated in time'
    return r
def dn(e): return s * ds(e)

def chk(name, e):
    e = sp.simplify(sp.expand(sp.simplify(e)))
    print(('ok   ' if e == 0 else 'FAIL ') + name + ('' if e == 0 else '  -> %s' % e), flush=True)

gam = dn(sp.log(l**2))
half = sp.Rational(1, 2)
# 1
lam = c[0]**-2
chk('fast diffusion <=> (1.1)', ds(lam) - dyk(1 / c[0], 2))
chk('d_s lambda = (c lambda)\'\'', ds(lam) - dyk(c[0] * lam, 2))
chk('l\' = a/2', dy(l) - a / 2)
chk('s c\' = l a', s * c[1] - l * a)
f = m[0]
chk('L = D^2 + a/2 D', Lop(f) - D(D(f)) - a / 2 * D(f))
chk('Da = k - a^2/2', D(a) - k + a**2 / 2)
chk('Da = E/2 - P', D(a) - E / 2 + P)
chk('gamma = 1 + k/2 - a^2', gam - 1 - k / 2 + a**2)
chk('gamma = E - P/2', gam - E + P / 2)
chk('gamma - Da = V', gam - D(a) - V)
chk('d_n D = D d_n + gamma/2 D', dn(D(f)) - D(dn(f)) - gam / 2 * D(f))
# Lemma 1
chk('(2.2)', dn(P) - (half * D(D(P)) - sp.Rational(5, 4) * a * D(P) - sp.Rational(3, 2) * k * P))
G = 2 * lam - s * ds(lam)
chk('G = 2 lambda gamma', G - 2 * lam * gam)
chk('d_s G = (c G/2)\'\'', ds(G) - dyk(c[0] * G / 2, 2))
chk('D E = -2 a Da', D(E) + 2 * a * D(a))
# Lemma 2
alpha = m[1]
chk('alpha: d_s alpha = (c alpha\')\' - 2 (c\' alpha)\'', ds(alpha) - dy(c[0] * dy(alpha)) + 2 * dy(c[1] * alpha))
chk('d_n m = D^2 m - 5/2 a D m', dn(m[0]) - D(D(m[0])) + sp.Rational(5, 2) * a * D(m[0]))
chk('(2.3)', dn(alpha) - (D(D(alpha)) - sp.Rational(3, 2) * a * D(alpha) - 2 * k * alpha))
def Q(e): return dn(e) - D(D(e)) + sp.Rational(5, 2) * a * D(e)
chk('Q l = (V/2 + a^2) l', Q(l) - (V / 2 + a**2) * l)
chk('Q(l^2)', Q(l**2) - l**2 * (sp.Rational(2, 3) + a**2 + P / 2))
# x = m - y : use the jets of m with x_0 = m_0 - y; Qy = 2 a l
x = sp.symbols('x')
# treat x as m_0 - y: D x = l (alpha - 1), Q x = - 2 a l
Dx = l * (alpha - 1)
Qx = -2 * a * l
chk('Q y = 2 a l', -D(l) + sp.Rational(5, 2) * a * l - 2 * a * l)
Qx2 = 2 * x * Qx - 2 * Dx**2
chk('Q(x^2)', Qx2 - (-4 * a * l * x - 2 * Dx**2))
z = sp.symbols('z')   # z = x/l
# Q(x^2) = Q(z^2 l^2) = z^2 Q(l^2) + l^2 Q(z^2) - 2 D(z^2) D(l^2)
Dz = alpha - 1 - a / 2 * z
Qz2 = (Qx2.subs(x, z * l) - z**2 * Q(l**2) + 2 * (2 * z * Dz) * D(l**2)) / l**2
chk('Q(z^2)', Qz2 - (-4 * a * z - 2 * (alpha - 1)**2 + 4 * a * z * (alpha - 1) - z**2 * (V + sp.Rational(7, 2) * a**2)))
chk('Q alpha', Q(alpha) - (a * D(alpha) + (2 * P - sp.Rational(4, 3)) * alpha))
# Lemma 3
chk('d_n a', dn(a) - (half * D(D(a)) - sp.Rational(3, 2) * a * D(a) + gam / 2 * a))
chk('d_n a, second form', dn(a) - (half * D(D(a)) - sp.Rational(5, 4) * a * D(a) + a / 2 - sp.Rational(3, 8) * a**3))
chk('(2.9)', dn(E) - (a * D(P) - a / 2 * D(E) + 3 * a**2 * (E / 2 - P) - gam * a**2))
# Section 3
r = D(sp.log(J[0])); rb = D(sp.log(w[0] * l)); rh = r + rb
def dn_free(e):          # allows vv, d without time derivative (they only appear undifferentiated in n)
    return dn(e)
chk('(3.4)', dn(r) - (-Lop(r) - 2 * r * D(r) + V / 2 * r + D(vv[0])))
ff = V - 2 * d[0]
chk('(3.5)', dn(rb) - (D(D(rb)) - a / 2 * D(rb) + 2 * rb * D(rb) + V / 2 * rb + half * D(ff)))
rho = w[0] * J[0]
def div(e): return D(e) + a / 2 * e         # integral of div(e) is 0
F = m[0]
chk('(3.3)', div(rho * F) - rho * (rh * F + D(F)))
# (3.7): d_n(rho F) - rho[(vv-d)F + LF + 2 r DF + d_n F] is a divergence: = div( J DwF - ... )
lhs = dn(rho * F) - rho * ((vv[0] - d[0]) * F + Lop(F) + 2 * r * D(F) + dn(F))
flux = F * J[0] * D(w[0]) - F * w[0] * D(J[0]) - w[0] * J[0] * D(F)
chk('(3.7)', lhs - div(flux))
F2 = r**2
chk('(3.8) integrand', Lop(F2) + 2 * r * D(F2) + dn(F2) - (2 * D(r)**2 + V * r**2 + 2 * r * D(vv[0])))
F3 = rb**2
lhs = rho * (Lop(F3) + 2 * r * D(F3) + dn(F3)) - rho * (V * rb**2 + rb * D(ff) - 2 * D(rb)**2)
# must be a divergence: div(rho*D(F3)) + div(rho*2*rb*D(rb))
chk('(3.9)', lhs - div(rho * D(F3)) - div(rho * 2 * rb * D(rb)))
lhs = rho * (Lop(alpha) + 2 * r * D(alpha) + dn(alpha)) + rho * (vv[0] - d[0]) * alpha
rh_ = rho * alpha * (-sp.Rational(4, 3) + vv[0] - d[0] + E / 2 + P + 2 * rh * rb + a * rh + 2 * D(rb) + D(0 * a))
# (2D^2 alpha): div(2 rho D alpha) ; then -(2 rb + a) D alpha : div( -rho (2 rb + a) alpha )
chk('(3.13)', lhs - rh_ - div(2 * rho * D(alpha)) + div(rho * (2 * rb + a) * alpha))
# Section 4
U = u[0]
chk('D L u = L D u + Da/2 D u', D(Lop(U)) - Lop(D(U)) - D(a) / 2 * D(U))
