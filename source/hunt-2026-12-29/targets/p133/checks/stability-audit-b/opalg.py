# exact operator algebra: differential operators with coefficients polynomial in v=theta=-tanh 2y, v' = 2(v^2-1), w=1-v^2
import sympy as sp
from math import comb
v=sp.symbols('v')
def dy(c): return sp.expand(sp.diff(c,v)*2*(v**2-1))
def mul(A,B):
    R={}
    for n,a in A.items():
        for m,b in B.items():
            c=b
            for i in range(n+1):
                # a d^n (b .) = sum_i C(n,i) a b^(i) d^(n-i)
                if i>0: c=dy(c)
                R[n-i+m]=sp.expand(R.get(n-i+m,0)+comb(n,i)*a*c)
    return {k:e for k,e in R.items() if sp.expand(e)!=0}
def add(A,B,s=1):
    R=dict(A)
    for k,b in B.items(): R[k]=sp.expand(R.get(k,0)+s*b)
    return {k:e for k,e in R.items() if sp.expand(e)!=0}
one=sp.Integer(1); w=1-v**2
D={1:one,0:-v}; Ds={1:-one,0:-v}
Lp={2:-one,0:1-15*w}; Lm={2:-one,0:1-3*w}
P=lambda *a: __import__('functools').reduce(mul,a)
print('L-=D*D :',add(P(Ds,D),Lm,-1), ' DD*=-d2+1+w :',add(P(D,Ds),{2:-one,0:1+w},-1))
print('(1.10):',add(P(D,Lp,Ds),P(Ds,Lm,D),-1))
T0=P(D,D,Ds,Ds)
print('(1.11):',add(P(D,D,D,Lp,Lm),P(T0,D,D,D),-1))
d={1:one}
T=add({4:one},P(d,{0:2+6*w},d),-1); T=add(T,{0:1-26*w+45*w**2})
print('(1.12):',add(T0,T,-1))
# (1.15) by linear algebra in jets: G''=lam Z/c, Z''=lam c G
lam,G,Z,Gp,Zp,c,cp,p0,p1,p2,p3=sp.symbols('lam G Z Gp Zp c cp p0 p1 p2 p3')
def Dy(e):
    return sp.expand(sp.diff(e,G)*Gp+sp.diff(e,Z)*Zp+sp.diff(e,Gp)*lam*Z/c+sp.diff(e,Zp)*lam*c*G+sp.diff(e,c)*cp+sp.diff(e,p0)*p1+sp.diff(e,p1)*p2+sp.diff(e,p2)*p3)
br=2*p0*Gp*Zp-lam*p0*(Z**2/c+c*G**2)-p1*(Gp*Z+G*Zp)+p2*G*Z
t=cp/(2*c)
rhs=(p3*c*G*Z-lam*(2*p1-2*t*p0)*Z**2-lam*(2*p1+2*t*p0)*(c*G)**2)/c
print('(1.15):',sp.simplify(Dy(br)-rhs))
