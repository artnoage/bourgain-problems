# Exact coefficients of the Hamiltonian after Step 0 (P^0 in the text), variables u_n, n in Z, all intermediate modes included.
# Letters: (n,+1) = u_n, (n,-1) = conj(u_n). Coefficients are the usual ones (of the monomial X^lambda).
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations
from math import factorial
from collections import Counter
F1=Fr(1); F2=Fr(0)
def setf(f1,f2):
    global F1,F2
    F1=Fr(f1);F2=Fr(f2)
    for g in (coefP,coefB,): g.cache_clear()
def kvec(lam):
    k=Counter()
    for n,s in lam: k[n]-=s
    return {n:v for n,v in k.items() if v}
def D(lam): return sum(-s*n*n for n,s in lam)
def ok(lam): return sum(s for n,s in lam)==0 and sum(s*n for n,s in lam)==0
def simplepairs(lam):
    c=Counter(lam); return [n for n in {n for n,s in lam} if c[(n,1)]==1 and c[(n,-1)]==1]
@lru_cache(None)
def coefP(lam):
    """coefficient of X^lam in P_red at m=0 (terms with m are omitted: m is a separate variable)"""
    if not ok(lam): return Fr(0)
    if simplepairs(lam): return Fr(0)
    r=len(lam); c=Counter(lam)
    den=1
    for v in c.values(): den*=factorial(v)
    k=kvec(lam)
    if r==4:
        if not k: return -F1/2      # |u_a|^4 only
        return F1/2*Fr(4,den)
    if r==6:
        if F2==0: return Fr(0)
        # from mean |u|^6 after elimination of the simple pairs through m, see Lemma 2.1
        # full monomials: coefficient 36/den ; plus the terms -I_h with h in supp kappa' for kappa' = lam minus |u_h|^2 , and for k=0: 12*sum I^3/3
        tot=Fr(36,den)
        # contributions from varkappa (4 letters, no simple pairs) times (m - sum_{h in supp} I_h): remove one pair of a mode h in supp varkappa
        for h in {n for n,s in lam}:
            if c[(h,1)]>=1 and c[(h,-1)]>=1:
                l=list(lam); l.remove((h,1)); l.remove((h,-1)); l=tuple(l)
                if simplepairs(l): continue
                if h not in {n for n,s in l}: continue
                cc=Counter(l); dd=1
                for v in cc.values(): dd*=factorial(v)
                tot-=Fr(36,dd)
        if not k and len({n for n,s in lam})==1: tot+=36*Fr(1,3)
        # 36*e_3 -> 36*(m^3/6 - m S2/2 + S3/3), S3 coefficient above; e_1*|u|^4-type terms are in the loop
        return F2/3*tot
    return Fr(0)
def splits(lam,size):
    seen=set(); idx=range(len(lam))
    for c in combinations(idx,size):
        b=tuple(lam[i] for i in c)
        if b in seen: continue
        seen.add(b)
        s=set(c); yield tuple(lam[i] for i in idx if i not in s), b
def missing(al):
    """the letter c with al+c satisfying (2.5), or None"""
    q=sum(s for n,s in al); p=sum(s*n for n,s in al)
    if q==1: return (p,-1)
    if q==-1: return (-p,1)
    return None
def coefF(lam):     # F' = sum_{|lam|=4,k!=0} P_lam/D(lam), F=-iF'
    if len(lam)!=4 or not kvec(lam): return Fr(0)
    x=coefP(lam)
    return x/D(lam) if x else Fr(0)
@lru_cache(None)
def coefB(n,g,lam):
    """coefficient of X^lam in ad_{F_(1)}^n G, G=g: 'P' (all of P_red), 'Q' = P_(4)"""
    if n==0:
        if g=='Q' and (len(lam)!=4 or not kvec(lam)): return Fr(0)
        return coefP(lam)
    tot=Fr(0)
    for al,be in splits(lam,3):
        c=missing(al)
        if c is None: continue
        cb=(c[0],-c[1])
        lb=tuple(sorted(be+(cb,)))
        f=coefF(lb)
        if f==0: continue
        la=tuple(sorted(al+(c,)))
        a=coefB(n-1,g,la)
        if a==0: continue
        # {A,F} = - sum (dA/du dF'/dubar - dA/dubar dF'/du)
        sg=-1 if c[1]==1 else 1
        tot+=sg*a*la.count(c)*f*lb.count(cb)
    return tot
def P0(lam):
    lam=tuple(sorted(lam)); r=len(lam)
    if not ok(lam): return Fr(0)
    tot=coefP(lam)
    if r==4 and kvec(lam): tot=Fr(0)
    for n in range(1,(r-4)//2+1):
        tot+=(coefB(n,'P',lam)-coefB(n,'Q',lam)/(n+1))/factorial(n)
    return tot
def diag(*modes):
    l=[]
    for n in modes: l+=[(n,1),(n,-1)]
    return tuple(sorted(l))
if __name__=="__main__":
    # check with Lemma 3.12
    for f1,f2 in ((1,0),(1,1),(2,-3)):
        setf(f1,f2)
        for a in range(-4,5):
            for h in range(-6,7):
                if a==h: v=P0(diag(a,a,a)); w=Fr(4,3)*F2
                else: v=P0(diag(a,a,h)); w=-F1*F1/2/Fr((a-h)**2)
                assert v==w,(a,h,v,w)
        for a in range(-3,4):
            for b in range(a+1,4):
                for c in range(b+1,4): assert P0(diag(a,b,c))==0
        # monomials with k!=0, kappa=0 of degree 6
        print("f1,f2=",f1,f2,"mirrored (1,2,-3):",P0(((1,1),(-1,-1),(2,1),(-2,-1),(-3,1),(3,-1))),"(1,1,-2):",P0(((1,1),(-1,-1),(1,1),(-1,-1),(-2,1),(2,-1))))
    print("Lemma 3.12 confirmed for |a|<=4, |h|<=6")
