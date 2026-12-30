"""Toy version of 6.3-6.6 (moderate numbers instead of the asymptotic scales), to test the interface with Lemma 5.2:
zeros of g = det T^ in |u|<rho are real, and (5.1) holds with defect <= 2r, r = dim F_1.  Double precision."""
import numpy as np, itertools
from scipy.linalg import eigh_tridiagonal, eig as geig
om=(np.sqrt(5)-1)/2; dist=lambda x:abs(x-np.round(x))
def modes(x,lam,L,A,c0=0):
    n=np.arange(-L,L+1); w,v=eigh_tridiagonal(2*lam*np.cos(2*np.pi*(x+n*om)),np.ones(2*L))
    ids=(np.arange(len(w))+.5)/len(w); com=(n[:,None]*v**2).sum(0); out={}
    for a in range(c0-A,c0+A+1):
        c=np.where(abs(ids-(1-2*dist(x+a*om)))<8/len(w))[0]
        out[a]=(w[c[np.argmin(abs(com[c]-a))]],v[:,c[np.argmin(abs(com[c]-a))]])
    return n,out
def run(lam,phi,p,A,K0,eps,E,eta,rho,seed):
    L=120; ts=((0.5-phi-p*om)/2)%1; ce=p//2
    n,P=modes(ts,lam,L,A,ce); n,Q=modes((phi+ts)%1,lam,L,A,p-ce)
    al=sorted(P); cl=sorted(Q); idx=[(a,c) for a in al for c in cl]
    X=np.array([P[a][1] for a in al]); Y=np.array([Q[c][1] for c in cl])
    e=np.array([P[a][0]+Q[c][0] for a,c in idx]); e[[i for i,(a,c) in enumerate(idx) if a+c==p]]=0
    rng=np.random.default_rng(seed); amp=rng.uniform(-1,1,2*L+1); amp2=rng.uniform(-1,1,4*L+1)
    N1,N2=np.meshgrid(n,n,indexing='ij'); d=N1-N2; R=2*A
    W=eps*np.exp(-abs(d))*np.where((abs(d)<=R)&(abs(N1+N2-p)<=R),1,0)*(amp[(d+0)%(2*L+1)])*(1+.5*amp2[(N1+N2)%(4*L+1)])
    MW=np.einsum('ai,bi,ij,cj,dj->acbd',X,X,W,Y,Y,optimize=True).reshape(len(idx),len(idx)); MW=(MW+MW.T)/2
    c=lambda t:2*lam*np.cos(2*np.pi*(t+n*om))
    Ia,Ic=np.eye(len(al)),np.eye(len(cl))
    def V(s):
        return np.kron((X*(c(ts+s/2)-c(ts)))@X.T,Ic)+np.kron(Ia,(Y*(c(phi+ts+s/2)-c(phi+ts)))@Y.T)
    T=lambda u: np.diag(e-E)+MW+V(np.arcsin(np.pi*u+0j)/np.pi)
    far=[i for i,(a,c) in enumerate(idx) if a+c==p and abs(a-p/2)>K0]; core=[i for i in range(len(idx)) if i not in far]
    w,v=np.linalg.eigh((np.diag(e)+MW)[np.ix_(core,core)])
    keep=abs(w)>eta; r=int((~keep).sum())
    B=np.zeros((len(idx),len(far)+int(keep.sum())))
    for j,i in enumerate(far): B[i,j]=1
    B[np.ix_(core,range(len(far),B.shape[1]))]=v[:,keep]
    Th=lambda u:B.T@T(u)@B
    def zeros(M):
        h=1e-4; M0=M(0); M1=(M(h)-M(-h))/(2*h); M2=(M(h)+M(-h)-2*M0)/(2*h*h); m=len(M0)
        A1=np.block([[np.zeros((m,m)),np.eye(m)],[-M0,-M1]]); B1=np.block([[np.eye(m),np.zeros((m,m))],[np.zeros((m,m)),M2]])
        z=geig(A1,B1,right=False); z=z[np.isfinite(z)]; z=z[abs(z)<1.3*rho]; out=[]
        for u in z:
            for _ in range(6):
                h2=max(1e-7,1e-4*abs(u)); u=u-1/np.trace(np.linalg.solve(M(u),(M(u+h2)-M(u-h2))/(2*h2)))
            out.append(u)
        out=np.array(out); return out[abs(out)<rho]
    def wind(M):
        th=2*np.pi*np.arange(1441)/1440; ph=np.array([np.linalg.slogdet(M(rho*np.exp(1j*t)))[0] for t in th]); return int(round(np.angle(ph[1:]/ph[:-1]).sum()/2/np.pi))
    zg=zeros(Th); zf=zeros(T)
    im=abs(zg.imag).max() if len(zg) else 0
    rg=np.sort(zg.real); us=abs(rg).max()*(1+1e-9); rf=np.sort(zf[abs(zf.imag)<1e-10*np.maximum(1e-6,abs(zf))].real); rf=rf[abs(rf)<=us]
    worst=0
    for i in range(len(rg)):
        for j in range(i,len(rg)): worst=max(worst,(j-i+1)-int(((rf>=rg[i])&(rf<=rg[j])).sum()))
    q=np.linalg.norm(MW[:,far],2)
    print("lam %.1f phi %.3f p %d | dim %d r %d q %.1e E %.0e | zeros of g: %d (winding %d), max|Im| %.1e, u_*=%.1e | zeros of f: %d (winding %d), real in [-u_*,u_*]: %d | defect in (5.1): %d <= 2r=%d"%(lam,phi,p,len(idx),r,q,E,len(zg),wind(Th),im,us,len(zf),wind(T),len(rf),worst,2*r),flush=True)
JOBS=[(3.0,0.0,0,8,3,1e-4,1e-6,1e-2,2e-3,1),(3.0,0.0,0,8,3,1e-4,-1e-6,1e-2,2e-3,2),(3.0,0.137,1,8,3,1e-3,1e-5,1e-2,2e-3,3),
      (4.0,0.2,0,9,2,1e-3,3e-6,1e-2,2e-3,4),(2.0,0.0,0,8,4,1e-3,1e-5,1e-2,1e-3,5),(3.0,0.0,0,8,3,1e-2,1e-5,2e-2,2e-3,6)]
if __name__=="__main__":
    import multiprocessing as mp
    with mp.Pool(6) as pool: pool.starmap(run,JOBS,chunksize=1)
    print("finished")
