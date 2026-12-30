"""Section 5: (5.1), (5.3), (5.4), (5.5) with random 'good' sets; 0-1 BFS on a large finite box (paths may use the whole box)."""
import numpy as np, itertools
from collections import deque
rng=np.random.default_rng(7)
def T01(active,start,D,M):
    n=2*M+1; dist=np.full((n,)*D,10**9); s=tuple(c+M for c in start); dist[s]=0; dq=deque([s])
    while dq:
        u=dq.popleft(); du=dist[u]
        for l in range(D):
            for sg in(1,-1):
                v=list(u); v[l]+=sg
                if not 0<=v[l]<n: continue
                v=tuple(v); w=du+int(active[v])
                if w<dist[v]:
                    dist[v]=w
                    (dq.append if active[v] else dq.appendleft)(v)
    return dist
def grid(D,M): return np.stack(np.meshgrid(*[np.arange(-M,M+1)]*D,indexing='ij'),-1)
def blob_bad(D,M,p,rad):
    """bad set: union of random balls, so that badness has a range"""
    n=2*M+1; bad=np.zeros((n,)*D,bool); X=grid(D,M)
    for c in np.argwhere(rng.random((n,)*D)<p):
        r=rng.integers(0,rad+1); bad|=(np.abs(X-(c-M)).max(-1)<=r)
    return bad
viol=0; tests=0
for D,M,p,rad,reps in((1,300,0.02,6,60),(2,40,0.01,4,25),(3,11,0.01,2,8)):
    X=grid(D,M); 
    for rep in range(reps):
        good=~blob_bad(D,M,p,rad)
        for c in (1,2,2*5**D):
            z=tuple(rng.integers(-3,4,size=D)); az=np.abs(X-np.array(z)).max(-1)
            T0=T01(good,z,D,M); Xs=max(0,(az-c*T0).max())
            for Z in (3,7,M//2):
                act=good&(az<=Z); T=T01(act,z,D,M)
                bad=(np.minimum(az,Z)>c*T+Xs).sum(); viol+=bad; tests+=az.size
                # (5.1)
                for l in range(D):
                    d=np.diff(T,axis=l); assert np.abs(d).max()<=1
                    sl=[slice(None)]*D; sl[l]=slice(1,None); assert act[tuple(sl)][d==1].all()
                    sl[l]=slice(None,-1); assert act[tuple(sl)][d==-1].all()
            # (a)
            a0=np.abs(X).max(-1); T00=T01(good,(0,)*D,D,M); Xs0=max(0,(a0-c*T00).max())
            for d0R in (1,4,M//3):   # d0+R+2
                act=good&(a0>=d0R); T=T01(act,(0,)*D,D,M)
                viol+=(a0>c*T+c*D*d0R+Xs0).sum(); tests+=a0.size
                assert (T[a0<d0R]==0).all()
print("violations of (5.3)/(5.4):",viol,"of",tests)
