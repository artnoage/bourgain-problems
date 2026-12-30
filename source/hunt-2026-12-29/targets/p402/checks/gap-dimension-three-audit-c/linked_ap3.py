# As linked_ap.py, but with words of length 3 as cells, so that T up to about e^{3D} can be used; more samples per window.
import sys, numpy as np
from multiprocessing import Pool
from linked import *
from linked_ap import group_reg
D=float(sys.argv[1]); N=4; per=int(sys.argv[2]); reg=int(sys.argv[3]) if len(sys.argv)>3 else 1
rng=np.random.default_rng(1)
if reg: G,inv,P=group_reg(D,N,rng)
else: G,inv,P=group(D,N,rng)
W,Z=cells(G,inv,P,3); r,c,lg=build(G,inv,W,Z); op=Op(r,c,lg,len(W))
W2,Z2=cells(G,inv,P,2); r2,c2,lg2=build(G,inv,W2,Z2); op2=Op(r2,c2,lg2,len(W2))
d=op2.delta(); h=1e-4; lyap=-(np.log(op2.rad(d+h))-np.log(op2.rad(d-h)))/(2*h); l0=np.log(np.cosh(D))
order=np.argsort(r,kind='stable'); rr,cc,ll=r[order],c[order],lg[order]
import scipy.sparse as sp
def gain(T):
    # power iteration: ||L^n v||, n=24 (norm growth), averaged over the last 16 steps
    M=sp.csr_matrix((np.exp((d+1j*T)*ll),(rr,cc)),shape=(op.N,op.N)); v=np.ones(op.N)+0j; acc=[]
    for i in range(30):
        v=M@v; n=np.abs(v).max(); v/=n; acc.append(np.log(n))
    return T,-np.mean(acc[10:])/lyap
def quality(T):
    q=np.zeros_like(T)
    for x in (np.log(2.),np.log(1+np.sqrt(.5))):
        y=T*x/(2*np.pi); q=np.maximum(q,np.abs(y-np.round(y)))
    return q
if __name__=="__main__":
    print(f"D={D} regular={reg} letters={len(G)} cells={op.N} delta={d:.4f} lyap={lyap:.3f} e^D={np.exp(D):.2e} e^2D={np.exp(2*D):.2e} cellscale~{np.exp(-3*lyap):.1e}")
    with Pool(8) as p:
        jmax=int(np.floor(2*np.log10(np.exp(2.75*lyap)))); edges=[10**(j/2) for j in range(4,jmax+1)]
        for lo,hi in zip(edges[:-1],edges[1:]):
            k0,k1=int(np.ceil(lo*l0/2/np.pi)),int(np.floor(hi*l0/2/np.pi))
            ks=np.unique(np.random.default_rng(7).integers(k0,k1,4_000_000)) if k1-k0>4_000_000 else np.arange(k0,k1+1)
            T=2*np.pi*ks/l0; q=quality(T) if reg else np.random.default_rng(1).uniform(size=len(T)); best=np.argsort(q)[:per]
            res=p.map(gain,T[best],chunksize=20); g=np.array([x[1] for x in res]); m=res[int(np.argmin(g))]
            print(f"T in [{lo:.1e},{hi:.1e}] (T~e^({np.log(np.sqrt(lo*hi))/D:.2f}D)), {len(best)} almost periods: min gain {g.min():.4f} at T={m[0]:.5f}, 1% quantile {np.quantile(g,.01):.4f}, median {np.median(g):.4f}",flush=True)
