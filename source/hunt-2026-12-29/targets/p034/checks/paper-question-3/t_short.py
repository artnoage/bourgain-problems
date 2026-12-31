"""Test of the short second proof of T(2,2k,eta) (triples and k-sets):
(2) D(h,h') depends only on (h,h'); (4) |F_2(h,h')| <= 2 k^4 (k-1)! d^(k-2);
(6) every triple with pairwise |N\\N'|<=1 lies in a common z+-H'; (7) at most 2 values z for a pair; final overlap.
Elements: integer vectors modulo q (q=0: integers) over a basis e_0..e_{d-1} (=H'), x_0,x_1,..; H is given."""
import random, itertools, math
from collections import Counter, defaultdict
rng=random.Random(12)
class Grp:
    def __init__(s,q): s.q=q
    def norm(s,d):
        if s.q: d={k:v%s.q for k,v in d.items()}
        return tuple(sorted((k,v) for k,v in d.items() if v))
    def comb(s,*terms):
        r=Counter()
        for c,v in terms:
            for k,x in v: r[k]+=c*x
        return s.norm(r)
def run(name,q,H,d,u,cs,cps):
    G=Grp(q); k=len(cs); ee=[((('e',i),1),) for i in range(d)]
    assert len(set(H))==len(H)==d
    T={}
    q2=(q==2)
    from itertools import permutations
    for t in permutations(range(d),k):
        r=G.comb((1,u),*[(-c,H[i]) for c,i in zip(cs,t)])
        if len(r)!=k or any(c[0]!='e' for c,v in r): continue
        val={}
        ok=True
        for c,v in r:
            if q2: val[c[1]]=1
            elif v==1: val[c[1]]=1
            elif v==(q-1 if q else -1): val[c[1]]=-1
            else: ok=False
        if not ok: continue
        if not q2 and sorted(val.values())!=sorted(cps): continue
        T[t]=frozenset(val.items())
    if not T: print(name,'no solutions'); return
    eta1=len(T)/d**k
    fib=defaultdict(list)
    for t in T: fib[t[1:]].append(t[0])
    def diff(A,B):   # n_B-n_A modulo q as a function
        a=dict(A);b=dict(B); r={}
        for g in set(a)|set(b):
            v=b.get(g,0)-a.get(g,0)
            if (v%q if q else v)!=0: r[g]=v%q if q else v
        return frozenset(r.items())
    D={}; F2=Counter(); triples=set(); bad=0; cnt=0
    for yp,hs in fib.items():
        for a,b in itertools.permutations(hs,2):
            df=diff(T[(a,)+yp],T[(b,)+yp])
            assert D.setdefault((a,b),df)==df                      # step (2)
            if len(T[(a,)+yp]-T[(b,)+yp])>=2: F2[(a,b)]+=1
            assert T[(a,)+yp]!=T[(b,)+yp]
        for a,b,c in itertools.permutations(hs,3):
            A,B,C=T[(a,)+yp],T[(b,)+yp],T[(c,)+yp]; cnt+=1
            if len(A-B)<=1 and len(B-C)<=1 and len(A-C)<=1: triples.add((a,b,c))
    Ck=2*k**4*math.factorial(k-1)
    assert all(v<=Ck*d**(k-2) for v in F2.values())               # step (4)
    assert sum(len(h)**3 for h in fib.values())>=eta1**3*d**(k+2)-1e-6
    # step (6),(7): signed elements
    signed=[(G.comb((s,e))) for e in ee for s in ((1,) if q2 else (1,-1))]
    def zs(a,b):
        A=set(G.comb((1,H[a]),(-1,s)) for s in signed); B=set(G.comb((1,H[b]),(-1,s)) for s in signed); return A&B
    pz={}
    for a,b,c in triples:
        if (b,c) not in pz:
            pz[(b,c)]=zs(b,c); assert 1<=len(pz[(b,c)])<=2
        assert any(G.comb((1,H[a]),(-1,z)) in set(signed) for z in pz[(b,c)])
    best=0
    if triples:
        cc=Counter((b,c) for a,b,c in triples); (b,c),m=cc.most_common(1)[0]
        for z in pz[(b,c)]:
            for s in ((1,) if q2 else (1,-1)):
                best=max(best,sum(1 for h in H if G.comb((1,h),(-1,z)) in set(G.comb((s,e)) for e in ee)))
        assert best>=m/4
    print('%-28s q=%s d=%d k=%d: |T|/d^k=%.3f, triples/d^3=%.3f (eta_1^3/2=%.4f), max|F_2|=%d, overlap found %d (bound %.2f)'%(name,q or 'inf',d,k,eta1,len(triples)/d**3,eta1**3/2,max(F2.values(),default=0),best,eta1**3*d/8))
def e(i): return ((('e',i),1),)
def x(i): return ((('x',i),1),)
for q in (0,2,3,4,5,6):
    G=Grp(q)
    for d in (12,24,40):
        H=[G.comb((1,x(0)),(1,e(i))) for i in range(d//2)]+[G.comb((1,x(1)),(-1,e(i))) for i in range(d//2,d)]
        run('two halves',q,H,d,G.comb((1,x(0)),(1,x(1))),(1,1),(-1,1),)
        H=[G.comb((1,x(0)),(1,e(i))) for i in range(d)]
        run('full translate',q,H,d,G.comb((2,x(0))),(1,1),(-1,-1))
        run('full translate, signs +-',q,H,d,(),(1,-1),(-1,1))
        H=[G.comb((1,e((i+1)%d)),(1,e(i))) if i<2*d//3 else G.comb((1,x(1)),(1,e(i))) for i in range(d)]
        run('path + translate',q,H,d,G.comb((2,x(1))),(1,1),(-1,-1))
        run('path + translate, difference',q,H,d,(),(1,-1),(-1,1))
    for d in (9,14):
        H=[G.comb((1,x(0)),(1,e(i))) for i in range(d//2)]+[G.comb((1,x(1)),(1,e(i))) for i in range(d//2,d)]
        run('two translates',q,H,d,G.comb((2,x(0)),(1,x(1))),(1,1,1),(-1,-1,-1))
        H=[G.comb((1,x(0)),(1,e(i))) for i in range(d)]
        run('full translate, k=3',q,H,d,G.comb((1,x(0))),(1,1,-1),(-1,-1,1))
