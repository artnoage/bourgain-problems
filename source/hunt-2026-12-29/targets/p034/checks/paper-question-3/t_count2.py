"""Theorem 5 in Z (type infinity) and Z_q^n, with signs; two and three sets; coefficients exactly as in the theorem.
Elements are integers; Z_q^n is coded as tuples -> we work with vectors mod q in numpy-free python."""
import random, itertools
from collections import Counter
from math import factorial
def key(v): return v
class ZZ:
    def __init__(s): s.name='Z'
    def add(s,a,b): return a+b
    def neg(s,a): return -a
    def zero(s): return 0
class Zq:
    def __init__(s,q,n): s.q=q;s.n=n;s.name='Z_%d^%d'%(q,n)
    def add(s,a,b): return tuple((x+y)%s.q for x,y in zip(a,b))
    def neg(s,a): return tuple(-x%s.q for x in a)
    def zero(s): return (0,)*s.n
    def e(s,i): return tuple(int(j==i) for j in range(s.n))
def ov(G,H,K):
    m=0
    for e in (1,-1):
        c=Counter(G.add(g if e==1 else G.neg(g),G.neg(h)) for h in H for g in K); m=max(m,max(c.values()))
    return m
def dist(G,H,signs):
    """number of families (h_1..h_k), pairwise distinct, with the given signs and given sum"""
    c=Counter()
    for t in itertools.permutations(H,len(signs)):
        x=G.zero()
        for s,h in zip(signs,t): x=G.add(x,h if s==1 else G.neg(h))
        c[x]+=1
    return c
def rmax(G,blocks):
    """blocks: list of (H,signs); maximum over u of r_Sigma(u)"""
    ds=[dist(G,H,s) for H,s in blocks]
    while len(ds)>1:
        a=ds.pop(); b=ds.pop(); c=Counter()
        for x,p in a.items():
            for y,q in b.items(): c[G.add(x,y)]+=p*q
        ds.append(c)
    return max(ds[0].values())
rng=random.Random(11)
def fam(kind,d):
    if kind=='Z':
        G=ZZ(); R=lambda: rng.randrange(10**15,10**17); H=[R() for _ in range(d)]
    else:
        G=Zq(kind,3*d+2); H=[G.e(i) for i in range(d)]
        cnt=[d]
        def R():
            cnt[0]+=1; return G.e(cnt[0]-1)
    z=R(); path=[G.add(H[i],G.neg(H[i+1])) for i in range(d-1)]+[R()]
    if kind==2: pass
    pathp=[G.add(H[i],H[i+1]) for i in range(d-1)]+[R()]
    tr=[G.add(h,z) for h in H]; ntr=[G.add(G.neg(h),z) for h in H]
    half=[G.add(h,z) for h in H[:d//2]]+[R() for _ in range(d-d//2)] if kind=='Z' else [G.add(h,z) for h in H[:d//2]]+[G.e(2*d+1-j) for j in range(d-d//2)]
    fresh=[R() for _ in range(d)] if kind=='Z' else [G.e(2*d+2+j) for j in range(d)]
    return G,H,dict(path=path,pathp=pathp,tr=tr,ntr=ntr,half=half,fresh=fresh)
print('two sets: max over signs of r/d^k')
for kind in ('Z',2,3,4,5):
    for d in (5,8,11):
        G,H,F=fam(kind,d); out=[]
        for nm,K in F.items():
            o=ov(G,H,K)
            r1=max(rmax(G,[(H,(1,)),(K,(s,))]) for s in (1,-1))
            assert r1==o or kind==2 and r1==o,(kind,nm,r1,o)
            r2=max(rmax(G,[(H,s),(K,t)]) for s in ((1,1),(1,-1)) for t in ((1,1),(1,-1),(-1,-1)))
            out.append('%s ov=%d r2=%.2f'%(nm,o,r2/d**2))
        print(G.name,'d=%d'%d,' | '.join(out),flush=True)
print('three sets, slots 1+1+1 (d^1.5), 2+1+1 (d^2)')
for kind in ('Z',2,3,4):
    for d in (6,9,12):
        G,H,F=fam(kind,d)
        A=H; B=F['fresh']; C=[G.add(G.add(A[i],B[(i)%d]),G.zero()) for i in range(d)]
        assert len(set(C))==d
        o=max(ov(G,A,B),ov(G,A,C),ov(G,B,C))
        r3=max(rmax(G,[(A,(1,)),(B,(s,)),(C,(t,))]) for s in (1,-1) for t in (1,-1))
        r4=max(rmax(G,[(A,(1,u)),(B,(s,)),(C,(t,))]) for s in (1,-1) for t in (1,-1) for u in (1,-1))
        C2=[G.add(A[i],B[(i)%d]) if i%2 else G.add(A[i],B[(i+1)%d]) for i in range(d)]
        print(G.name,'d=%d ov=%d: 1+1+1: %.3f   2+1+1: %.3f'%(d,o,r3/d**1.5,r4/d**2),flush=True)
