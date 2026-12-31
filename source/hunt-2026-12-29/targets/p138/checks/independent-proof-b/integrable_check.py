# For the cubic equation the resonant |k|=6 coefficient must vanish once all intermediate modes are in Lambda (here N>=6).
import itertools
from fractions import Fraction as F
from collections import defaultdict
from series import Frame, bracket
from prelim import integral_series, freeze
def test(N,target):
    modes=list(range(-N,N+1)); L=len(modes); fr=Frame(modes,set(),{}, {}, {})
    zero=(0,)*L
    # quartic part of (1/2)(1/2pi)int|u|^4 with M frozen at 0 : Q coefficients
    Q=defaultdict(F)
    for a,b in itertools.combinations_with_replacement(range(L),2):
        for c,d in itertools.combinations_with_replacement(range(L),2):
            if modes[a]+modes[b]!=modes[c]+modes[d] or {a,b}=={c,d}: continue
            al=[0]*L; be=[0]*L
            al[a]+=1; al[b]+=1; be[c]+=1; be[d]+=1
            f=lambda v: 2 if 2 in v else 1
            Q[(tuple(x-y for x,y in zip(al,be)),zero)]+=F(4,f(al)*f(be))/2
    kn2=lambda k: sum(x*n*n for x,n in zip(k,modes))
    G={a:c/kn2(a[0]) for a,c in Q.items()}
    tgt=tuple(target.get(n,0) for n in modes)
    s=F(0)
    keys=list(Q)
    for a in keys:
        k2=tuple(x-y for x,y in zip(tgt,a[0]))
        b=(k2,zero)
        if b in G:
            r=bracket(fr,{a:Q[a]},{b:G[b]})
            s-=r.get((tgt,zero),F(0))/2
    return s
for N in range(2,9): print('N=',N,'coefficient of u^(k), k=2e_-1+e_2-2e_1-e_-2 :',test(N,{-1:2,2:1,1:-2,-2:-1}))
for N in range(3,10): print('N=',N,'coefficient for k=e_-3+e_1+e_2-e_-2-e_-1-e_3 :',test(N,{-3:1,1:1,2:1,-2:-1,-1:-1,3:-1}))
