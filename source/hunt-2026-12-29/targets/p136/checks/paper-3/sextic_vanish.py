# Test program of the author of the paper p136-cubic-nls-flat-tori-all-small-data. Subject: Lemma 3.4. Evidence, not a part of a proof.
# Exact test: for integer vectors n_1,n_2,n_3,m_1,m_2,m_3 in Z^d with sum n = sum m, sum n(x)n = sum m(x)m and no n_i = m_j
# the sum over i,j of 1/<G(n_k-m_j), n_l-m_j> ({k,l} = complement of i) is 0, for random positive definite rational G (all terms are defined for generic G).
import itertools, random, sys
from collections import defaultdict
from fractions import Fraction as Fr
random.seed(11)
def run(d,R,trials):
    pts=[p for p in itertools.product(range(-R,R+1),repeat=d)]
    cls=defaultdict(list)
    for t in itertools.combinations_with_replacement(pts,3):
        key=tuple(sum(p[a] for p in t) for a in range(d))+tuple(sum(p[a]*p[b] for p in t) for a in range(d) for b in range(a,d))
        cls[key].append(t)
    pairs=[(A,B) for L in cls.values() for A,B in itertools.combinations(L,2) if not set(A)&set(B)]
    def randG():
        M=[[Fr(random.randint(-50,50),random.randint(1,30)) for _ in range(d)] for _ in range(d)]
        return [[sum(M[k][a]*M[k][b] for k in range(d))+(Fr(1,7) if a==b else 0) for b in range(d)] for a in range(d)]
    bad=0; cnt=0; planar=0
    sample=pairs if len(pairs)<=trials else random.sample(pairs,trials)
    for A,B in sample:
        while True:
            G=randG(); f=lambda p,q: sum(G[a][b]*p[a]*q[b] for a in range(d) for b in range(d))
            den=[]
            for i in range(3):
                k,l=[t for t in range(3) if t!=i]
                for j in range(3):
                    den.append(f([A[k][a]-B[j][a] for a in range(d)],[A[l][a]-B[j][a] for a in range(d)]))
            if all(den): break
        cnt+=1; s=sum(1/x for x in den); bad+=(s!=0)
    print('d=%d box %d: %d sextuples (up to exchange of n and m), tested %d, sum different from 0: %d'%(d,R,len(pairs),cnt,bad))
run(1,12,3000); run(2,4,4000); run(3,1,4000); run(3,2,3000)
