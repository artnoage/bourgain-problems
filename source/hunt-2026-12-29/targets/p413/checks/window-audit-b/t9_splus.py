# Lemma 27.11(iii): top of the spectrum of K_x, |mu(s_+)| >= 2/(kappa-4); and the full operator has spectrum near f(0)+s_+/lam (Theorem 17(b)).
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
om=np.sqrt(2)-1
def top(b,L=6000,x0=0.1234):
    x=x0+np.arange(L)*om; w=-2*np.sin(np.pi*om)*np.sin(2*np.pi*x+np.pi*om); P=(b*b-w*w)/(2*abs(b))
    ev=eigvalsh_tridiagonal(2/P,-1/np.sqrt(P[1:]*P[:-1])); return ev[0],ev[-1]
sn=np.sin(np.pi*om)**2
for b in (2.02,2.1,3.0):
    lo,hi=top(b); kap=b*b/sn; mu=hi*sn/(2*b)
    print("b=%g kappa=%.4f: spec K_x from %.2e to s_+=%.4f; mu(s_+)=%.4f >= 2/(kappa-4)=%.4f : %s"%(b,kap,lo,hi,mu,2/(kap-4),mu>=2/(kap-4)-1e-3))
    lam=20.; L=600; W=3; t=0.1234; idx={}
    for n in range(L):
        for m in range(max(0,n-W),min(L,n+W+1)): idx[(n,m)]=len(idx)
    v=lambda y: np.cos(2*np.pi*y); R=[];C=[];X=[]
    for (n,m),i in idx.items():
        R.append(i);C.append(i);X.append(lam*(v(t+n*om)-v(t+m*om))+(b*lam if n==m else 0))
        for dn,dm,c in ((1,0,1.),(0,1,-1.)):
            q=(n+dn,m+dm)
            if q in idx: j=idx[q]; R+=[i,j]; C+=[j,i]; X+=[c,c]
    H=coo_matrix((X,(R,C)),shape=(len(idx),)*2).tocsc()
    for lam_target in (hi,):
        ev,U=eigsh(H,k=6,sigma=b*lam+hi/lam,which='LM')
        print("     lam=20, full operator: lam(E-f(0)) of the 6 eigenvalues nearest to f(0)+s_+/lam:",np.round(np.sort(lam*(ev-b*lam)),3),"  r_om*lam=%.3f, |E-f(0)|/r_om:"%(2*b/sn),np.round(np.sort(lam*(ev-b*lam))/(2*b/sn),2))
