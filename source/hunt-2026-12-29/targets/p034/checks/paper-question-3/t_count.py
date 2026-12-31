"""Theorem 5, two sets with k slots each, over F_2 (vectors as bit masks) and over Z_q^n / 'free abelian' (tuples as ints in a large base).
(1) structured examples; (2) hill climbing for many solutions with small overlap."""
import random, itertools
from collections import Counter
def ov2(H,K):
    c=Counter(h^k for h in H for k in K); return max(c.values())
def r2(H,K,k,l=None):
    l=k if l is None else l
    # number of (h_1..h_k distinct),(k_1..k_l distinct) with sum u, maximum over u ; ordered families
    from math import factorial
    A=Counter(); B=Counter()
    for s in itertools.combinations(H,k):
        x=0
        for h in s: x^=h
        A[x]+=1
    for s in itertools.combinations(K,l):
        x=0
        for h in s: x^=h
        B[x]+=1
    C=Counter()
    for x,p in A.items():
        for y,q in B.items(): C[x^y]+=p*q
    return max(C.values())*factorial(k)*factorial(l)
def rank(vs):
    b=[]
    for v in vs:
        for x in b: v=min(v,v^x)
        if v: b.append(v)
    return len(b)
def show(name,H,K,ks=(1,2)):
    d=len(H); assert rank(H)==d and rank(K)==d
    print(name,'d=%d ov=%d'%(d,ov2(H,K)),' '.join('k=%d: r/d^k=%.4f'%(k,r2(H,K,k)/d**k) for k in ks))
print('--- structured sets over F_2')
for d in (6,10,16,24):
    H=[1<<i for i in range(d)]
    show('path      ',H,[(1<<i)|(1<<(i+1)) for i in range(d-1)]+[1<<d],(1,2) if d<=16 else (1,))
    show('star      ',H,[1|(1<<i) for i in range(1,d)]+[1<<d],(1,2) if d<=16 else (1,))
    show('triples   ',H,[(1<<i)|(1<<((i+1)%d))|(1<<((i+2)%d)) for i in range(d)] if d%3 else H,(1,2) if d<=16 else (1,))
    half=d//2
    show('half same ',H,[1<<i for i in range(half)]+[1<<(d+i) for i in range(d-half)],(1,2) if d<=16 else (1,))
print('--- hill climbing: maximise the number of solutions for k=2 with ov<=t')
rng=random.Random(3)
def r2k2(H,K):
    A=Counter(a^b for a,b in itertools.combinations(H,2)); B=Counter(a^b for a,b in itertools.combinations(K,2))
    C=Counter()
    for x,p in A.items():
        for y,q in B.items(): C[x^y]+=p*q
    return 4*max(C.values())
for d in (6,8,10,12):
    H=[1<<i for i in range(d)]
    for t in (1,2,3):
        best=0
        for start in range(6):
            while True:
                K=[]
                for i in range(d):
                    w=rng.choice([1,2,2,3]); K.append(sum(1<<j for j in rng.sample(range(d+3),w)))
                if rank(K)==d and ov2(H,K)<=t: break
                if rng.random()<.02: # fresh elements to satisfy the constraint
                    K=[(1<<i)|(1<<(d+3+i)) for i in range(d)]
                    if ov2(H,K)<=t: break
            cur=r2k2(H,K)
            for it in range(250 if d<=10 else 120):
                L=K[:]; i=rng.randrange(d); w=rng.choice([1,2,2,2,3,4]); L[i]=sum(1<<j for j in rng.sample(range(d+3),w))
                if rank(L)!=d or ov2(H,L)>t: continue
                c=r2k2(H,L)
                if c>=cur: K,cur=L,c
            best=max(best,cur)
        print('d=%d ov<=%d: best r/d^2 = %.4f'%(d,t,best/d**2),flush=True)
