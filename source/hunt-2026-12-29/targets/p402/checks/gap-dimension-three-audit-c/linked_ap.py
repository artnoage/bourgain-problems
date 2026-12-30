# Attempt to break Theorem V by almost periodicity.  G1*G2, G_i preserves the great circle K_i, K1,K2 linked, all letters have
# displacement D, the fixed points of the letters are equally spaced (8 per circle).  For g in G1 and z in K2 |g'(z)|=1/cosh d(o,go) does not depend on z.
# If T makes all T*log cosh d(o,go) (g short) close to 2 pi Z, there is no cancellation in the sums over blocks on K1, K2 ("naive model").
# We look for such T below and above e^D and compute the spectral radius of L_{delta+iT}.  Floating point, no proof.
import sys, numpy as np
from multiprocessing import Pool
from linked import *
D=float(sys.argv[1]) if len(sys.argv)>1 else 10.; N=4; seed=1
rng=np.random.default_rng(seed)
def group_reg(D,N,rng):
    G=[];P=[];m=2*N
    for plane in (0,1):
        th=2*np.pi*np.arange(m)/m; perm=rng.permutation(m)
        for k in range(N):
            a,b=th[perm[2*k]],th[perm[2*k+1]]
            g=rot(plane,a)@trans(plane,D)@rot(plane,b+np.pi).T
            G+=[g,np.linalg.inv(g)]
            for t in (a,b):
                v=np.zeros(4); i=0 if plane==0 else 2; v[i],v[i+1]=np.cos(t),np.sin(t); P.append(v)
    return np.array(G),[i^1 for i in range(len(G))],np.array(P)
G,inv,P=group_reg(D,N,rng); W,Z=cells(G,inv,P,2); r,c,lg=build(G,inv,W,Z); op=Op(r,c,lg,len(W))
d=op.delta(); h=1e-4; lyap=-(np.log(op.rad(d+h))-np.log(op.rad(d-h)))/(2*h); l0=np.log(np.cosh(D))
def gain(T): return T,-np.log(op.rad(d+1j*T,1e-5))/lyap
def quality(T):   # distance of the phases T*log(1-cos theta_j) from 2 pi Z
    q=np.zeros_like(T)
    for x in (np.log(2.),np.log(1+np.sqrt(.5))): 
        y=T*x/(2*np.pi); q=np.maximum(q,np.abs(y-np.round(y)))
    return q
if __name__=="__main__":
    print(f"D={D} letters={len(G)} cells={op.N} delta={d:.4f} lyap={lyap:.3f} e^D={np.exp(D):.2e} cellscale~{np.exp(-2*lyap):.1e}")
    with Pool(8) as p:
        edges=[10**(j/2) for j in range(2,18)]
        for lo,hi in zip(edges[:-1],edges[1:]):
            k0,k1=int(np.ceil(lo*l0/2/np.pi)),int(np.floor(hi*l0/2/np.pi))
            if k1-k0>4_000_000: ks=np.unique(np.random.default_rng(7).integers(k0,k1,4_000_000))
            else: ks=np.arange(k0,k1+1)
            T=2*np.pi*ks/l0; q=quality(T); best=np.argsort(q)[:200]
            res=p.map(gain,T[best],chunksize=5); m=min(res,key=lambda x:x[1])
            gen=p.map(gain,np.random.default_rng(3).uniform(lo,hi,200),chunksize=5)
            print(f"T in [{lo:.1e},{hi:.1e}] (T/e^D ~ {np.sqrt(lo*hi)/np.exp(D):.1e}): best almost periods: phase defect {q[best[0]]:.1e}..{q[best[-1]]:.1e}, min gain {m[1]:.4f} at T={m[0]:.4f}, median {np.median([x[1] for x in res]):.4f}; random T: min {min(x[1] for x in gen):.4f}, median {np.median([x[1] for x in gen]):.4f}",flush=True)
