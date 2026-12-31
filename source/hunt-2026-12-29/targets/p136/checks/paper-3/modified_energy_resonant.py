# Test program of the author of the paper p136-cubic-nls-flat-tori-all-small-data. Subject: the cancellation for arbitrary weights, which is used in NOTE-PART-5-2.md, Section 29, and not in the paper. Evidence, not a part of a proof.
# For weights w_n (arbitrary), E4 = (la/2) sum_{non-trivial} (g/Omega) v v vbar vbar. The coefficient of a sextic monomial in {E4,H4} is
# -i la^2 sum over the contractions [ (g/Omega)(l,b;c,d) - (g/Omega)(a,a';l,e) ].   Exact test: it vanishes if S=0 (condition (DC), F_6=0),
# for random rational G and random weights; also for sextuples with common elements.
import itertools, random
from fractions import Fraction as Fr
from collections import defaultdict
random.seed(5)
def run(d,R,trials):
    pts=[p for p in itertools.product(range(-R,R+1),repeat=d)]
    cls=defaultdict(list)
    for t in itertools.combinations_with_replacement(pts,3):
        key=tuple(sum(p[a] for p in t) for a in range(d))+tuple(sum(p[a]*p[b] for p in t) for a in range(d) for b in range(a,d))
        cls[key].append(t)
    pairs=[(A,B) for L in cls.values() for A,B in itertools.combinations(L,2)]
    same=[(t,t) for t in random.sample(list(itertools.combinations_with_replacement(pts,3)),200)]
    sample=(pairs if len(pairs)<=trials else random.sample(pairs,trials))+same
    bad=0; res=0
    for A,B in sample:
        while True:
            M=[[Fr(random.randint(-50,50),random.randint(1,30)) for _ in range(d)] for _ in range(d)]
            G=[[sum(M[k][a]*M[k][b] for k in range(d))+(Fr(1,7) if a==b else 0) for b in range(d)] for a in range(d)]
            om=lambda p: sum(G[a][b]*p[a]*p[b] for a in range(d) for b in range(d))
            w=defaultdict(lambda: Fr(random.randint(-99,99),random.randint(1,20)))
            tot=Fr(0); ok=True; reslocal=Fr(0)
            for (a,a2,b) in itertools.permutations(A):
                for (c,dd,e) in itertools.permutations(B):
                    l=tuple(a[i]+a2[i]-e[i] for i in range(d))
                    def q(x1,x2,y1,y2):
                        if sorted((x1,x2))==sorted((y1,y2)): return Fr(0)
                        O=om(x1)+om(x2)-om(y1)-om(y2)
                        if O==0: raise ZeroDivisionError
                        return (w[x1]+w[x2]-w[y1]-w[y2])/O
                    try: tot+=q(l,b,c,dd)-q(a,a2,l,e)
                    except ZeroDivisionError: ok=False
            if ok: break
        bad+=(tot!=0)
    print('d=%d box %d: %d pairs (common elements allowed), tested %d, coefficient different from 0: %d'%(d,R,len(pairs),len(sample),bad))
run(1,9,1500); run(2,3,1500); run(3,1,600)
