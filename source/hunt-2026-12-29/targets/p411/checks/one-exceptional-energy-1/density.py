"""Integrated form of the density formula of Lemma 4.4 (Auditor 1). Not a proof.
If a.e. e in the spectrum is an eigenvalue for exactly one class of phases with a>0 and one with a<0, then
 E[a^+] = E[a^-] = |Sigma| (Lebesgue measure), E over uniform x and the eigenvector with centre 0.
|Sigma|: for 2 lam cos: 4|lam-1| exactly; in general: union over x of the spectra for p/q = F_{k-1}/F_k.
Window test: for a window I between two gaps: nu(I) (counting) against int_I (1/|a+|+1/|a-|) de (uniform e in the bands)."""
from phases import *
def sample(P,N,mid,M):
    n=np.arange(-N,N+1); off=np.diag(np.ones(2*N),1)+np.diag(np.ones(2*N),-1)
    E=[];A=[]
    for j in range(M):
        x=(j+0.5)/M; H=np.diag(P.v(x+n*om))+off; w,V=np.linalg.eigh(H); c=n[np.argmax(abs(V),axis=0)]
        s=abs(c)<=mid; a=(P.dv(x+n*om)[:,None]*V[:,s]**2).sum(0); E.append(w[s]);A.append(a)
    norm=M*(2*mid+1)
    return np.concatenate(E),np.concatenate(A),norm
def bands(P,p,q,nx=400):
    n=np.arange(q); lo=np.full(q,np.inf); hi=np.full(q,-np.inf)
    for x in np.linspace(0,1/q,nx,endpoint=False):
        for th in (0,np.pi):
            H=np.diag(P.v(x+n*p/q)).astype(float)+np.diag(np.ones(q-1),1)+np.diag(np.ones(q-1),-1)
            H[0,-1]+=np.cos(th);H[-1,0]+=np.cos(th)
            w=np.linalg.eigvalsh(H); lo=np.minimum(lo,w); hi=np.maximum(hi,w)
    return lo,hi
def meas(lo,hi):
    o=np.argsort(lo); lo=lo[o];hi=hi[o]; tot=0;cur=-np.inf
    for a,b in zip(lo,hi):
        tot+=max(0,b-max(a,cur)); cur=max(cur,b)
    return tot
if __name__=="__main__":
    pots=[Pot("AMO 4cos(2pi x)",[(1,4.0,0)]),Pot("AMO 6cos(2pi x)",[(1,6.0,0)]),
      Pot("non-even: 5cos(2pi x)+0.75 sin(4pi x)",[(1,5.0,0),(2,0,0.75)]),
      Pot("non-even: 6cos(2pi x)+0.8 cos(4pi x)+0.9 sin(4pi x)+0.3 sin(6pi x)",[(1,6.0,0),(2,0.8,0.9),(3,0,0.3)]),
      Pot("acceleration two: 6cos(4pi x)+0.5 cos(2pi x+1)",[(2,6.0,0),(1,0.5*np.cos(1),-0.5*np.sin(1))])]
    for P in pots:
        E,A,norm=sample(P,60,30,4001)
        up=A[A>0].sum()/norm; dn=-A[A<0].sum()/norm
        lo,hi=bands(P,89,144)
        print(P.name); print("   mass %.4f  E[a+]=%.4f E[a-]=%.4f   |S(89/144)|=%.4f  sum of band lengths %.4f"%(len(A)/norm,up,dn,meas(lo,hi),(hi-lo).sum()),flush=True)
