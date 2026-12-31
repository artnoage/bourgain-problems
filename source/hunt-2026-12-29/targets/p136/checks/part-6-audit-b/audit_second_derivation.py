#!/usr/bin/env python3
"""Numerical sanity test of the exact identities used in the auditor's second derivation of the quadratic term of H_K:
   (T1)  1/2 int u^2 = sum 2 pi n I_n                                  with I_n=(2/pi) int_{g_n} q_n d lambda,  q_n=arccosh(|Delta|/2)
   (T2)  H(u) = sum (2 pi n)^3 I_n - 16 sum n int_{g_n} q_n^3 d lambda
   (T3)  16 n int q_n^3 / I_n^2 -> 3  for u->0, for every n (no influence of the other modes at this order)
Also: J_2 conserved (exact symbolic check in Fourier space) and J_2 = sum (2 pi n)^5 I_n + O(I^2)."""
import mpmath as mp, numpy as np
from audit_hill import coeffs, edges, make_u_taylor, Delta, energies, LD, PI

def gap_integrals(c, NG=9, nodes=28, steps=20, deg=32):
    lam0, E = edges(c, NG=NG)
    UT = make_u_taylor(c, steps, deg)
    I, Q3 = {}, {}
    for n in range(1, NG+1):
        lo, hi = E[n]; r = (hi-lo)/2; m = (hi+lo)/2
        if r < mp.mpf(10)**(-15): I[n] = Q3[n] = mp.mpf(0); continue
        th = np.array([PI*(j+1)/(nodes+1) for j in range(nodes)], dtype=LD)
        rl = LD(mp.nstr(r, 25))
        lams = LD(mp.nstr(m, 25)) + rl*np.cos(th)
        d = np.abs(Delta(lams, UT))/2 - 1
        q = 2*np.arcsinh(np.sqrt(np.maximum(d, 0)/2))
        I[n] = mp.mpf(2)/mp.pi*mp.mpf(str(np.sum(PI/(nodes+1)*rl*np.sin(th)*q)))
        Q3[n] = mp.mpf(str(np.sum(PI/(nodes+1)*rl*np.sin(th)*q**3)))
    return I, Q3

def J2(c):
    w = 2*mp.pi
    s2 = sum((w*k)**4*abs(v)**2 for k, v in c.items())/2
    s3 = 5*sum(c[k]*c[l]*(1j*w*l)*c[-k-l]*(1j*w*(-k-l)) for k in c for l in c if (-k-l) in c)
    s4 = mp.mpf(5)/2*sum(c[k]*c[l]*c[n]*c[-k-l-n] for k in c for l in c for n in c if (-k-l-n) in c)
    return (s2+s3+s4).real

tests = {'modes 1,2': {1: (1.0, 0.3), 2: (-0.7, 0.9)}, 'modes 1,2,3,4': {1: (0.6, 0.2), 2: (-0.5, 0.7), 3: (0.9, -0.3), 4: (0.4, 0.8)}}
for name, md in tests.items():
    print(name)
    for e in (2.0, 1.0, 0.5, 0.25):
        c = coeffs(mp.mpf(e), md); I, Q3 = gap_integrals(c); J0, H = energies(c)
        t1 = J0-sum(2*mp.pi*n*x for n, x in I.items())
        t2 = H-sum((2*mp.pi*n)**3*x for n, x in I.items())+16*sum(n*x for n, x in Q3.items())
        rat = [mp.nstr(16*n*Q3[n]/I[n]**2, 8) for n in sorted(md)]
        S5 = sum((2*mp.pi*n)**5*x for n, x in I.items())
        nf = 10*sum(2*mp.pi*n*x for n, x in I.items())**2-10*sum((2*mp.pi*n)**2*x**2 for n, x in I.items())
        r = J2(c)-S5
        print("  eps=%-5s (T1) %s (T2) %s (T3) 16n int q^3/I_n^2: %s | J_2-S5=%s, normal form of order 2: %s" % (e, mp.nstr(t1, 3), mp.nstr(t2, 3), rat, mp.nstr(r, 8), mp.nstr(nf, 8)))

# exact: d/dt J_2=0 along u_t=-u_xxx+6uu_x. Polynomial identity in jets, integration by parts via Euler operator.
import sympy as sp
x = sp.symbols('x'); U = sp.Function('u')(x)
d = lambda f, n=1: sp.diff(f, x, n)
ut = -d(U, 3)+6*U*d(U)
def ddt(density_in):   # density as function of u,u1,u2
    u0, u1, u2 = sp.symbols('u0 u1 u2')
    sub = {u0: U, u1: d(U), u2: d(U, 2)}
    return sum(sp.diff(density_in(u0, u1, u2), a).subs(sub)*d(ut, k) for k, a in enumerate((u0, u1, u2)))
def euler(expr, order=12):
    j = sp.symbols('j0:%d' % (2*order+2))
    e = sp.expand(expr.doit())
    for k in range(order, -1, -1): e = e.subs(sp.Derivative(U, (x, k)) if k > 1 else (sp.Derivative(U, x) if k == 1 else U), j[k])
    def Dx(f): return sum(sp.diff(f, j[k])*j[k+1] for k in range(2*order+1))
    tot = 0
    for k in range(order+1):
        g = sp.diff(e, j[k])
        if g == 0: continue
        for _ in range(k): g = sp.expand(Dx(g))
        tot += (-1)**k*g
    return sp.expand(tot)
for nm, dens in {'J_0': lambda a, b, c: a**2/2, 'J_1': lambda a, b, c: b**2/2+a**3, 'J_2': lambda a, b, c: c**2/2+5*a*b**2+sp.Rational(5, 2)*a**4}.items():
    print(nm, "conserved (Euler operator of d/dt density = 0):", euler(ddt(dens)) == 0)
