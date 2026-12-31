"""Check of the auditor's direct proof of "only if" in Corollary 2 (one cyclic group Z/N, two parts, constants 7 and 14).
F^0 = {lam : |lam|_N < 3N/8}, F^1 = the rest; gamma = floor(N/2); m_theta,x = om_theta(conj(x) zeta) dzeta,
l_theta,x,y = (1+Re(y zeta^-gamma)) om_theta(conj(x) zeta) dzeta (theta = 3, 4): probability measures on R_N.
lam in F^0:  x^(lam*)            = 4 int zeta^lam dm_2,x - 3 int zeta^lam dm_{8/3},x
lam in F^1:  y x^((lam-gamma)*)  = (2/3) sum_{v^3=1} conj(v) [4 int zeta^lam dl_3,x,vy - 3 int zeta^lam dl_4,x,vy]
Exact rational arithmetic; the integrals are computed from the definition (integration of monomials over R_N).
"""
from fractions import Fraction as Fr
from collections import defaultdict
pos=lambda a:a if a>0 else a*0
def dist(l,M): r=l%M; return min(r,M-r)
def star(l,M): r=l%M; return r if 2*r<=M else r-M
def clean(d): return {k:c for k,c in d.items() if c}
def m(N,lam,th):                                   # int zeta^lam dm : exponent of x -> coefficient
    o=defaultdict(Fr)
    for j in range(-N,N+1):
        if (j+lam)%N==0: o[-j]+=pos(1-th*Fr(abs(j),N))
    return clean(o)
def l(N,lam,th):                                   # int zeta^lam dl_{theta,x,vy} : (exponent of v, of x, of y) -> coefficient
    o=defaultdict(Fr); g=N//2
    for j in range(-N,N+1):
        c=pos(1-th*Fr(abs(j),N))
        for p,e,f in ((j,0,1),(j-g,1,Fr(1,2)),(j+g,-1,Fr(1,2))):
            if (p+lam)%N==0: o[(e,-j,e)]+=c*f
    return clean(o)
cnt=[0,0]
for N in range(2,161):
    g=N//2
    for th in (Fr(2),Fr(8,3)): assert m(N,0,th)=={0:1}
    for th in (Fr(3),Fr(4)): assert l(N,0,th)=={(0,0,0):1}
    for lam in range(1,N):
        A=[m(N,lam,Fr(2)),m(N,lam,Fr(8,3))]; B=[l(N,lam,Fr(3)),l(N,lam,Fr(4))]
        for q in A: assert 0 not in q and all(c>=0 for c in q.values()) and sum(q.values())<=1
        for q in B: assert all((k[1],k[2])!=(0,0) and c>=0 for k,c in q.items()) and sum(q.values())<=1
        o=defaultdict(Fr)
        if 8*dist(lam,N)<3*N:
            for q,w in zip(A,(4,-3)):
                for k,c in q.items(): o[k]+=w*c
            assert clean(o)=={star(lam,N):1},(N,lam); cnt[0]+=1
        else:
            for q,w in zip(B,(4,-3)):
                for k,c in q.items():
                    if (k[0]-1)%3==0: o[k[1:]]+=2*w*c       # the mean over v^3=1 with conj(v) keeps the exponents 1 mod 3
            assert clean(o)=={(star(lam-g,N),1):1},(N,lam,clean(o)); cnt[1]+=1
print("N=2..160: exact for all %d + %d elements lam != 0; masses 1, coefficients >= 0 with sum <= 1, no trivial character for lam != 0"%tuple(cnt))
