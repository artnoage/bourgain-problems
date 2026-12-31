# Section 4.6, case h >= R^theta: for xi_*+i/h-lam = (a'+iw)/(hw), b=(a'+iw,h), i=i0+bj, h'=h/b, a=(a'+i0 w)/b:
#  (1) b coprime to w, i0 unique mod b, target = (a+jw)/(h'w) with order h'w iff (a+jw,h')=1
#  (2) family (ii): multiplier in j = scalar * prod over odd p|h' of (1 | indicator | shifted character) * (function of j mod (8,h'), modulus <= sqrt2)
#  (3) family (i): p-component numerator = (h'/p)^{-1} j + a (h'w/p)^{-1} mod p
import random, cmath
from math import gcd, sqrt
from fractions import Fraction as F
from functools import lru_cache
from sympy import factorint
random.seed(9)
fac=lru_cache(None)(lambda n: dict(factorint(n)))
def e(t): t=t-int(t); return cmath.exp(2j*cmath.pi*float(t))
@lru_cache(None)
def gauss(a,q): return sum(e(F(a*n*n%q,q)) for n in range(q))/sqrt(q)
def vv(n,p):
    k=0
    while n%p==0: n//=p;k+=1
    return k
def leg(a,p): a%=p; return 0 if a==0 else (1 if pow(a,(p-1)//2,p)==1 else -1)
cnt=0; classes=0; maxmod=0
for _ in range(4000):
    h=random.randrange(1,73); w=random.randrange(1,60)
    a1=random.randrange(h*w)
    if gcd(a1,w)!=1: continue
    for b in [d for d in range(1,h+1) if h%d==0]:
        I=[i for i in range(h) if gcd(a1+i*w,h)==b]
        if not I: continue
        assert gcd(b,w)==1
        i0s={i%b for i in range(h) if (a1+i*w)%b==0}; assert len(i0s)==1
        i0=i0s.pop(); hp=h//b; assert (a1+i0*w)%b==0; a=(a1+i0*w)//b
        assert sorted(I)==[i0+b*j for j in range(hp) if gcd(a+j*w,hp)==1]
        g=[]; odd=[]
        for j in range(hp):
            t=F(a+j*w,hp*w)%1
            if gcd(a+j*w,hp)==1:
                assert t.denominator==hp*w; g.append(gauss(t.numerator,t.denominator))
            else: g.append(None)
            o=1
            for p in fac(hp):
                if p==2 or w%p==0: continue
                r=vv(hp,p)
                o*= (1 if (a+j*w)%p else 0) if r%2==0 else leg(j+a*pow(w,-1,p),p)
            odd.append(o)
        m=gcd(8,hp); val={}
        for j in range(hp):
            if g[j] is None:
                # must be explained by an odd mask zero or by evenness at 2
                assert odd[j]==0 or (hp%2==0 and (a+j*w)%2==0); continue
            assert odd[j]!=0
            q=g[j]/odd[j]; r=j%m
            if r in val: assert abs(val[r]-q)<1e-9
            val[r]=q; maxmod=max(maxmod,abs(q))
        cnt+=1
print("family (ii): residue classes tested",cnt,"all of the claimed form; max modulus of the 2-part*scalar = %.4f (sqrt2=%.4f)"%(maxmod,sqrt(2)))
c2=0
for _ in range(3000):
    # squarefree hw
    ps=[2,3,5,7,11,13]; random.shuffle(ps); k=random.randrange(1,4); l=random.randrange(0,3)
    h=1; w=1
    for p in ps[:k]: h*=p
    for p in ps[k:k+l]: w*=p
    a1=random.randrange(h*w)
    if gcd(a1,w)!=1: continue
    i=random.randrange(h); b=gcd(a1+i*w,h); hp=h//b; i0=i%b; a=(a1+i0*w)//b
    for j in range(hp):
        if gcd(a+j*w,hp)!=1: continue
        t=F(a+j*w,hp*w)%1
        for p in fac(hp):
            num=(t.numerator*pow(t.denominator//p,-1,p))%p
            assert num==(pow(hp//p,-1,p)*j+a*pow(hp*w//p,-1,p))%p
        for p in fac(w):
            num=(t.numerator*pow(t.denominator//p,-1,p))%p; assert num==(a*pow(hp*w//p,-1,p))%p
        c2+=1
print("family (i): component formula checked in",c2,"cases")
# Gauss sum table of Section 4.3
for p in (2,3,5,7,11):
    for r in range(0,8 if p==2 else (5 if p<7 else 3)):
        q=p**r
        for a in range(1,q+1):
            if gcd(a,p)>1 : continue
            v=gauss(a%q if q>1 else 0,q)
            if p>2: 
                eps=gauss(1,p)
                assert abs(v-(1 if r%2==0 else eps*leg(a,p)))<1e-8
            else:
                exp={0:1,1:0}.get(r)
                if exp is None: 
                    base=2 if r%2==0 else 3
                    exp=(1+e(F(a,4))) if base==2 else sqrt(2)*e(F(a,8))
                assert abs(v-exp)<1e-8
print("Gauss sum table (odd p and p=2) verified")
