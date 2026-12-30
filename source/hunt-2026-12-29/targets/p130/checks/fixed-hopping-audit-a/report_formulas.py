# independent check of the formulas as they are typed in AUDIT-FIXED-HOPPING-A.md (exact rational arithmetic)
from fractions import Fraction as F
import random
random.seed(77)
rf=lambda a,b: F(random.randint(-10**4,10**4),10**4)*(b-a)/2+F(a+b)/2
pats=[(1,1,-1,-1),(1,-1,1,-1),(-1,-1,1,1),(2,-1,-1),(-2,1,1),(-1,2,-1)]
def pmul(p,q):
    r=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): r[i+j]+=a*b
    return r
def padd(p,q):
    n=max(len(p),len(q)); return [(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(n)]
def ev(p,x): return sum(c*x**i for i,c in enumerate(p))
cnt=0
for trial in range(400):
    l=random.choice(pats); m=len(l); W=random.choice([F(1,10),F(1),F(4),F(20)])
    E=[rf(-3,W+3) for _ in range(m)]
    if m==3:
        if trial%5==0: E[0]=F(0)
        E4=F(0)
    allE=E+([E4] if m==3 else [])
    V={j:rf(0,W) for j in range(-3,2)}                 # V_{y+j}, j=-3..1
    psi=[{-4:rf(-1,1),-3:rf(-1,1)} for _ in range(m)]
    for i in range(m):
        for j in range(-3,2): psi[i][j+1]=(E[i]-V[j])*psi[i][j]-psi[i][j-1]
    S=lambda k,j: sum(l[i]*E[i]**k*psi[i][j]**2 for i in range(m))
    C=lambda k,j: sum(l[i]*E[i]**k*psi[i][j]*psi[i][j+1] for i in range(m))
    P=[F(1)]
    for e in allE: P=pmul(P,[-e,F(1)])
    e1,e2,e3,e4=-P[3],P[2],-P[1],P[0]
    s={j:S(0,j) for j in range(-3,3)}; t={j:C(0,j) for j in range(-3,2)}
    c,c1,c2=C(1,-1),C(2,-1),C(3,-1); V0,Vm,Vp=V[0],V[-1],V[1]
    lhs=2*c*V0**2+(2*c1-2*e1*c)*V0+(2*c2-2*e1*c1+2*e2*c)
    R=(-s[-2]+s[2]+ev(P,V0)*s[0]
       -(3*V0**2+2*V0*Vm+Vm**2-e1*(2*V0+Vm)+e2+2)*s[-1]
       +(3*V0**2+2*V0*Vp+Vp**2-e1*(2*V0+Vp)+e2+2)*s[1]
       +(e1-2*V0-2*Vm)*t[-2]+(-2*V0**3+e1*V0**2-4*V0+e1-e3)*t[-1]
       +(4*V0**3-3*e1*V0**2+2*e2*V0+4*V0-e1-e3)*t[0]+(2*V0+2*Vp-e1)*t[1])
    assert lhs==-R
    # second derivation: auxiliary number arbitrary for m=3
    aux=[W+4] if m==3 else []
    A=E+aux; PP=[F(1)]
    for e in A: PP=pmul(PP,[-e,F(1)])
    Pi=[]
    for i in range(m):
        q=[F(1)]
        for j,e in enumerate(A):
            if j!=i: q=pmul(q,[-e,F(1)])
        Pi.append(q)
    def comb(cf):
        r=[F(0)]*4
        for i in range(m): r=[r[k]+cf[i]*Pi[i][k] for k in range(4)]
        return r
    Fx=lambda j: comb([l[i]*psi[i][j]**2 for i in range(m)])
    Gx=lambda j: comb([l[i]*psi[i][j]*psi[i][j+1] for i in range(m)])
    neg=lambda p:[-a for a in p]; sc=lambda a,p:[a*b for b in p]
    z=lambda p: all(a==0 for a in p)
    for j in range(-3,2):
        assert Fx(j)[3]==S(0,j) and Gx(j)[3]==C(0,j)
        L=pmul([-V[j],F(1)],Fx(j)); Rr=padd(padd(Gx(j),Gx(j-1)),sc(S(0,j),PP)); assert z(padd(L,neg(Rr)))
        L=pmul([-V[j],F(1)],padd(Gx(j-1),neg(Gx(j)))); Rr=padd(padd(Fx(j-1),neg(Fx(j+1))),sc(C(0,j-1)-C(0,j),PP)); assert z(padd(L,neg(Rr)))
    f1,f2,f3=-PP[3],PP[2],-PP[1]
    lhs2=2*c*V0**2+(2*c1-2*f1*c)*V0+(2*c2-2*f1*c1+2*f2*c)
    assert 2*ev(Gx(-1),V0)==lhs2+2*C(0,-1)*(V0**3-f1*V0**2+f2*V0-f3)
    # survival of one term at E=E_1
    for j in (-1,0): assert ev(Fx(j),E[0])==l[0]*psi[0][j]**2*ev(Pi[0],E[0])
    for j in (-2,-1,0): assert ev(Gx(j),E[0])**2==ev(Fx(j),E[0])*ev(Fx(j+1),E[0])
    cnt+=1
print('formulas of AUDIT-FIXED-HOPPING-A.md (closed form of the error in (3.9), (A), (B), relation, one surviving term, Gamma^2=F F): exact in',cnt,'random rational instances')
