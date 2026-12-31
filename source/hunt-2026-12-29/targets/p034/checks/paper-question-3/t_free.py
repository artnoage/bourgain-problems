"""Lemma 5.1: the construction of the proof (steps, common order q, greedy choice), result checked by brute force.
Groups: products of Z_n and Z (n=0). Elements are tuples."""
import random, itertools, math
from collections import defaultdict
INF=None
def red(x,mods): return tuple((a%n if n else a) for a,n in zip(x,mods))
def sub(x,y,mods): return red([a-b for a,b in zip(x,y)],mods)
def mul(c,x,mods): return red([c*a for a in x],mods)
def add(x,y,mods): return red([a+b for a,b in zip(x,y)],mods)
def div(q,c): return c==0 if q is INF else c%q==0
def construct(H,m,mods,rng):
    H=list(H); v=rng.choice(H); q=INF; steps=0; sizes=[len(H)]
    while True:
        done=True
        cs=list(range(1,m+1)); rng.shuffle(cs)
        for c in cs:
            if div(q,c): continue
            fib=defaultdict(list)
            for h in H: fib[mul(c,sub(h,v,mods),mods)].append(h)
            F=max(fib.values(),key=len)
            if len(F)**2>len(H):
                H=F; v=rng.choice(H); q=c if q is INF else math.gcd(c,q); steps+=1; sizes.append(len(H)); done=False
                zero=tuple(0 for _ in mods)
                assert all(mul(q,sub(h,v,mods),mods)==zero for h in H)
                break
        if done: break
    return H,v,q,steps,sizes
def is_free(G,m,q,mods):
    zero=tuple(0 for _ in mods)
    if q is not INF and any(mul(q,g,mods)!=zero for g in G): return False
    for c in itertools.product(range(-m,m+1),repeat=len(G)):
        s=zero
        for a,g in zip(c,G): s=add(s,mul(a,g,mods),mods)
        if s==zero and not all(div(q,a) for a in c): return False
    return True
def greedy(Hs,v,q,m,d,mods,rng):
    G=[];zero=tuple(0 for _ in mods); order=Hs[:]; rng.shuffle(order)
    for h in order:
        g=sub(h,v,mods); ok=True
        sums=set()
        for c in itertools.product(range(-m,m+1),repeat=len(G)):
            s=zero
            for a,x in zip(c,G): s=add(s,mul(a,x,mods),mods)
            sums.add(s)
        for c in range(1,m+1):
            if not div(q,c) and mul(c,g,mods) in sums: ok=False;break
        if ok:
            G.append(g)
            if len(G)==d: return G
    return None
rng=random.Random(5); stat=defaultdict(int); types=defaultdict(int); maxst=defaultdict(int); bad=0; trials=0
for mods in [(0,),(0,0),(2,)*8,(3,)*5,(4,)*5,(4,2,2,2,2,2,2),(6,)*4,(12,12),(8,8,2),(9,9,3),(5,)*4,(0,2,2,2,2),(0,3,3),(0,4,4),(2,3,5,7,2,3),(16,16),(30,30),(997,),(10**6+3,)]:
    for m in (2,3,4,5):
        for rep in range(6):
            n=rng.choice([60,200,400])
            H=set()
            for _ in range(5*n):
                H.add(tuple(rng.randrange(k) if k else rng.choice([rng.randrange(-50,50),rng.randrange(-10**6,10**6)]) for k in mods))
                if len(H)>=n: break
            H=sorted(H)
            Hs,v,q,st,sz=construct(H,m,mods,rng); trials+=1
            assert st<=1+int(math.log2(m)+1e-12), (st,m)
            assert v in H
            maxst[m]=max(maxst[m],st)
            if len(Hs)==1: stat['single']+=1; continue
            assert q!=1
            d=3 if m<=3 else 2
            G=greedy(Hs,v,q,m,d,mods,rng)
            if G is None: stat['greedy failed (H too small)']+=1; continue
            assert len(set(G))==d and is_free(G,m,q,mods),(mods,m,q,G)
            stat['free set found']+=1; types[(m,'inf' if q is INF else q)]+=1
print('trials',trials,dict(stat)); print('largest number of steps for m:',dict(maxst)); print('types (m,q):',dict(sorted(types.items(),key=str)))
