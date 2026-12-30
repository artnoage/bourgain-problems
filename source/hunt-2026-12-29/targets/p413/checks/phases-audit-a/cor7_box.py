# Box test of Theorem 6/Corollary 7: phi=1/2+k*om(+eta), random f with |j|<=R; are all box eigenfunctions with |E-f(k)|>=win localized, and are there extended ones near f(k)?
import numpy as np, sys, os
os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
from multiprocessing import Pool
om=(np.sqrt(5)-1)/2; lam=20.
def job(a):
    seed,k,eta,L=a
    rng=np.random.default_rng(seed); R=2
    f={j:float(rng.uniform(-1.5*lam,1.5*lam)) for j in range(-R,R+1)}
    th1=float(rng.uniform()); th2=th1+.5+k*om+eta
    N=2*L+1; n=np.arange(-L,L+1); n1,n2=[x.ravel() for x in np.meshgrid(n,n,indexing='ij')]
    V=lam*np.cos(2*np.pi*(th1+n1*om))+lam*np.cos(2*np.pi*(th2+n2*om))+np.array([f.get(int(x),0.) for x in n1-n2])
    H=np.diag(V); idx=np.arange(N*N).reshape(N,N)
    for (p,q) in ((idx[:-1,:].ravel(),idx[1:,:].ravel()),(idx[:,:-1].ravel(),idx[:,1:].ravel())): H[p,q]=H[q,p]=1.
    E,Q=np.linalg.eigh(H); W=Q**2
    m1=W.T@n1; m2=W.T@n2; sd=np.sqrt(np.maximum(0,W.T@(n1**2+n2**2)-m1**2-m2**2))
    wt=(W*((n1-n2)==k)[:,None]).sum(0)        # weight on the line n1-n2=k
    fk=f.get(k,0.); s=abs(np.sin(np.pi*om))**2; thr=2*abs(fk-(f.get(k+1,0.)+f.get(k-1,0.))/2)/(lam**2*s)   # strip formula of Remark (3) with f(k+-1)!=0
    out=np.abs(E-fk)>=thr
    big=np.where(sd>6)[0]
    return a,fk,thr,sd[out].max(),E[out][sd[out].argmax()]-fk,[(round(E[i]-fk,4),round(sd[i],1),round(wt[i],2)) for i in big[np.argsort(-sd[big])][:4]],len(big),(round(np.abs(E[big]-fk).max(),4),round(wt[big].min(),3)) if len(big) else None
if __name__=="__main__":
    L=[(s,k,eta,26) for s,k,eta in ((1,0,0.),(2,0,0.),(3,1,0.),(4,2,0.),(5,-2,0.),(6,0,2.5e-3*2),(7,1,2.5e-3*2),(8,0,1e-4))]
    with Pool(4) as p:
        for r in p.imap(job,L):
            a,fk,thr,mx,de,big,nb,f=r
            print('seed,k,eta,L=%s f(k)=%.2f thr=%.3f: max sd outside the window %.2f (at E-f(k)=%.3f); number with sd>6: %d; max |E-f(k)| and min weight on n1-n2=k among them: %s'%(a,fk,thr,mx,de,nb,f))
