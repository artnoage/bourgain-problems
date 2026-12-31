#!/usr/bin/env python3
"""Signs in 35.1, exact.  (1) linear KdV u_t=-u_xxx in the text's basis (sqrt2 cos, +sqrt2 sin) and in [HK]'s basis (sqrt2 cos, sqrt2 sin 2 pi k x with k<0);
(2) compare with (35.1) and with [HK] (3.7); (3) the symplectic forms."""
import sympy as sp
x,t=sp.symbols('x t',real=True); n=sp.symbols('n',positive=True,integer=True)
a,b=sp.symbols('a b',real=True)
c=sp.sqrt(2)*sp.cos(2*sp.pi*n*x); s=sp.sqrt(2)*sp.sin(2*sp.pi*n*x)
w=(2*sp.pi*n)**3
def coeff(f): return [sp.simplify(sp.integrate(sp.expand(f*g),(x,0,1))) for g in (c,s)]
u=a*c+b*s
da,db=coeff(-sp.diff(u,x,3))
print("text basis : d/dt u_n =",da,",  d/dt u_-n =",db)
assert sp.simplify(da-w*b)==0 and sp.simplify(db+w*a)==0
# (35.1) with H=w I, I=(v_n^2+v_-n^2)/2 : dot v_n = dH/dv_-n = w v_-n, dot v_-n=-w v_n   -> agrees
# HK basis: e_-n = sqrt2 sin(2 pi (-n) x) = -s ; coefficient b' = -b
ap,bp=sp.symbols("ap bp",real=True)
up=ap*c-bp*s
f=-sp.diff(up,x,3); dap=coeff(f)[0]; dbp=sp.simplify(-coeff(f)[1])
print("[HK] basis : d/dt u_n =",dap,",  d/dt u_-n =",dbp)
J=sp.Matrix([[0,-1],[1,0]]); rhs=w*J*sp.Matrix([ap,bp])
assert sp.simplify(dap-rhs[0])==0 and sp.simplify(dbp-rhs[1])==0
print("[HK] (3.7) dot v_j = J (dH_K/dI_j) v_j holds in the [HK] basis; (35.1) holds in the text's basis: OK")
# forms: omega_G(xi,eta)=<(-d_x)^{-1} xi, eta>
def dinv(f): 
    al,be=coeff(f); return sp.expand(al*s-be*c)/(2*sp.pi*n)     # primitive with mean zero
def om(f,g): return sp.simplify(sp.integrate(sp.expand(-dinv(f)*g),(x,0,1)))
print("omega_G(c,s) =",om(c,s),"  => text basis: omega_G = -(2 pi n)^-1 du_n^du_-n = - dv_n^dv_-n ;  omega_G(c,-s) =",om(c,-s),"=> [HK] basis: + dv_n^dv_-n")
assert sp.simplify(om(c,s)+1/(2*sp.pi*n))==0
print("ALL OK")
