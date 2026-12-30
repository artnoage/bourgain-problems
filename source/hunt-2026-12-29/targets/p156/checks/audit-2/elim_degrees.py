# degrees in 8.3-8.5: a_i(s,w), G_pm = Res_w(P0, Pi* -+ 2eta), B_2 = Res_u(Pi*, Pi2*), and exact vanishing at orbit points
import sympy as sp, random, itertools
from fractions import Fraction as Fr
random.seed(7)
u,s,w,j,l,m=sp.symbols('u s w j l m')
def rp(vars,deg,R=4):
    e=0
    for a in itertools.product(range(deg+1),repeat=len(vars)):
        if sum(a)<=deg:
            t=random.randint(-R,R)
            for v_,p in zip(vars,a): t*=v_**p
            e+=t
    return sp.expand(e)
x0,y0,om=sp.Rational(3,17),sp.Rational(5,13),sp.Rational(7,19)
sub={j:u,l:y0+u*om-s,m:x0+u*y0+u*(u-1)/2*om-w}
for d1 in (1,2,3):
    for t in range(2 if d1==3 else 4):
        Pi=rp((j,l,m),d1); Pi2=rp((j,l,m),d1)
        A=sp.expand(Pi.subs(sub,simultaneous=True)); B=sp.expand(Pi2.subs(sub,simultaneous=True))
        PA=sp.Poly(A,u); PB=sp.Poly(B,u)
        assert PA.degree()<=2*d1
        for c in PA.all_coeffs(): assert c==0 or sp.Poly(c,s,w).total_degree()<=d1
        if d1<=2:
            B2=sp.resultant(A,B,u) if PA.degree()>0 and PB.degree()>0 else None
            if B2 is not None and B2!=0:
                dg=sp.Poly(B2,s,w).total_degree(); assert dg<=4*d1**2
                print("d1",d1,"deg B2",dg,"<=",4*d1**2)
            DD=3
            P0=rp((s,w),DD)
            if sp.degree(P0,w)>=1 and sp.degree(A,w)>=1:
                G=sp.resultant(P0,A-sp.Rational(1,1000),w)
                print("   deg G",sp.Poly(G,s,u).total_degree(),"<=3 d1 D =",3*d1*DD)
# exact vanishing: force a surface through given orbit points and check B2(s_j,X_j)=0
import math
def pt(J):
    S=y0+J*om; lj=math.floor(S); S-=lj
    X=x0+J*y0+sp.Rational(J*(J-1),2)*om; mj=math.floor(X); X-=mj
    return (J,lj,mj),S,X
mons=[(a,b,c) for a in range(3) for b in range(3) for c in range(3) if a+b+c<=2]
pts=[pt(J) for J in (1,4,6,9,15,22,30,41)]
M=sp.Matrix([[p[0][0]**a*p[0][1]**b*p[0][2]**c for (a,b,c) in mons] for p in pts])
ker=M.nullspace(); print("kernel dim",len(ker))
mk=lambda v_: sum(v_[i]*j**a*l**b*m**c for i,(a,b,c) in enumerate(mons))
P1,P2=mk(ker[0]),mk(ker[1])
A=sp.expand(P1.subs(sub,simultaneous=True)); B=sp.expand(P2.subs(sub,simultaneous=True))
B2=sp.expand(sp.resultant(A,B,u))
print("B2 zero poly?",B2==0,"deg",sp.Poly(B2,s,w).total_degree() if B2!=0 else None,"values at orbit points",[sp.simplify(B2.subs({s:p[1],w:p[2]})) for p in pts])
