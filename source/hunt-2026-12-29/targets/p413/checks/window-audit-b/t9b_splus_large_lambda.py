# Theorem 17, "Spectrum beyond the threshold": for lambda -> infinity the full operator has eigenvalues with lambda(E-f(0)) -> s_+ (top of the spectrum of K_x),
# and their number near s_+ grows with the length of the box.  Full operator on the strip |n-m|<=3, f=b*lambda*delta_0, theta_2=theta_1+1/2.  Evidence only.
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
om=np.sqrt(2)-1; sn=np.sin(np.pi*om)**2
def top(b,L=6000,x0=0.1234):
    x=x0+np.arange(L)*om; w=-2*np.sin(np.pi*om)*np.sin(2*np.pi*x+np.pi*om); P=(b*b-w*w)/(2*abs(b))
    return eigvalsh_tridiagonal(2/P,-1/np.sqrt(P[1:]*P[:-1]))[-1]
def full(b,lam,L,W=3,t=0.1234):
    idx={}
    for n in range(L):
        for m in range(max(0,n-W),min(L,n+W+1)): idx[(n,m)]=len(idx)
    v=lambda y: np.cos(2*np.pi*y); R=[];C=[];X=[]
    for (n,m),i in idx.items():
        R.append(i);C.append(i);X.append(lam*(v(t+n*om)-v(t+m*om)))        # the constant b*lam is subtracted
        if n!=m: X[-1]-=b*lam
        for dn,dm,c in ((1,0,1.),(0,1,-1.)):
            q=(n+dn,m+dm)
            if q in idx: j=idx[q]; R+=[i,j]; C+=[j,i]; X+=[c,c]
    return coo_matrix((X,(R,C)),shape=(len(idx),)*2).tocsc()
for b in (2.02,2.1,3.0):
    hi=top(b); print("b=%g  s_+=%.4f  mu(s_+)=%.3f"%(b,hi,hi*sn/(2*b)))
    for lam in (20.,60.,200.,600.,2000.,10000.):
        ev=eigsh(full(b,lam,600),k=6,sigma=hi/lam,which='LM',return_eigenvectors=False); s=np.sort(lam*ev)
        print("   lam=%6g  lam(E-f(0)) nearest to s_+: %.3f ; g0*lam=%.2f"%(lam,s[np.argmin(abs(s-hi))],(b-2*np.sqrt(sn))*lam))
    for L in (300,600,1200):
        lam=10000.; ev=eigsh(full(b,lam,L),k=60,sigma=hi/lam,which='LM',return_eigenvectors=False); s=lam*ev
        print("   lam=10000 L=%5d: number of eigenvalues with |lam(E-f(0))-s_+|<0.1: %d"%(L,(abs(s-hi)<0.1).sum()))
