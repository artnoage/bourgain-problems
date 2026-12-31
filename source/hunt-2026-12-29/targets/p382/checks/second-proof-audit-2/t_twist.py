# growth rate of L_{delta+ib}^m twisted by l^2_0(primitive vectors mod q) with/without sign cocycle; q not square-free included
import numpy as np, sys, time
from math import gcd
from ps import G,I,bar,J,mob,delta
from t_spec_fn import setup
n=12; nodes,P=setup(n)
Gi=[np.rint(g).astype(int) for g in G]
rng=np.random.default_rng(3)
def vecs(q):
    p=[r for r in range(2,q+1) if q%r==0 and all(r%s for s in range(2,r))]
    V=np.array([(x,y) for x in range(q) for y in range(q) if all(x%r or y%r for r in p)])
    idx=-np.ones((q,q),int); idx[V[:,0],V[:,1]]=np.arange(len(V)); return V,idx
def rate(q,b,theta,m1=24,m2=60):
    V,idx=vecs(q); N=len(V)
    perm=[idx[(g[0,0]*V[:,0]+g[0,1]*V[:,1])%q,(g[1,0]*V[:,0]+g[1,1]*V[:,1])%q] for g in Gi]
    H=rng.normal(size=(4,n,N))+1j*rng.normal(size=(4,n,N)); H=H-H.mean(2,keepdims=True)
    # start from functions constant in x (smooth)
    H[:]=H[:,:1,:]
    neg=idx[(-V[:,0])%q,(-V[:,1])%q]
    H=(H+(-1)**theta*H[:,:,neg])/2          # parity: rho(-e)=(-1)^theta
    lg=[]; s=delta+1j*b
    W={(i,j):((J(G[i],nodes[j])**s)*np.sign(G[i][1,0]*nodes[j]+G[i][1,1])**theta)[:,None]*P[i,j] for j in range(4) for i in range(4) if i!=bar(j)}
    tot=0.
    for m in range(1,m2+1):
        K=np.zeros_like(H)
        for (i,j),Mx in W.items(): K[j]+=Mx@H[i][:,perm[i]]
        a=np.sqrt((np.abs(K)**2).mean()); tot+=np.log(a); H=K/a; lg.append(tot)
    return np.exp((lg[m2-1]-lg[m1-1])/(m2-m1)),N
for q in [int(x) for x in sys.argv[1].split(',')]:
    for th in (0,1):
        out=[]
        for b in (0.,0.7,1.3,2.3,3.7):
            t0=time.time(); r,N=rate(q,b,th); out.append(round(float(r),4))
        print("q",q,"dim",N,"theta",th,"rates for b=0,.7,1.3,2.3,3.7:",out,flush=True)
