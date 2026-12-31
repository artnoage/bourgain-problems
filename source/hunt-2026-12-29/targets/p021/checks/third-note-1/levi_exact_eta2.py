# Second derivation, cleaner form.  v_eta = -|x^y|^2/(S Q), S=(|y|^2+eta^2)^{1/2}, Q=|z|^2+eta^2.
# Frame: e=y/|y|, x=t e+R e2, coordinates (z.e, z.e2, z.e3).  Check of my hand formulas for the Levi matrix L_{jk}=d_j dbar_k v_eta
# in exact arithmetic at points where S is rational, by differentiating a polynomial/algebraic expression directly.
import sympy as sp, itertools, random
from fractions import Fraction as Fr
random.seed(3)
u=sp.symbols('u')
def V(X,Y,eta2):  # squared formula avoided: returns F, S2, Q for truncated Taylor arithmetic
    x2=sum(a*a for a in X); y2=sum(b*b for b in Y); xy=sum(a*b for a,b in zip(X,Y))
    return xy**2-x2*y2, y2+eta2, x2+y2+eta2
# second order jets in 6 real variables by exact rational arithmetic
class J:
    n=6
    def __init__(s,c,g=None,h=None):
        s.c=Fr(c); s.g=g or [Fr(0)]*6; s.h=h or [[Fr(0)]*6 for _ in range(6)]
    @staticmethod
    def var(c,i):
        g=[Fr(0)]*6; g[i]=Fr(1); return J(c,g)
    def __add__(a,b):
        b=b if isinstance(b,J) else J(b)
        return J(a.c+b.c,[p+q for p,q in zip(a.g,b.g)],[[a.h[i][j]+b.h[i][j] for j in range(6)] for i in range(6)])
    __radd__=__add__
    def __neg__(a): return J(-a.c,[-p for p in a.g],[[-a.h[i][j] for j in range(6)] for i in range(6)])
    def __sub__(a,b): return a+(-b if isinstance(b,J) else J(-Fr(b)))
    def __mul__(a,b):
        b=b if isinstance(b,J) else J(b)
        return J(a.c*b.c,[a.c*b.g[i]+b.c*a.g[i] for i in range(6)],[[a.c*b.h[i][j]+b.c*a.h[i][j]+a.g[i]*b.g[j]+a.g[j]*b.g[i] for j in range(6)] for i in range(6)])
    __rmul__=__mul__
    def fun(a,f0,f1,f2): return J(f0,[f1*p for p in a.g],[[f1*a.h[i][j]+f2*a.g[i]*a.g[j] for j in range(6)] for i in range(6)])
    def inv(a): return a.fun(1/a.c,-1/a.c**2,2/a.c**3)
    def sqrt(a,r): assert r*r==a.c; return a.fun(r,1/(2*r),-1/(4*r**3))
def levi(t,R,s,eta,S):
    X=[J.var(t,0),J.var(R,1),J.var(0,2)]; Y=[J.var(s,3),J.var(0,4),J.var(0,5)]
    x2=X[0]*X[0]+X[1]*X[1]+X[2]*X[2]; y2=Y[0]*Y[0]+Y[1]*Y[1]+Y[2]*Y[2]; xy=X[0]*Y[0]+X[1]*Y[1]+X[2]*Y[2]
    F=xy*xy-x2*y2; SS=(y2+eta*eta).sqrt(S); Q=x2+y2+eta*eta
    v=F*SS.inv()*Q.inv(); H=v.h
    Lre=[[ (H[j][k]+H[j+3][k+3])/4 for k in range(3)] for j in range(3)]
    Lim=[[ (H[j][k+3]-H[j+3][k])/4 for k in range(3)] for j in range(3)]
    HS=SS.h; LS=[[ (HS[j][k]+HS[j+3][k+3])/4 for k in range(3)] for j in range(3)]
    return Lre,Lim,LS
ok=True; cnt=0
for (a,b,c) in ((3,4,5),(4,3,5),(5,12,13),(12,5,13),(8,15,17),(15,8,17),(20,21,29),(7,24,25),(24,7,25),(9,40,41),(40,9,41)):
    for _ in range(12):
        sc=Fr(random.randint(1,30),random.randint(1,30)); s,eta,S=a*sc,b*sc,c*sc
        t=Fr(random.randint(-40,40),random.randint(1,20)); R=Fr(random.randint(0,40),random.randint(1,20))
        Lre,Lim,LS=levi(t,R,s,eta,S); Q=R*R+t*t+S*S; e2=eta*eta
        L11=2*R**4*s**2/(S*Q**3)+2*R**2*e2*s**2/(S*Q**3)+R**2*e2*s**2/(S**3*Q**2)+R**2*e2*(s**2-2*e2)/(4*S**5*Q)
        L12re=(2*t*R*e2/(S**3*Q)-8*s**2*R**3*t/(S*Q**3))/4
        L12im=(2*R*s*e2/(S**3*Q)+4*s*R*e2/(S*Q**2)+2*s**3*R**3/(S**3*Q**2)+8*s**3*R**3/(S*Q**3))/4
        L22=((s**2/S)*(-2/Q+10*R**2/Q**2-8*R**4/Q**3)-2*t**2/(S*Q)+s**2*R**2/(S**3*Q)+2*s**2*R**2/(S*Q**2))/4
        L33=((s**2/S)*(-2/Q+2*R**2/Q**2)-2*(t**2+R**2)/(S*Q)+s**2*R**2/(S**3*Q)+2*s**2*R**2/(S*Q**2))/4
        good=(Lre[0][0]==L11 and Lim[0][0]==0 and Lre[0][1]==L12re and Lim[0][1]==L12im and Lre[1][1]==L22 and Lre[2][2]==L33
              and Lre[0][2]==0 and Lim[0][2]==0 and Lre[1][2]==0 and Lim[1][2]==0 and Lim[1][1]==0 and Lim[2][2]==0
              and LS[0][0]==e2/(4*S**3) and LS[1][1]==1/(4*S)==LS[2][2] and LS[0][1]==0)
        # inequalities used in the text of the report
        absL12sq=L12re**2+L12im**2; bd=e2/S**3+Fr(7,2)*R**3/Q**2
        good=good and L11>=2*R**4*S/Q**3-Fr(5,2)*e2/S**3 and absL12sq<=bd**2 and L22>=-1/(2*S) and L33>=-1/(2*S)
        # form  L(v_eta)+55 L(s_eta) - R^4 S/Q^3 |al|^2  >= 0
        A=L11+Fr(55,4)*e2/S**3-R**4*S/Q**3; D=L22+Fr(55,4)/S
        good=good and A>=0 and D>0 and A*D>=absL12sq and L33+Fr(55,4)/S>0
        ok=ok and good; cnt+=1
        if not good: print("FAIL",t,R,s,eta)
print("exact rational check at",cnt,"points:",ok)
