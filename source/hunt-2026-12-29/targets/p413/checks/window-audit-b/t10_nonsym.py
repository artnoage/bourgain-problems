# Theorem 13(a) for f(k+1) != f(k-1) and for functions d_+ with zeros (no a.c. theorem there): full operator on the strip |n-m|<=W, v=cos, eta=0.
# States with |E-f(0)| > r_om should be localized; r_om=|f''(0)|/(lam^2 sin^2(pi om)). Compared with the exponent of (27.1) at the energy. Evidence only.
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def lyap(fj,om,s,N=20000,x0=0.2):
    x=x0+np.arange(N)*om; v=lambda y: np.cos(2*np.pi*y); w=v(x+om)-v(x)
    dp=w+fj.get(1,0.)-fj[0]; dm=-w+fj.get(-1,0.)-fj[0]; q=fj.get(1,0.)+fj.get(-1,0.)-2*fj[0]; p=dp*dm/q
    a,b=1.0,0.3; tot=0.
    for n in range(N):
        a1=(1+s*p[n])*a+p[n]*b; b1=s*a+b; r=np.hypot(a1,b1); tot+=np.log(r); a,b=a1/r,b1/r
    return tot/N
def run(lam,fj,om,L,W=4,t=0.1234,nev=600):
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
    qq=fj.get(1,0.)+fj.get(-1,0.)-2*fj[0]; s2=np.sin(np.pi*om)**2; r=abs(qq)/(lam*s2)
    ev,U=eigsh(H,k=nev,sigma=fj[0]*lam+1e-7,which='LM')
    nn=np.array([p[0] for p in idx]); rows=[]
    for i in range(nev):
        pn=np.bincount(nn,weights=U[:,i]**2,minlength=L); c=(np.arange(L)*pn).sum()
        if c<0.1*L or c>0.9*L: continue
        rows.append(((ev[i]-fj[0]*lam)/r,1/(pn**2).sum(),lam*(ev[i]-fj[0]*lam)))
    rows=np.array(rows)
    w=2*np.sin(np.pi*om)
    print("lam=%g f/lam=%s L=%d q=%.2f r_om=%.4f; zeros of d_+: %s, of d_-: %s; states %d"%(lam,fj,L,qq,r,abs(fj.get(1,0.)-fj[0])<w,abs(fj.get(-1,0.)-fj[0])<w,len(rows)))
    for lo,hi in ((-4,-2),(-2,-1.05),(-1.05,-.95),(-.95,-.5),(-.5,-.1),(-.1,.1),(.1,.5),(.5,.95),(.95,1.05),(1.05,2),(2,4)):
        q=rows[(rows[:,0]>=lo)&(rows[:,0]<hi)]
        if len(q):
            Ls=[lyap(fj,om,z) for z in q[::max(1,len(q)//3),2]]
            print("   (E-f0)/r in [%5.2f,%5.2f): %3d states, PR median %7.1f max %7.1f; exponent min %.3f max %.3f; log|x| bound at the inner edge %.3f"%(lo,hi,len(q),np.median(q[:,1]),q[:,1].max(),min(Ls),max(Ls),max(0,np.log(min(abs(lo),abs(hi)))) if lo*hi>0 else 0))
om=np.sqrt(2)-1
for lam in (20.,40.):
    for L in (600,1200):
        run(lam,{0:2.6,1:0.3,-1:-0.4},om,L)
        run(lam,{0:0.8,1:0.2,-1:-1.5},om,L)
