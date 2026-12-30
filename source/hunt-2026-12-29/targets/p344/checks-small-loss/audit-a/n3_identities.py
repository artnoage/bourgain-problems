import sympy as sp, random, math
import numpy as np
# --- 2.2 parabolic rescaling, 2.3(iii), 2.5, 6.1 identities (d=3 symbolic)
d=3
a=sp.Matrix(sp.symbols('a1:4')); xt=sp.Matrix(sp.symbols('X1:4')); s,t,et=sp.symbols('s t et'); xi=sp.Matrix(sp.symbols('u1:4'))
# phase of H: a.x+|a|^2 t + xi~ . s(x+2ta) + eta~ s^2 t
phase=(a.dot(xt)+a.dot(a)*t+xi.dot(s*(xt+2*t*a))+et*s**2*t)
XI=a+s*xi; ETA=a.dot(a)+2*s*a.dot(xi)+s**2*et
assert sp.expand(phase-(XI.dot(xt)+ETA*t))==0
assert sp.expand((ETA-XI.dot(XI))-s**2*(et-xi.dot(xi)))==0
# 2.5
c=sp.Matrix(sp.symbols('c1:4')); om=sp.Matrix(sp.symbols('o1:4')); sig,eta=sp.symbols('sig eta')
lhs=(eta+sig)-(xi+om).dot(xi+om); rhs=(eta-xi.dot(xi))+(sig-2*c.dot(om))-2*(xi-c).dot(om)-om.dot(om)
assert sp.expand(lhs-rhs)==0
# 6.1  xi = (s+rho) e + xi'' ; eta' = eta -2 s rho - s^2 (take e = e_1)
rho,x1,S0=sp.symbols('rho x1 S0'); y2,y3,z2,z3=sp.symbols('y2 y3 z2 z3')
etap=eta-2*S0*rho-S0**2
assert sp.expand((etap-(z2**2+z3**2))-((eta-((S0+rho)**2+z2**2+z3**2))+rho**2))==0
assert sp.expand(((S0+rho)*x1+z2*y2+z3*y3+t*eta)-((S0*x1+S0**2*t)+rho*(x1+2*S0*t)+(z2*y2+z3*y3)+t*etap))==0
print("identities 2.2, 2.5, 6.1: OK")
# --- 2.3 (iv),(v): numerical sup of |Z|_{tau'} 2^{j'-j}/|Z|_tau
rng=random.Random(0)
for d in (2,3,5):
    worst=0
    for _ in range(200000):
        j=rng.randint(0,6); jp=j+rng.randint(0,6)
        ct=[ (rng.randint(0,2**j-1)+0.5)/2**j for _ in range(d)]
        # random subcube
        ctp=[ (math.floor((c-0.5/2**j)*2**jp+1e-9)+rng.randint(0,2**(jp-j)-1)+0.5)/2**jp for c in ct]
        t=rng.choice([0,1,-1])*2**rng.uniform(-4,16); v=[rng.gauss(0,1)*2**rng.uniform(-4,12) for _ in range(d)]
        x=[v[i]-2*t*ct[i] for i in range(d)]
        A=2**-j*math.sqrt(sum(q*q for q in v))+2**(-2*j)*abs(t)
        w=[x[i]+2*t*ctp[i] for i in range(d)]
        B=2**-jp*math.sqrt(sum(q*q for q in w))+2**(-2*jp)*abs(t)
        worst=max(worst,B*2**(jp-j)/A)
    print("d",d,"sup ratio in 2.3(iv)",round(worst,3),"<= C_d =",round(2+2*math.sqrt(d),3)); assert worst<=2+2*math.sqrt(d)
# --- exponent bookkeeping of 2.6, 5.1, 6.1 (symbolic)
q,k,V,J,n=sp.symbols('q k V J n',positive=True)
# near planks: 2^{-k(q-1)} V^{-(q-1)/q} 2^{-k} V^{-1/q} V 2^{kq} = 1
assert sp.simplify(-k*(q-1)-k+k*q)==0 and sp.simplify(-(q-1)/q-1/q+1)==0
# 6.1: exponents
qp=sp.symbols('qp',positive=True)
assert sp.simplify(1/qp-(qp-1)**2/qp-(2-qp))==0
assert sp.simplify((qp-1)/qp+(qp-1)**2/qp-(qp-1))==0
th=qp-sp.Rational(1,2)
assert sp.simplify(th*(2*qp-2)+(1-th)*2*qp-1)==0               # Hoelder for sum M
assert sp.simplify((2-qp)*th+(1-qp)*(1-th)-sp.Rational(1,2))==0  # power of N
print("exponents 2.6, 6.1 and of the second derivation: OK")
