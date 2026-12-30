# exact tests for 4.3-4.6: orbit formula, integer points, B^*, degrees of the resultant B_2, G_pm
import random
from fractions import Fraction as F
import sympy as sp
random.seed(5)
u,s,w,j,l,m=sp.symbols('u s w j l m')
def fl(q): return q.numerator//q.denominator
def orbit_check(tau,trials=20):
    for _ in range(trials):
        x,y,o1,o2=[F(random.randrange(0,10**6),10**6) for _ in range(4)]
        X,Y=x,y
        for k in range(0,30):
            al=k*o1+F(tau*k*(k-1),2)*o2
            assert X==x+tau*k*y+al and Y==y+k*o2
            sj=Y-fl(Y); Xj=X-fl(X); lj=fl(Y); mj=fl(X)
            assert 0<=sj<1 and 0<=Xj<1
            # Psi-type formulas of 4.4
            assert lj==y+k*o2-sj and mj==x+tau*k*y+al-Xj
            assert abs(lj)<=k+1 and abs(mj)<= 2+k+abs(tau)*k+abs(tau)*k*k
            X,Y=X+tau*Y+o1,Y+o2
    return True
print("orbit and integer points:",[orbit_check(t) for t in (-7,-1,0,1,2,13)])
def randpoly(vars_,d):
    from itertools import product
    P=0
    for e in product(range(d+1),repeat=len(vars_)):
        if sum(e)<=d:
            t=random.randrange(-3,4)
            for v,a in zip(vars_,e): t=t*v**a
            P+=t
    return sp.expand(P)
def star(B,tau,x,y,o1,o2):
    al=u*o1+sp.Rational(tau,2)*u*(u-1)*o2
    return sp.expand(B.subs({j:u,l:y+u*o2-s,m:x+tau*u*y+al-w},simultaneous=True))
for tau in (-2,0,1,3):
    for d1 in (1,2,3):
        mx=0; mu=0
        for _ in range(3):
            x,y,o1,o2=[sp.Rational(random.randrange(1,97),97) for _ in range(4)]
            P1=randpoly((j,l,m),d1); P2=randpoly((j,l,m),d1)
            A=star(P1,tau,x,y,o1,o2); B=star(P2,tau,x,y,o1,o2)
            du=max(sp.degree(A,u),sp.degree(B,u)); mu=max(mu,du)
            # degree of coefficients in (s,w)
            for Q in (A,B):
                for c in sp.Poly(Q,u).all_coeffs():
                    assert sp.Poly(c,s,w).total_degree()<=d1 or c==0
            if d1<=2:
                R=sp.resultant(A,B,u); R=sp.expand(R)
                if R!=0: mx=max(mx,sp.Poly(R,s,w).total_degree())
        assert mu<=2*d1
        print("tau",tau,"d1",d1,"max deg_u",mu,"max deg B2",mx,"bound 4 d1^2 =",4*d1*d1)
