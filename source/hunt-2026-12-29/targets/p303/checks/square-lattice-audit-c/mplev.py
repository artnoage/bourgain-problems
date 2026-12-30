"""critical levels of a coin with 50 digits (coin re-unitarised): list of (w, |x|, |y|), sorted by argument"""
import numpy as np, mpmath as mp
from itertools import combinations
EX=[(1,0,0),(-1,0,1),(0,1,0),(0,-1,1)]
def levels_mp(C0,dps=50):
    mp.mp.dps=dps; C=mp.matrix(C0.tolist())
    for _ in range(8): C=(C+(C.H)**-1)/2
    A={}
    for m in range(5):
        for S in combinations(range(4),m):
            d=mp.det(mp.matrix([[C[i,j] for j in S] for i in S])) if m else mp.mpf(1); e=[1,1,0]
            for i in S: e=[e[k]+EX[i][k] for k in range(3)]
            A[tuple(e)]=A.get(tuple(e),0)+(-1)**m*d
    def quart(w):
        P={(i,j):sum(A.get((i,j,n),0)*w**n for n in range(3)) for i in range(3) for j in range(3)}; Q=[mp.mpf(0)]*5
        for i in range(3):
            for k in range(3): Q[i+k]+=P[i,1]*P[k,1]-4*P[i,2]*P[k,0]
        return Q,P
    def disc(w):
        (e,d,c,b,a),_=quart(w); I=12*a*e-3*b*d+c*c; J=72*a*c*e+9*b*c*d-27*a*d*d-27*e*b*b-2*c**3; return (4*I**3-J**2)/27
    N=32; v=[disc(mp.expjpi(mp.mpf(2*k)/N)) for k in range(N)]; co=[sum(v[k]*mp.expjpi(-mp.mpf(2*k*j)/N) for k in range(N))/N for j in range(25)]
    r=mp.polyroots([co[4+16-k] for k in range(17)],maxsteps=2000,extraprec=600); out=[]
    for w in sorted(r,key=lambda w:mp.arg(w)%(2*mp.pi)):
        Q,P=quart(w); rt=mp.polyroots(Q[::-1],maxsteps=2000,extraprec=600); i,j=min(((i,j) for i in range(4) for j in range(i)),key=lambda t:abs(rt[t[0]]-rt[t[1]])); X=(rt[i]+rt[j])/2
        al=sum(P[i,2]*X**i for i in range(3)); be=sum(P[i,1]*X**i for i in range(3)); Y=-be/(2*al); z=mp.sqrt(w); out.append((w,float(abs(X/z)),float(abs(Y/z)),float(mp.log(abs(w)))))
    return out
