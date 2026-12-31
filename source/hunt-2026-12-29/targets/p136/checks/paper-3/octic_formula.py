# Test program of the author of the paper p136-cubic-nls-flat-tori-all-small-data. Subject: Remark 8.5. Evidence, not a part of a proof.
# Exact comparison of the coefficient of the octuple n=(0,2q,p+q,p+q), m=(q,q,p,p+2q) in the term of degree eight of the normal form of the cubic equation
# (iterated brackets, own program) with the closed formula of Lemma 31.2 of Part 5, for random p,q in Z^2 and random rational G. lambda=1.
import itertools, random
from fractions import Fraction as Fr
from functools import lru_cache
random.seed(5)
def nf(G):
    la=Fr(1)
    o=lru_cache(None)(lambda p: sum(G[a][b]*p[a]*p[b] for a in range(2) for b in range(2)))
    add=lambda *ps: tuple(sum(p[a] for p in ps) for a in range(2))
    sub=lambda p,q: tuple(p[a]-q[a] for a in range(2))
    Om=lambda n,m: sum(o(p) for p in n)-sum(o(p) for p in m)
    # coefficients are real multiples of i^k; keep (value) with chi = i * chir, brackets: {P,Q} = -i[..]
    def H4(n,m): return la/2
    def chir(n,m):            # chi_2 = i*chir
        if sorted(n)==sorted(m): return Fr(0)
        return (la/2)/Om(n,m)
    def h0(n,m): return (la/2) if sorted(n)==sorted(m) else Fr(0)
    def br(P,dp,Q,dq):        # returns R with {P, i Q} = R  for real-valued P, Q (since -i*i = 1)
        @lru_cache(None)
        def R(n,m):
            d=dp+dq-1; tot=Fr(0); c1=0
            idx=range(d)
            # term 1: c_P(l,n';m') c_Q(n'';l,m'')   |n'|=dp-1,|m'|=dp,|n''|=dq,|m''|=dq-1
            s1=Fr(0); k1=0
            for nn in itertools.combinations(idx,dp-1):
                n1=tuple(n[i] for i in nn); n2=tuple(n[i] for i in idx if i not in nn)
                for mm in itertools.combinations(idx,dp):
                    m1=tuple(m[i] for i in mm); m2=tuple(m[i] for i in idx if i not in mm)
                    l=sub(add(*m1),add(*n1)) if n1 else add(*m1)
                    s1+=P(tuple(sorted((l,)+n1)),tuple(sorted(m1)))*Q(tuple(sorted(n2)),tuple(sorted((l,)+m2))); k1+=1
            s2=Fr(0); k2=0
            for nn in itertools.combinations(idx,dp):
                n1=tuple(n[i] for i in nn); n2=tuple(n[i] for i in idx if i not in nn)
                for mm in itertools.combinations(idx,dp-1):
                    m1=tuple(m[i] for i in mm); m2=tuple(m[i] for i in idx if i not in mm)
                    l=sub(add(*n1),add(*m1)) if m1 else add(*n1)
                    s2+=P(tuple(sorted(n1)),tuple(sorted((l,)+m1)))*Q(tuple(sorted((l,)+n2)),tuple(sorted(m2))); k2+=1
            return dp*dq*(s1/k1-s2/k2)
        return R
    A=br(H4,2,chir,2); B=br(h0,2,chir,2)
    A2=br(A,3,chir,2); B2=br(B,3,chir,2)
    h1=lambda n,m: A(n,m)/2
    h2=lambda n,m: A2(n,m)/3+B2(n,m)/6
    return h1,h2,Om

ok=0
for t in range(12):
    while True:
        p=tuple(random.randint(-3,3) for _ in range(2)); q=tuple(random.randint(-3,3) for _ in range(2))
        if p[0]*q[1]-p[1]*q[0]==0: continue
        M=[[Fr(random.randint(-9,9),random.randint(1,7)) for _ in range(2)] for _ in range(2)]
        G=[[sum(M[k][a]*M[k][b] for k in range(2))+(Fr(1,7) if a==b else 0) for b in range(2)] for a in range(2)]
        g=lambda x,y: sum(G[a][b]*x[a]*y[b] for a in range(2) for b in range(2))
        A,B,C=g(p,p),g(p,q),g(q,q)
        if B*(A*A-4*B*B)*(B*B-4*C*C)!=0: break
    f=lambda i,j: tuple(i*p[a]+j*q[a] for a in range(2))
    n=tuple(sorted((f(0,0),f(0,2),f(1,1),f(1,1)))); m=tuple(sorted((f(0,1),f(0,1),f(1,0),f(1,2))))
    try: h2=nf(G)[1](n,m)*144
    except ZeroDivisionError: print('zero divisor of another quadruple, skipped'); continue
    claim=8*(A*C-B*B)**2*(A*C+B*B)/(A*B*B*C*(A*A-4*B*B)*(B*B-4*C*C))
    ok+=(h2==claim); print(p,q,h2==claim)
print('equal:',ok)
