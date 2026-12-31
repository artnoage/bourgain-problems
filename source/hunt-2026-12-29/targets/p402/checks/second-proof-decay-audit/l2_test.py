"""Monte Carlo test of (2.2): ||F||_2^2 <= C[tau^delta + log(2/tau)/(T tau)] for a classical Schottky group with delta>1
(4x4 grid, spacing 1, radius .49, involution pairing neighbours, theta=1) and of the pole count in Lemma 1.3."""
import numpy as np, math, time
from scipy.spatial import cKDTree
from schottky_lib import gens, words, delta
rng=np.random.default_rng(1)
M=4; rad=0.49
P=[complex(i-1.5,j-1.5) for i in range(M) for j in range(M)]; k=len(P); r=[rad]*k; bar=[i^1 for i in range(k)]; th=[1]*k
G=gens(P,r,th,bar)
lev=words(G,bar,4); D=[delta(lev,i) for i in (0,1,2)]; dl=D[-1]+(D[-1]-D[-2]); print("delta estimates",D,"used",round(dl,3)); dl=round(dl,3)
R=max(abs(p)+rad for p in P)
def net(tau):
    """words with s_w<=tau (first time) ; points x=gamma_w(y), y in Lambda ; thin out to a tau-separated net"""
    out=[]; stack=[(G[a],a) for a in range(k)]
    while stack:
        A,a=stack.pop(); s=1/abs(A[1,0])**2
        if s<=tau: out.append((A,a)); continue
        for b in range(k):
            if b!=bar[a]: stack.append((A@G[b],b))
    # base points: fixed limit points, one in each disc
    fix=[]
    for b in range(k):
        T=G[b]; c=(b+3)%k if (b+3)%k!=bar[b] else (b+5)%k; W=T@G[c]
        z=0.1+0.2j
        for _ in range(60): z=(W[0,0]*z+W[0,1])/(W[1,0]*z+W[1,1])
        fix.append(z)
    pts=[]; els=[]
    for A,a in out:
        for b in range(k):
            if b!=bar[a]: pts.append((A[0,0]*fix[b]+A[0,1])/(A[1,0]*fix[b]+A[1,1])); els.append(A)
    pts=np.array(pts); els=np.array(els)
    keep=[]; tree=cKDTree(np.c_[pts.real,pts.imag]); alive=np.ones(len(pts),bool)
    for i in range(len(pts)):
        if alive[i]:
            keep.append(i); nb=tree.query_ball_point([pts[i].real,pts[i].imag],tau*0.999999); alive[nb]=False
    return pts[keep],els[keep]
def F2(tau,Ts,phi,ns=1500):
    X,E=net(tau); a,b,c,d=E[:,0,0],E[:,0,1],E[:,1,0],E[:,1,1]
    w=-d/c
    # pole count (Lemma 1.3)
    tr=cKDTree(np.c_[w.real,w.imag]); mx=max(max(len(q) for q in tr.query_ball_point(np.c_[w.real,w.imag],rr))/(rr/tau)**dl for rr in (tau,4*tau,16*tau,64*tau) )
    tx=cKDTree(np.c_[X.real,X.imag])
    z=(R+1)*np.sqrt(rng.uniform(size=ns))*np.exp(2j*np.pi*rng.uniform(size=ns)); area=math.pi*(R+1)**2
    acc=np.zeros(len(Ts)); tri=0
    for zz in z:
        q=c*zz+d; y=(a*zz+b)/q; der=1/np.abs(q)**2
        near=np.abs(y-X)<2*tau
        yy=y[near]
        if len(yy)==0: continue
        psi=np.clip(2-np.abs(yy-X[near])/tau,0,1)
        nb=tx.query_ball_point(np.c_[yy.real,yy.imag],2*tau)
        Psi=np.array([np.clip(2-np.abs(v-X[n])/tau,0,1).sum() for v,n in zip(yy,nb)])
        am=psi/np.maximum(1,Psi)*der[near]**dl
        tri+=am.sum()**2
        for i,T in enumerate(Ts): acc[i]+=abs(np.sum(np.exp(1j*T*phi(yy))*am))**2
    return len(X),mx,acc*area/ns,tri*area/ns
lin=lambda v: v.imag
quad=lambda v: v.real+0.15*(v.real**2-v.imag*v.real)
for tau in (0.1,0.05,0.025,0.0125):
    t0=time.time(); Ts=[tau**-1*2,tau**-1*8,tau**-1*32,tau**(-1-dl),4*tau**(-1-dl)]
    for name,phi in (("Im z",lin),("quadratic",quad)):
        n,mx,v,tri=F2(tau,Ts,phi,ns=700)
        print("tau=%.4f #X=%d #X*tau^d=%.1f polecount/(r/tau)^d<=%.1f phase %-9s"%(tau,n,n*tau**dl,mx,name)," no-cancellation:%.2f"%tri," ||F||^2/(tau^d+1/(T tau)):",["%.2f"%(vv/(tau**dl+1/(T*tau))) for vv,T in zip(v,Ts)]," %.0fs"%(time.time()-t0),flush=True)
