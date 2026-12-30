"""Tests for A.3 and A.4: double resolvent identity with two removed boxes, injectivity / planarity of the boxes, number of the bonds,
location of the points u,u',v,v', wrap-around; one-site version; path expansion at distance exactly 4; lazy walk count."""
import numpy as np, itertools, random
rng=np.random.default_rng(1)

def nb(p,W):
    a,b=p
    return [(a+1,b),(a-1,b),(a,(b+1)%W),(a,(b-1)%W)]
def green(S,V,W,E):
    S=list(S); ix={p:i for i,p in enumerate(S)}
    H=np.zeros((len(S),len(S)))
    for p in S:
        H[ix[p],ix[p]]=V[p]-E
        for q in nb(p,W):
            if q in ix: H[ix[p],ix[q]]=1
    return np.linalg.inv(H) if len(S) else np.zeros((0,0)),ix
def cyc(b,b0,W):
    d=(b-b0)%W
    return d if d<=W//2 else d-W

def test_boxes(l,W,trials=30,N=None):
    N=N or 3*l+6
    maxu=maxv=0; err=0
    for t in range(trials):
        dens=rng.choice([1.0,0.9,0.7])
        x0=(l+2,int(rng.integers(W)))
        n=int(rng.integers(l+2,2*l+5))
        y=(x0[0]+n,int(rng.integers(W)))
        L=set((a,b) for a in range(0,2*l+2*l+8) for b in range(W) if rng.random()<dens)
        L|={x0,y}
        V={p:4+rng.random()*3 if rng.random()<0.5 else rng.normal()*3 for p in L}
        E=rng.normal()
        box =lambda r:{((x0[0]+i),(x0[1]+j)%W):(i,j) for i in range(-r,r+1) for j in range(-r,r+1)}
        B0=box(l);B1=box(l+1)
        assert len(B1)==(2*l+3)**2          # injective
        # the bonds of S_W inside x+B_{l+1} are the planar ones
        for p,(i,j) in B1.items():
            for q in nb(p,W):
                if q in B1:
                    i2,j2=B1[q]; assert abs(i-i2)+abs(j-j2)==1
        B={p for p in L if p in B0}; Bp={p for p in L if p in B1}
        assert y not in Bp
        G,ix=green(L,V,W,E); GB,iB=green(B,V,W,E); GR,iR=green(L-Bp,V,W,E)
        b1=[(u,up) for u in B for up in nb(u,W) if up in L and up not in B]
        b2=[(v,vp) for v in Bp for vp in nb(v,W) if vp in L and vp not in Bp]
        maxu=max(maxu,len(b1)); maxv=max(maxv,len(b2))
        for u,up in b1:
            assert max(map(abs,B0[u]))==l and up in Bp and up not in B and max(map(abs,B1[up]))==l+1
        for v,vp in b2:
            assert max(map(abs,B1[v]))==l+1 and v not in B
            assert abs(vp[0]-x0[0])<=l+2
        s=sum(GB[iB[x0],iB[u]]*G[ix[up],ix[v]]*GR[iR[vp],iR[y]] for u,up in b1 for v,vp in b2)
        g=G[ix[x0],ix[y]]
        err=max(err,abs(s-g)/(1e-300+max(abs(g),1e-9)))
    return maxu,4*(2*l+1),maxv,4*(2*l+3),err

for l in (1,2,3):
    for W in (2*l+5,2*l+6,2*l+9):
        print("boxes l=%d W=%d: max #(u,u')=%d (bound %d), max #(v,v')=%d (bound %d), rel.err %.2g"%((l,W)+test_boxes(l,W)))
# is W=2l+5 needed? smallest W for which the box x+B_{l+1} is injective and has only planar bonds
for l in (1,2,3):
    for W in range(3,2*l+7):
        r=l+1; pts={}
        ok=True
        for i in range(-r,r+1):
            for j in range(-r,r+1):
                p=(i,j%W)
                if p in pts: ok=False
                pts[p]=(i,j)
        if ok:
            for p,(i,j) in pts.items():
                for q in nb(p,W):
                    if q in pts and abs(pts[q][0]-i)+abs(pts[q][1]-j)!=1: ok=False
        if ok: print("l=%d: smallest admissible W = %d, W_2 = 2l+5 = %d"%(l,W,2*l+5)); break

def test_single(W,trials=200):
    m=0;err=0;mu=0
    for t in range(trials):
        x0=(2,int(rng.integers(W))); n=int(rng.integers(2,5)); y=(2+n,int(rng.integers(W)))
        dens=rng.choice([1.0,0.8,0.6])
        L=set((a,b) for a in range(0,8) for b in range(W) if rng.random()<dens)|{x0,y}
        V={p:rng.normal()*3 for p in L}; E=rng.normal()
        G,ix=green(L,V,W,E)
        Nx=[q for q in nb(x0,W) if q in L]; assert len(set(Nx))==len(Nx)
        Bp=set(Nx)|{x0}; assert y not in Bp
        GR,iR=green(L-Bp,V,W,E)
        b2=[(v,vp) for v in Bp for vp in nb(v,W) if vp in L and vp not in Bp]
        assert all(v!=x0 for v,_ in b2) and all(abs(vp[0]-x0[0])<=2 for _,vp in b2)
        m=max(m,len(b2)); mu=max(mu,len(Nx))
        s=sum(1/(V[x0]-E)*G[ix[up],ix[v]]*GR[iR[vp],iR[y]] for up in Nx for v,vp in b2)
        g=G[ix[x0],ix[y]]; err=max(err,abs(s-g)/max(abs(g),1e-9))
    return mu,m,err
for W in (3,4,5,7): print("one site, W=%d: max |N(x)|=%d, max #(v,v')=%d (bound 12), rel.err %.2g"%((W,)+test_single(W)))
# slabs of the Remark
def test_slab(l,W,trials=60):
    mu=mv=0;err=0
    for t in range(trials):
        x0=(l+2,int(rng.integers(W))); n=int(rng.integers(l+2,l+5)); y=(x0[0]+n,int(rng.integers(W)))
        dens=rng.choice([1.0,0.8,0.6])
        L=set((a,b) for a in range(0,2*l+8) for b in range(W) if rng.random()<dens)|{x0,y}
        V={p:rng.normal()*3 for p in L}; E=rng.normal()
        G,ix=green(L,V,W,E)
        B={p for p in L if abs(p[0]-x0[0])<=l}; Bp={p for p in L if abs(p[0]-x0[0])<=l+1}
        GB,iB=green(B,V,W,E); GR,iR=green(L-Bp,V,W,E)
        b1=[(u,up) for u in B for up in nb(u,W) if up in L and up not in B]
        b2=[(v,vp) for v in Bp for vp in nb(v,W) if vp in L and vp not in Bp]
        assert all(v not in B for v,_ in b2) and all(up in Bp for _,up in b1)
        mu=max(mu,len(b1)); mv=max(mv,len(b2))
        s=sum(GB[iB[x0],iB[u]]*G[ix[up],ix[v]]*GR[iR[vp],iR[y]] for u,up in b1 for v,vp in b2)
        g=G[ix[x0],ix[y]]; err=max(err,abs(s-g)/max(abs(g),1e-9))
    return mu,2*W,mv,2*W,err
for l,W in ((1,3),(2,3),(2,4),(3,5)): print("slabs l=%d W=%d: #(u,u')=%d (bound %d), #(v,v')=%d (bound %d), rel.err %.2g"%((l,W)+test_slab(l,W)))

# lazy walk: E #{k : R_k = m} = 2m, exact rational arithmetic (state = (m, position in the interval), start 1 point)
from fractions import Fraction as Fr
def visits(m):
    # expected number of k with R_k=m = expected exit time of the lazy walk from {1..m} started at an end point
    import sympy as sp
    n=m
    A=sp.zeros(n,n); b=sp.ones(n,1)
    for i in range(n):
        A[i,i]=sp.Rational(1,2)
        if i>0: A[i,i-1]=-sp.Rational(1,4)
        if i<n-1: A[i,i+1]=-sp.Rational(1,4)
    t=A.LUsolve(b)
    return t[0],t[n-1]
print("exit times of the lazy walk (start at the end points), m=1..8:",[visits(m) for m in range(1,9)])
