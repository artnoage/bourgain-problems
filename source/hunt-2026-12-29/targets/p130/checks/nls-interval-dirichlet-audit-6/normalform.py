#!/usr/bin/env python3
"""Exact rational second order normal form of  i q_j' = j^2 q_j + [f(|u|^2)u]_j,  u = sqrt2 sum q_j sin jx,  f(y)=y (b=1).

H = sum j^2 |q_j|^2 + H4,  H4 = (1/2) mean |u|^4 = 2 sum_{abcd} S(a,b,c,d) q_a q_b qb_c qb_d,
S(a,b,c,d) = mean over the circle of sin ax sin bx sin cx sin dx  (rational: multiples of 1/16).
chi = i H4nr / D,  H6 = {H4res, chi} + (1/2){H4nr, chi}.  For a monomial with D = 0 the first bracket gives nothing
(resonant part of H4 depends on the actions only, chi has only D != 0), and
coefficient = sum_n sum_splittings (d_{q_n} H4)_{1 q, 2 qb} (d_{qb_n} H4)_{2 q, 1 qb} / D(2 q, 1 qb, qb_n).

Checks: (1) all coefficients of I_i I_j I_l, i,j,l <= 9, against (3.19) of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md;
(2) all resonant monomials of degree 6 with modes <= 13 which are not functions of the actions: the b^2-part of the coefficient;
(3) coefficient of the quintic part (f2/3) mean |u|^6 for resonant quadruples with |q_1|^2.
"""
from fractions import Fraction as Fr
from itertools import product, combinations_with_replacement as cwr
from functools import lru_cache
from math import factorial
from collections import Counter

@lru_cache(None)
def S(*m):
    """mean of the product of sin(m_i x), i=1..2p"""
    p2=len(m); s=0
    for e in product((1,-1),repeat=p2-1):          # first sign +, factor 2 by symmetry (even number of factors)
        t=m[0]+sum(x*y for x,y in zip(e,m[1:]))
        if t==0:
            pr=1
            for x in e: pr*=x
            s+=pr
    # (1/(2i))^{2p} = (-1)^p / 4^p
    p=p2//2
    return Fr(2*s*(-1)**p,4**p)
def S4(a,b,c,d): return S(*sorted((a,b,c,d)))

def mult(t):
    r=factorial(len(t))
    for v in Counter(t).values(): r//=factorial(v)
    return r

def dqb(n,ab,c):
    """coefficient of q_a q_b qb_c in d H4nr / d qb_n  (ab a sorted pair); zero if resonant"""
    a,b=ab; D=a*a+b*b-c*c-n*n
    if D==0: return Fr(0),D
    return 4*mult(ab)*S4(a,b,c,n),D        # 2*S*ordered pairs(ab)*2 (n is the first or the second bar letter; the derivative counts both)

def coeff6(q,qb):
    """coefficient of the monomial prod q prod qb (3 letters each, D=0) in (1/2){H4nr,chi}"""
    q=tuple(sorted(q)); qb=tuple(sorted(qb)); tot=Fr(0)
    N=sum(q)+sum(qb)
    seen=set()
    for i in range(3):
        for j in range(3):
            q1=q[i]; rest_q=tuple(q[k] for k in range(3) if k!=i)
            qb1=qb[j]; rest_qb=tuple(qb[k] for k in range(3) if k!=j)
            key=(q1,qb1)
            if key in seen: continue
            seen.add(key)
            for n in range(1,N+1):
                v2,D2=dqb(n,rest_q,qb1)              # two q's, one qb  (derivative with respect to qb_n)
                if v2==0: continue
                v1,D1=dqb(n,rest_qb,q1)              # conjugate: two qb's, one q (derivative with respect to q_n), real coefficients
                if v1==0: continue
                assert D1==D2, (q,qb,n)              # D1 is the number of the conjugate monomial, D(lambda) = -D1
                tot+=v1*v2/D2
    return tot

def Z319(i,j,l):
    """coefficient of I_i I_j I_l in (3.19) with b=1"""
    c=Counter((i,j,l)); r=Fr(0)
    if len(c)==1: return -Fr(1,32*i*i)
    if len(c)==2:
        a=[k for k,v in c.items() if v==2][0]; b=[k for k,v in c.items() if v==1][0]
        return -Fr(1,8)*(Fr(1,(a-b)**2)+Fr(1,(a+b)**2))
    return Fr(0)

if __name__=='__main__':
    bad=0; cnt=0
    for t in cwr(range(1,10),3):
        c=coeff6(t,t); z=Z319(*t); cnt+=1
        if c!=z: bad+=1; print('differs',t,c,z)
    print('(1) coefficients of I_i I_j I_l, i<=j<=l<=9: %d compared with (3.19), %d differ'%(cnt,bad))
    # (2) resonant monomials of degree 6, modes <= 13
    Nm=13; tr=list(cwr(range(1,Nm+1),3)); by={}
    for t in tr: by.setdefault(sum(x*x for x in t),[]).append(t)
    nres=0; nz=[]; quint=[]
    for lst in by.values():
        for x in range(len(lst)):
            for y in range(x+1,len(lst)):
                q,qb=lst[x],lst[y]
                s6=S(*sorted(q+qb))
                c=coeff6(q,qb)
                if s6!=0 or c!=0:
                    nres+=1
                    # (f2/3) mean|u|^6 = (f2/3)*8*sum S6 ...
                    f=Fr(8,3)*mult(q)*mult(qb)*s6
                    if c!=0: nz.append((q,qb,c,f))
                    quint.append((q,qb,c,f))
    print('(2) resonant monomials of degree 6 with modes <= %d, k != 0, and a non-zero coefficient: %d; of these with a non-zero b^2-part: %d'%(Nm,nres,len(nz)))
    for r in nz[:20]: print('    ',r)
    print('(3) coefficients with |q_1|^2 (quadruples a^2+b^2=c^2+d^2): (q; qb; b^2-part; f2-part)')
    for q,qb,c,f in quint:
        com=list((Counter(q)&Counter(qb)).elements())
        if com: print('    ',q,qb,c,f)
