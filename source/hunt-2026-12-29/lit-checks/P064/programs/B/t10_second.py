# Check of the decomposition used in the second derivation of Prop. 4.1 (input z supported on S_R, squares, all denominators
# including p=2; and family (i) with cubics). U_lam z(x) is compared with the sum over structures (A0,B0,E,h,class).
import random, cmath
from fractions import Fraction as F
from math import gcd
from functools import lru_cache
from sympy import factorint
random.seed(2)
fac=lru_cache(None)(lambda n: dict(factorint(n)))
def e(t): t=t-int(t); return cmath.exp(2j*cmath.pi*float(t))
def comps(x):
    x%=1; q=x.denominator; out={}
    for p,r in fac(q).items():
        P=p**r; out[p]=F((x.numerator*pow(q//P,-1,P))%P,P)
    return out
def vv(n,p):
    k=0
    while n%p==0: n//=p;k+=1
    return k
class Fam:
    def __init__(s,kind): s.kind=kind; s.c={}; s.pol={}
    def g(s,x):
        x%=1
        if x==0: return 1.0
        if x in s.c: return s.c[x]
        q=x.denominator
        if s.kind=='squares': P=lambda n:n*n
        else:
            if q not in s.pol: s.pol[q]=[random.randrange(1,q)]+[random.randrange(q) for _ in range(3)]
            co=s.pol[q]; P=lambda n:((co[0]*n+co[1])*n+co[2])*n+co[3]
        s.c[x]=sum(e(F(x.numerator*P(n)%q,q)) for n in range(q))/q; return s.c[x]
def divisors(n): return [d for d in range(1,n+1) if n%d==0]
def unitary(n):
    out=[1]
    for p,r in fac(n).items(): out=out+[d*p**r for d in out]
    return out
def run(kind,R,ntest):
    fam=Fam(kind); ok=(lambda n:True) if kind=='squares' else (lambda n:all(r==1 for r in fac(n).values()))
    S=[F(c,n) for n in range(R,2*R) if ok(n) for c in range(n) if gcd(c,n)==1]; Sset=set(S)
    C={x:comps(x) for x in S}; z={x:complex(random.gauss(0,1),random.gauss(0,1)) for x in S}
    worst=0; minratio=9; nst=0; empt=0
    for it in range(ntest):
        lam=(random.choice(S)-random.choice(S))%1
        if it%3==0:   # favour small orders
            lam=F(random.randrange(1,2*R),random.randrange(2,2*R))%1
        x=random.randrange(10**5); lc=comps(lam); b=lam.denominator
        direct=0
        for xi in S:
            y=(xi-lam)%1
            if y in Sset:
                v=1.0
                for c in comps(y).values(): v*=fam.g(c)
                direct+=z[xi]*v*e(xi*x)
        total=0
        for E in unitary(b):
          for A0 in unitary(b//E):
            B1=b//(E*A0)
            for B0 in divisors(B1):
              if any(vv(B0,p)>=vv(B1,p) for p in fac(B0)): continue
              for h in divisors(E):
                # classes at 2
                classes=[None]
                if kind=='squares' and A0%2==0: classes=[('A',d) for d in (1,2,3)]        # d = alpha-beta (3 means >=3)
                if kind=='squares' and B0%2==0: classes=[('B',c4) for c4 in (1,3)]        # numerator of xi_2 mod 4
                lamE=sum((lc[p] for p in fac(E)),F(0)); mu=(h*lamE)%1
                for cl in classes:
                    M=1.0
                    for p in fac(B1):
                        if p==2 and cl and cl[0]=='B':
                            rep=F(cl[1],2**vv(B0,2)); M*=fam.g(rep-lc[2])       # any representative with that numerator mod 4
                        else: M*=fam.g(-lc[p])
                    s=0; used=False
                    for xi in S:
                        q=xi.denominator; xc=C[xi]
                        if q%(B0*E): continue
                        A=q//(B0*E)
                        if gcd(A,B0*E)!=1 or gcd(B0,E)!=1: continue
                        rad=1
                        for p in fac(A0): rad*=p
                        if A%(A0*rad): continue
                        xiE=sum((xc[p] for p in fac(E)),F(0))
                        if (h*xiE)%1!=mu: continue
                        if cl and cl[0]=='A':
                            d=vv(A,2)-vv(A0,2)
                            if min(d,3)!=cl[1]: continue
                        if cl and cl[0]=='B' and xc[2].numerator%4 != (cl[1]%(2**min(2,vv(B0,2)))) and vv(B0,2)>=2: continue
                        if cl and cl[0]=='B' and vv(B0,2)==1 and cl[1]==3: continue   # xi_2 = 1/2 has one class only
                        # joint conditions
                        if gcd(A,B1)!=1: continue
                        if not (F(R,B1*h)<=A<F(2*R,B1*h)): continue
                        L=1.0
                        for p in fac(A):
                            if p==2 and cl and cl[0]=='A' and cl[1]<3:
                                l4=lc[2].numerator%4; rep=F(l4,2**vv(A0,2)); L*=fam.g(xc[2]-rep)   # depends on lam only via l mod 4
                            else: L*=fam.g(xc[p])
                        Ef=1.0
                        for p in fac(E):
                            dif=(xc[p]-lc[p])%1
                            Ef*= fam.g(dif) if dif.denominator==p**vv(h,p) else 0
                        if Ef==0: continue
                        minratio=min(minratio,B1*h/(B0*E)); used=True
                        s+=z[xi]*L*Ef*e(xi*x)
                    nst+=used; total+=M*s
        if abs(total-direct)>1e-9: print('   mismatch: order of lambda =',b,dict(fac(b)),'direct=%.3g'%abs(direct))
        worst=max(worst,abs(total-direct)) if ok(b) else worst; empt+= abs(direct)<1e-12
        if not ok(b): assert abs(direct)<1e-12
    print(kind,"R=",R,"tests",ntest,"(zero:",empt,") max |difference| = %.1e"%worst,"structures used",nst,"min B1*h/(B0*E) = %.3f (>1/2 needed)"%minratio)
run('cubic',30,20); run('cubic',30,60); run('cubic',21,60); run('squares',18,40)
