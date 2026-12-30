"""Exact check of the averaging step (6.9) and of (6.2) in Lemma 6.2 on small random label spaces (test of formulas, not a proof)."""
import random, itertools
from fractions import Fraction as Fr
def run(seed):
    rng=random.Random(seed); nl=rng.randint(1,3); ng=rng.randint(1,4); m2=rng.randint(2,4)
    def pr(n):
        w=[rng.randint(1,9) for _ in range(n)]; s=sum(w); return [Fr(a,s) for a in w]
    pl,pg=pr(nl),pr(ng); tau=Fr(1,5)
    badl=[rng.random()<.3 for _ in range(nl)]; badg=[rng.random()<.4 for _ in range(ng)]
    beta=sum(p for p,b in zip(pg,badg) if b)
    f={(a,b):Fr(rng.randint(-9,9)) for a in range(nl) for b in range(ng)}
    atoms=[(a,r) for a in range(nl) for r in range(m2)]; pS={(a,r):pl[a]/m2 for a,r in atoms}
    A={}; PJ={}
    for JJ in itertools.product(range(ng),repeat=m2):
        p=Fr(1)
        for b in JJ: p*=pg[b]
        PJ[JJ]=p
        r1=next((r for r in range(m2) if badg[JJ[r]]),None)
        L={(a,r) for a,r in atoms if badl[a] or r==r1}
        free=[s for s in atoms if s not in L]
        if not free: return 0
        a={s:(tau/2*Fr(rng.randint(-10,10),10) if s in L else None) for s in atoms}
        # the free part: constant such that the mean is 1
        c=(1-sum(pS[s]*a[s] for s in atoms if s in L))/sum(pS[s] for s in free)
        for s in free: a[s]=c
        A[JJ]=a
    top=max(max(a.values()) for a in A.values())
    aJ={}
    for al in range(nl):
        for b in range(ng):
            v=Fr(0)
            for r in range(m2):
                v+=sum(PJ[JJ]/pg[b]*A[JJ][(al,r)] for JJ in PJ if JJ[r]==b)
            aJ[(al,b)]=v/m2
    lhs=sum(pl[a]*pg[b]*aJ[(a,b)]*f[(a,b)] for a in range(nl) for b in range(ng))
    rhs=sum(PJ[JJ]*sum(pS[(a,r)]*A[JJ][(a,r)]*f[(a,JJ[r])] for a,r in atoms) for JJ in PJ)
    assert lhs==rhs
    assert sum(pl[a]*pg[b]*aJ[(a,b)] for a in range(nl) for b in range(ng))==1
    for a in range(nl):
        for b in range(ng):
            if badl[a]: assert abs(aJ[(a,b)])<=tau/2
            elif badg[b]: assert abs(aJ[(a,b)])<=tau/2+top*(m2-1)*beta
    return 1
print('instances used', sum(run(s) for s in range(4000)), ': all assertions true')
