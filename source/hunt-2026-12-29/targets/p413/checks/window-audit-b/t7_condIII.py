# Condition (III): f(k-1)=f(k)=f(k+1) (second difference 0): the states with |E-f(0)| >= eps/lam should be localized for large lam, for small eps.
# Also a small second difference q = f''/lam.  Strip |n-m|<=4, eta=0.  Evidence only.
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def run(lam,fj,om,L=1000,W=4,t=0.1234,nev=700):
    idx={}
    for n in range(L):
        for m in range(max(0,n-W),min(L,n+W+1)): idx[(n,m)]=len(idx)
    D=len(idx); v=lambda y: np.cos(2*np.pi*y); R=[];C=[];X=[]
    for (n,m),i in idx.items():
        R.append(i);C.append(i);X.append(lam*(v(t+n*om)-v(t+m*om)+fj.get(n-m,0.)))
        for dn,dm,c in ((1,0,1.),(0,1,-1.)):
            q=(n+dn,m+dm)
            if q in idx: j=idx[q]; R+=[i,j]; C+=[j,i]; X+=[c,c]
    H=coo_matrix((X,(R,C)),shape=(D,D)).tocsc()
    ev,U=eigsh(H,k=nev,sigma=fj[0]*lam+1e-7,which='LM')
    diag=np.array([idx[(n,n)] for n in range(L)]); nn=np.array([p[0] for p in idx])
    s=lam*(ev-fj[0]*lam); rows=[]
    for i in range(nev):
        w=U[:,i]**2; pn=np.bincount(nn,weights=w,minlength=L); c=(np.arange(L)*pn).sum()
        if c<0.1*L or c>0.9*L: continue
        rows.append((s[i],1/(pn**2).sum(),w[diag].sum()))
    rows=np.array(rows); print("lam=%g f=%s om=%.4f  states %d, |s| max %.2f"%(lam,fj,om,len(rows),abs(rows[:,0]).max()))
    a=abs(rows[:,0])
    for lo,hi in ((0,1e-3),(1e-3,1e-2),(1e-2,.03),(.03,.1),(.1,.3),(.3,1),(1,3),(3,10),(10,100)):
        q=rows[(a>=lo)&(a<hi)]
        if len(q): print("   |s|=lam|E-f(0)| in [%g,%g): %3d states, PR(n) median %6.1f max %6.1f, weight on the line median %.2f"%(lo,hi,len(q),np.median(q[:,1]),q[:,1].max(),np.median(q[:,2])))
g=(np.sqrt(5)-1)/2
for lam in (10.,20.,40.):
    run(lam,{-1:.8,0:.8,1:.8},g)
run(20.,{-1:.8,0:.8,1:.83},g)
