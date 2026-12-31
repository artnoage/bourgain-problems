#!/usr/bin/env python3
"""Third order (b f2) correction of the resonant coupling: coefficient c3 of b f2 I_1^2 q_a q_b qb_c qb_d (degree 8), exact.
Resonant part of {H6nr, chi4}: sum over n and splittings of v1 v2 / D(m2), one factor from H4 = (b/2) mean|u|^4, the other from H6 = (f2/3) mean|u|^6.
Check: the same formula for the coefficients of I_1^3 I_j (functions of the actions) gives the b f2 I_1^3 part of the frequencies, which can be compared with
the exact linearization at the standing wave (standing2.py)."""
from fractions import Fraction as Fr
from itertools import combinations
from collections import Counter
from normalform import S, mult
def H4(q,qb): return 2*mult(q)*mult(qb)*S(*sorted(q+qb))              # (1/2)*4*S
def H6(q,qb): return Fr(8,3)*mult(q)*mult(qb)*S(*sorted(q+qb))
def add(t,n): return tuple(sorted(t+(n,)))
def D(q,qb): return sum(x*x for x in q)-sum(x*x for x in qb)
def subs(t,k):
    """distinct sub-multisets of size k with the complement"""
    seen=set()
    for idx in combinations(range(len(t)),k):
        s=tuple(t[i] for i in idx); r=tuple(t[i] for i in range(len(t)) if i not in idx)
        if (s,r) not in seen: seen.add((s,r)); yield s,r
def coeff8(q,qb):
    q=tuple(sorted(q)); qb=tuple(sorted(qb)); N=sum(q)+sum(qb); tot=Fr(0)
    # m1 contains q_n (letters: i q's and j qb's from the monomial, plus q_n), m2 contains qb_n
    for (HA,da),(HB,db) in (((H4,2),(H6,3)),((H6,3),(H4,2))):
        # m1 in HA: da q's in total, one is q_n -> da-1 outer q's, da outer qb's;  m2 in HB: db outer q's, db-1 outer qb's
        for s1,r1 in subs(q,da-1):
            for s2,r2 in subs(qb,da):
                for n in range(1,N+1):
                    m1=(add(s1,n),s2); m2=(r1,add(r2,n)); d=D(*m2)
                    if d==0: continue
                    a=HA(*m1)
                    if a==0: continue
                    b=HB(*m2)
                    if b==0: continue
                    tot+=a*Counter(m1[0])[n]*b*Counter(m2[1])[n]/d
    return tot
if __name__=='__main__':
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        from standing2 import solve
    print('check: b f2 I_1^3 part of omega_j - omega_12 at the standing wave, from coefficients of I_1^3 I_j, against the exact linearization (I_1=0.003, f2=+-1, b=+-1)')
    c={j:coeff8((1,1,1,j),(1,1,1,j)) for j in (2,3,5,7,9,10,11,12)}
    I1=0.003; w={(b,f):solve(I1,b,f) for b in (1.,-1.) for f in (1.,-1.)}
    for j in (2,3,5,7,9,10,11):
        ex=sum(b*f*(w[b,f][j-1]-w[b,f][11]) for b in (1.,-1.) for f in (1.,-1.))/4/I1**3
        print('  j=%2d  normal form %.5f   exact %.5f'%(j,float(c[j]-c[12]),ex))
    for Q in ((3,11,7,9),(2,11,5,10),(1,8,4,7)):
        a,b,cc,d=Q; print('c3 for',Q,':',coeff8((1,1,a,b),(1,1,cc,d)),'=',float(coeff8((1,1,a,b),(1,1,cc,d))))
