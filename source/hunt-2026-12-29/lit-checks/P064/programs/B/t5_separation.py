# Exact test of the separation of variables in Section 4.6 (case of small h):
#   Gamma(xi-lam) 1[R<=q(xi-lam)<2R] = sum over data of L_data(xi) M_data(lam) 1[(a,b_*)=1] 1[(4.14)]
# with L depending on xi and the data only, M on lam and the data only, and |L| <= C^omega sqrt(g/a), |M| <= C^omega sqrt(g/b).
from fractions import Fraction as F
from math import gcd, sqrt
from itertools import product
from functools import lru_cache
import cmath, sys, random
random.seed(5)
from sympy import factorint
fac = lru_cache(None)(lambda n: dict(factorint(n)))
def comps(x):
    """components of prime power order of x in Q/Z : dict p -> Fraction c/p^r"""
    x%=1; q=x.denominator; out={}
    for p,r in fac(q).items():
        P=p**r; Q=q//P
        c=(x.numerator*pow(Q,-1,P))%P if P>1 else 0
        out[p]=F(c,P)
    assert sum(out.values(),F(0))%1==x
    return out
def e(t): return cmath.exp(2j*cmath.pi*float(t))
class Fam:
    def __init__(self, kind): self.kind=kind; self.cache={}; self.polys={}
    def local(self, x):            # Gamma of an element of prime power order (or 0)
        x%=1
        if x==0: return 1.0
        if x in self.cache: return self.cache[x]
        q=x.denominator
        if self.kind=='squares': P=lambda n:n*n
        else:
            p=q
            if p not in self.polys: self.polys[p]=[random.randrange(1,p)]+[random.randrange(p) for _ in range(3)]
            co=self.polys[p]
            def P(n):
                v=0
                for c in co: v=v*n+c
                return v
        val=sum(e(F(x.numerator*P(n)%q,q)) for n in range(q))/q
        self.cache[x]=val; return val
    def allowed(self,q): return self.kind=='squares' or all(r==1 for r in fac(q).values())
    def Gamma(self,x):
        v=1.0
        for c in comps(x).values(): v*=self.local(c)
        return v
def v(n,p):
    k=0
    while n%p==0: n//=p;k+=1
    return k
def units(p,k): return [F(c,p**k) for c in range(p**k) if c%p]
def datas(g):
    lists=[]
    for p,ep in fac(g).items():
        L=[]
        for c in units(p,ep): L.append((p,ep,1,c,None))        # case 1: v_p(a)=ep<v_p(b), xi_p=c
        for c in units(p,ep): L.append((p,ep,2,c,None))        # case 2: v_p(b)=ep<v_p(a), lam_p=c
        for c in units(p,ep):
            for j in range(ep+1): L.append((p,ep,3,c,j))       # case 3: equal exponents, lam_p=c, q(xi_p-lam_p)=p^j
        lists.append(L)
    return list(product(*lists))
def Lw(fam,a,xc,g,data):
    val=1.0
    if a%g: return 0
    for (p,ep,case,c,j) in data:
        va=v(a,p); xp=xc.get(p,F(0))
        if case==1:
            if va!=ep or xp!=c: return 0
        elif case==2:
            if va<=ep: return 0
            val*=fam.local(xp-c)
        else:
            if va!=ep: return 0
            d=(xp-c)%1
            if d.denominator!=p**j: return 0
            val*=fam.local(d)
    for p,xp in xc.items():
        if g%p: val*=fam.local(xp)
    return val
def Mw(fam,b,lc,g,data):
    val=1.0
    if b%g: return 0
    for (p,ep,case,c,j) in data:
        vb=v(b,p); lp=lc.get(p,F(0))
        if case==1:
            if vb<=ep: return 0
            val*=fam.local(c-lp)
        else:
            if vb!=ep or lp!=c: return 0
    for p,lp in lc.items():
        if g%p: val*=fam.local(-lp)
    return val
def run(kind,Q,R,sample):
    fam=Fam(kind); pts=[F(c,n) for n in range(1,Q+1) if fam.allowed(n) for c in range(n) if gcd(c,n)==1]
    pcs={x:comps(x) for x in pts}
    D={g:datas(g) for g in range(1,Q+1)}
    maxerr=0;n=0;cL=0;cM=0;nz=0
    pairs=[(random.choice(pts),random.choice(pts)) for _ in range(sample)]
    for xi,lam in pairs:
        a,b=xi.denominator,lam.denominator; q=((xi-lam)%1).denominator
        lhs=fam.Gamma(xi-lam) if R<=q<2*R else 0
        rhs=0;cnt=0
        for g in range(1,min(a,b)+1):
            if a%g or b%g: continue
            for data in D[g]:
                L=Lw(fam,a,pcs[xi],g,data); 
                M=Mw(fam,b,pcs[lam],g,data)
                w=len(fac(a))+len(fac(b))
                cL=max(cL,abs(L)/sqrt(g/a)/3**len(fac(a))); cM=max(cM,abs(M)/sqrt(g/b)/3**len(fac(b)))
                bstar=1
                for p in fac(b):
                    if g%p: bstar*=p
                mob=sum(((-1)**len(fac(t)) for t in range(1,bstar+1) if bstar%t==0 and all(r==1 for r in fac(t).values()) and a%t==0))
                assert mob==(1 if gcd(a,bstar)==1 else 0)
                if not mob: continue
                g0=1
                for (p,ep,case,c,j) in data:
                    if case==3: g0*=p**(ep-j)
                if not (F(R*g*g0,b)<=a<F(2*R*g*g0,b)): continue
                if L!=0 and M!=0: cnt+=1
                rhs+=L*M
        maxerr=max(maxerr,abs(lhs-rhs)); n+=1; nz+= abs(lhs)>1e-12
        assert cnt<=1
    print(kind,"orders<=",Q,"R=",R,"pairs",n,"nonzero",nz,"max error %.2e"%maxerr,"max |L|/(3^om sqrt(g/a))=%.3f, |M| ...=%.3f"%(cL,cM))
run('squares',36,16,4000); run('squares',48,24,2500)
run('cubic',42,16,3000); run('cubic',42,30,2000)
