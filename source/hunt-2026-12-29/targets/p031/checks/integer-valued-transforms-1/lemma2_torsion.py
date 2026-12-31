# Lemma 2 with a non-injective pi: Delta = Z^d x Z/m, pi = projection to R^d. Exact integer arithmetic.
import itertools, random
random.seed(9)
from importlib import util
src=open("lemma2.py").read().split("run(1,400,60)")[0]
ns={}; exec(src,ns); hnf_span,member=ns["hnf_span"],ns["member"]
def closure(gens,inB,m):
    red=lambda t: tuple(t[:-1])+(t[-1]%m,)
    S={red(g) for g in gens}|{red(tuple(-a for a in g)) for g in gens}|{(0,)*len(gens[0])}
    ch=True
    while ch:
        ch=False; L=list(S)
        for a in L:
            for b in L:
                c=red(tuple(x-y for x,y in zip(a,b)))
                if c not in S and inB(c): S.add(c); ch=True
    return S
for d,trials,size in ((1,400,30),(2,250,9)):
    bad=nontriv=0; nosh=0
    for _ in range(trials):
        m=random.choice([2,3,4,6]); cs=[[random.randint(-2,2) for _ in range(d)] for _ in range(d)]+[[int(i==j) for j in range(d)] for i in range(d)]
        rs=[random.randint(2,size) for _ in cs]
        inB=lambda p,f=1: all(abs(f*sum(a*b for a,b in zip(c,p[:d])))<=r for c,r in zip(cs,rs))
        B=[p+(t,) for p in itertools.product(*[range(-r,r+1) for r in rs[-d:]]) for t in range(m) if inB(p+(t,))]
        T0=closure([random.choice(B) for _ in range(random.randint(1,3))],inB,m)
        rel=(0,)*d+(m,)
        T0s={t for t in T0 if inB(t,2*d)}; K=hnf_span(list(T0s)+[rel],d+1)
        KB={p for p in B if inB(p,2*d) and member(p,K)}
        bad+= KB!=T0s; nontriv+= len(T0s)>1
        K1=hnf_span(list(T0)+[rel],d+1); nosh+= {p for p in B if member(p,K1)}!=T0
    print("Delta = Z^%d x Z/m: trials"%d,trials,"violations:",bad,"nontrivial:",nontriv,"| without shrinking different:",nosh)
