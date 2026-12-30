# exact check of (8.1)-(8.3) and of the exponents in Section 5, on a rational grid and by sympy for the ratios
from fractions import Fraction as F
import sympy as sp
x=sp.symbols('x',positive=True)      # x=q-1 in (0,1); p=2+2x, 4-p=2(1-x), 2-q=1-x
q=1+x; p=2+2*x; four=2*(1-x)
cn=(1-x)/100; cb=cn/64; c6=cb/8; eI=(q-1)/4*c6; c5=(q-1)/8*eI; c3=c5/8; c4=c3/16; ccut=c4/16; eB=four/4*ccut; c0=(q-1)/16*eB; c1=c0/3; cp=28*cn/(q-1)
ap=sp.Rational(1,2)-sp.Rational(1,2**12)
ineq={
 '8.1a c5<=cn/2^8': cn/2**8-c5,
 '8.1b': cb-(eI+2*c5+2*c6),
 '8.1c': c6*(q-1)-(c5+eI),
 '8.1d': eI*(q-1)-q*c5,
 '8.2a': ccut*four-(4*c0+2*eB),
 '8.2b': eB*(q-1)-p*c0,
 '8.2c': 2*(q-1)-(eB+p*c0),
 '8.3a': ap*c4-(c5*(1-2*ap)+3*c0+2*eB+ccut*(p-2)),
 '8.3b': 2*ap*c5-(q*c3+3*c0),
 '8.3c': ap*c3-(q*c4+5*c0),
}
for k,e in ineq.items():
    m = 0 if k=='8.1a c5<=cn/2^8' else 4*c1
    f=sp.factor(sp.simplify(e-m))
    num,den=sp.fraction(sp.together(f))
    # sign on (0,1): find real roots of numerator in (0,1)
    pn=sp.Poly(sp.expand(num),x); pd=sp.Poly(sp.expand(den),x)
    r=[rt for rt in sp.real_roots(pn) if 0<rt<1]+[rt for rt in (sp.real_roots(pd) if pd.degree()>0 else []) if 0<rt<1]
    val=f.subs(x,sp.Rational(1,2))
    print(k, 'margin 4c1 included' if m!=0 else '', ' roots in (0,1):',r,' sign at 1/2:',sp.sign(val))
# Section 5 exponents (with c5 replaced by its maximal value cn/2^8)
c5m=cn/2**8
for name,e in {'N: -q cn':-q*cn,'Z: 4c5-cn/8':4*c5m-cn/8,"X': -cn/16+2q c5":-cn/16+2*q*c5m}.items():
    d=sp.simplify(-cn/64-e); print(name,'<= -cn/64 :',[sp.simplify(d.subs(x,sp.Rational(k,20)))>0 for k in range(1,20)].count(True)==19)
print('81 cn + 2c5 <1 :', sp.Rational(81,100)+sp.Rational(2,25600)<1)
print("nu^{-13} alpha^{-c'(q-1)/2} <= nu : 13cn - c'(q-1)/2 + cn =",sp.simplify(13*cn-cp*(q-1)/2+cn))
print("low part: 23 cn -(2-q) + cn <0:", sp.simplify(24*cn-(1-x)))
