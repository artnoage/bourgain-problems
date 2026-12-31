#!/usr/bin/env python3
"""Runs E1: comparison of the observed slow variation of the actions with first order averaging for ALL resonant monomials of degree 6
(modes <= 10), not only for (1,8,4,7).

For a quadruple Q=(a,b;c,d) let C_Q = sum_l C_{Q,l} I_l (l runs over all modes, coefficient of I_l q_a q_b qb_c qb_d + c.c.).
First order: I_j varies by  4 |C_Q| |kappa_j| sqrt(prod I^{|kappa|}) / |Delta_Q|  (max - min).  Sum over all Q which contain j: 'pred'.
The non-resonant (fast, forced) oscillations of size O(A) are removed in the runs by the averages over windows of length 2 pi, but not completely.
"""
import re, sys, numpy as np
from collections import Counter, defaultdict
from itertools import combinations_with_replacement as cwr
from normalform import S, mult
from run_dyn import Delta, freq6, f2freq
K=10
def res():
    """all resonant monomials of degree 6 of (f2/3) mean |u|^6 with k != 0; key: irreducible part"""
    by=defaultdict(list)
    for t in cwr(range(1,K+1),3): by[sum(x*x for x in t)].append(t)
    out=defaultdict(dict)
    for L in by.values():
        for x in range(len(L)):
            for y in range(x+1,len(L)):
                q,qb=L[x],L[y]; s=S(*sorted(q+qb))
                if s==0: continue
                c=float(8*s*mult(q)*mult(qb))/3
                cq,cb=Counter(q),Counter(qb); com=cq&cb
                irr=(tuple(sorted((cq-com).elements())),tuple(sorted((cb-com).elements())))
                out[irr][tuple(sorted(com.elements()))]=c
    return out
R=res()
def predict(I,b,f2):
    w=np.array([freq6(I,b,j)+f2freq(I,f2,j) for j in range(1,K+1)]); p=np.zeros(K); best=[('',0)]*K
    for (q,qb),d in R.items():
        C=f2*sum(c*np.prod([I[l-1] for l in com]) if com else c for com,c in d.items())
        P=np.sqrt(np.prod([I[l-1] for l in q+qb])); D=sum(w[l-1] for l in q)-sum(w[l-1] for l in qb)
        k=np.zeros(K)
        for l in q: k[l-1]+=1
        for l in qb: k[l-1]-=1
        # H contains 2 C P cos(phi), phi' = D:   delta I_j = k_j 4 |C| P / |D|
        a=4*abs(C)*P/abs(D)*np.abs(k)
        p+=a
        for j in range(K):
            if a[j]/I[j]>best[j][1]: best[j]=('%s-%s'%(q,qb),a[j]/I[j])
    return p/I,best
if __name__=='__main__':
    print('number of quadruples (and longer resonant indices) with modes <= %d: %d'%(K,len(R)))
    print('#  M     A     f2 | I1 obs/pred | I4 obs/pred | I7 obs/pred | I8 obs/pred | strongest monomial for I7, I8')
    for l in open(sys.argv[1]):
        if l.startswith('#') or not l.strip(): continue
        t=l.split(); M,A,f2=float(t[0]),float(t[1]),float(t[2]); obs=[float(x) for x in t[5:9]]
        rng=np.random.default_rng(int(1000*M+10000*A))
        I=np.array([A*j**(-M)*rng.uniform(.5,1) for j in range(1,K+1)])
        p,best=predict(I,1.0,f2)
        print('%4g %6g %5g | %s | %s (%.0e), %s (%.0e)'%(M,A,f2,' | '.join('%.1e/%.1e'%(o,p[j-1]) for o,j in zip(obs,(1,4,7,8))),best[6][0],best[6][1],best[7][0],best[7][1]))
