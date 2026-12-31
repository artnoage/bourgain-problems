# Test of Step 1 (2): symbolic sweeps, exact rational arithmetic, single monomials, all trees.
# Start: P^(2) = -1/2 sum |u_n|^4 + terms of degree 6 (and 8) in the class G with random coefficients of order 0
import sys, hashlib, time
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations
from math import factorial
sys.setrecursionlimit(10000)
GAM=1024
INF=10**6
def ok(l): return sum(s for n,s in l)==0 and sum(s*n for n,s in l)==0
def D(l): return sum(-s*n*n for n,s in l)
def kzero(l):
    from collections import Counter
    c=Counter()
    for n,s in l: c[n]+=s
    return all(v==0 for v in c.values())
def rnd(obj):
    h=int(hashlib.sha256(repr(obj).encode()).hexdigest()[:8],16)
    return Fr(h%19-9,7)
@lru_cache(None)
def info(l):
    """(q, index i) if l in P, else None"""
    s=sorted(l,key=lambda x:-abs(x[0]))
    a,b=s[0],s[1]; rest=s[2:]; q=len(l)*max(1,max(abs(n) for n,_ in rest))
    if min(abs(a[0]),abs(b[0]))<GAM*q*q: return None
    if a==(b[0],-b[1]): return None        # diagonal lambda'
    return q, q.bit_length()-1
ORDERING=True
@lru_cache(None)
def start(l):
    r=len(l)
    if not ok(l): return Fr(0)
    if r==4:
        return Fr(-1,2) if (kzero(l) and len(set(l))==2) else Fr(0)
    if r in DEG:
        # class G of order 0: the coefficient depends only on lambda' if the two largest letters are > 2 q(lambda')
        s=sorted(l,key=lambda x:-abs(x[0])); rest=tuple(sorted(s[2:])); q=r*max(1,max(abs(n) for n,_ in rest))
        if abs(s[1][0])>2*q:
            if s[0]==(s[1][0],-s[1][1]):    # diagonal lambda': c_0=0 (needed for V), c_2 arbitrary
                return rnd(('d',rest))/Fr(s[0][0])**2
            return rnd(rest)
        return rnd(l)
    return Fr(0)
@lru_cache(None)
def splits(l):
    r=len(l); out=[]; idx=range(r); seen=set()
    for size in range(3,r-2):
        for c in combinations(idx,size):
            b=tuple(l[i] for i in c)
            if b in seen: continue
            seen.add(b); s=set(c); a=tuple(l[i] for i in idx if i not in s)
            q=sum(x for n,x in b); p=sum(x*n for n,x in b)
            if q==1: cb=(p,-1)
            elif q==-1: cb=(-p,1)
            else: continue
            lb=tuple(sorted(b+(cb,))); cc=(cb[0],-cb[1]); la=tuple(sorted(a+(cc,)))
            out.append((la,cc,la.count(cc),lb,lb.count(cb)))
    return out
def step(l):        # number of the step at which l is removed
    x=info(l)
    if x is None: return None
    return x[1] if ORDERING else 2
@lru_cache(None)
def P(s,i,l):
    """coefficient in P^(i) of sweep s (i=INF: result)"""
    if not ok(l): return Fr(0)
    st=step(l)
    tot=Fr(0)
    if not (st is not None and st<i): tot+=start(l) if s==1 else P(s-1,INF,l)
    js=sorted({step(lb) for la,cc,ma,lb,mb in splits(l) if step(lb) is not None})
    for j in js:
        if j>=i: continue
        if st is not None and j<st<i: continue     # removed later
        tot+=Delta(s,j,l)
    return tot
@lru_cache(None)
def Delta(s,j,l):
    tot=Fr(0); r=len(l)
    for n in range(1,(r-4)//4+1):       # every F has degree >=6
        tot+=(ad(s,j,n,0,l)-ad(s,j,n,1,l)/(n+1))/factorial(n)
    return tot
@lru_cache(None)
def ad(s,j,n,kind,l):
    if n==0:
        if kind==1 and step(l)!=j: return Fr(0)
        return P(s,j,l)
    tot=Fr(0)
    for la,cc,ma,lb,mb in splits(l):
        if step(lb)!=j: continue
        f=P(s,j,lb)
        if f==0: continue
        a=ad(s,j,n-1,kind,la)
        if a==0: continue
        tot+=(-1 if cc[1]==1 else 1)*a*ma*f/D(lb)*mb
    return tot
def pair(lp,h):
    c=-sum(s for n,s in lp); p=-sum(s*n for n,s in lp)    # c'=sum k_n, p'=sum n k_n
    if c==0: return ((h,1),(h-p,-1))
    if c==2: return ((h,1),(p-h,1))
    if c==-2: return ((h,-1),(-p-h,-1))
def lam(lp,h): return tuple(sorted(tuple(lp)+pair(lp,h)))
def laurent(g,H,N=14):
    from mpmath import mp,mpf,matrix,lu_solve
    mp.dps=120
    hs=[H*(i+1) for i in range(N)]
    A=matrix(N,N); b=matrix(N,1)
    for i,h in enumerate(hs):
        x=g(h); b[i]=mpf(x.numerator)/x.denominator
        for k in range(N): A[i,k]=mpf(1)/mpf(i+1)**k
    s=lu_solve(A,b)
    return [s[k]*mpf(H)**k for k in range(8)]
