# eta != 0: Theorem 13(b) (localization at all energies near f(0) for |eta| > r_om/(pi lam)) and Theorem 16 for small eta, full operator on the strip |n-m|<=3.
# Compared: decay rate / participation ratio of the eigenvectors of H' with |E-f(0)| <= 3 r_om, and the exponent L_om(s,eta') of the cocycle (27.1).
import numpy as np, sys
from scipy.sparse import diags, csc_matrix, coo_matrix
from scipy.sparse.linalg import eigsh
om=np.sqrt(2)-1
def lyap(lam,u,s,etap,N=20000,x0=0.2):
    x=x0+np.arange(N)*om; v=lambda y: np.cos(2*np.pi*y); w=v(x+om)-v(x); q=-2*u; p=(u*u-w*w)/q; sl=s-etap*2*np.pi*np.sin(2*np.pi*x)
    a,b=1.0,0.3; tot=0
    for n in range(N):
        a1=(1+sl[n]*p[n])*a+p[n]*b; b1=sl[n]*a+b; r=np.hypot(a1,b1); tot+=np.log(r); a,b=a1/r,b1/r
    return tot/N
def run(lam,u,etafac,L=1200,W=3,t=0.1234):
    r=2*u/(lam*np.sin(np.pi*om)**2); eta=etafac*r/(np.pi*lam)
    idx={}; 
    for n in range(L):
        for m in range(max(0,n-W),min(L,n+W+1)): idx[(n,m)]=len(idx)
    D=len(idx); v=lambda y: np.cos(2*np.pi*y)
    R=[];C=[];X=[]
    for (n,m),i in idx.items():
        R.append(i);C.append(i);X.append(lam*(v(t+n*om)-v(t+m*om+eta))+(u*lam if n==m else 0))
        for dn,dm,c in ((1,0,1.),(0,1,-1.)):
            q=(n+dn,m+dm)
            if q in idx: j=idx[q]; R+= [i,j]; C+=[j,i]; X+=[c,c]
    H=coo_matrix((X,(R,C)),shape=(D,D)).tocsc()
    ev,U=eigsh(H,k=min(500,L//2),sigma=u*lam-0.4*r,which='LM')
    diag=np.array([idx[(n,n)] for n in range(L)])
    res=[]
    for i in range(len(ev)):
        a=U[diag,i]**2; tot=a.sum()
        if tot<0.3: continue
        a=a/tot; c=(np.arange(L)*a).sum()
        if c<0.1*L or c>0.9*L: continue
        res.append(((ev[i]-u*lam)/r,1/(a**2).sum()))
    res=np.array(res); lamr=lam*r
    print("lam=%g u=%g eta/(r_om/(pi lam))=%.2f, eta*lam^2=%.3f, r_om=%.4f, #states %d"%(lam,u,etafac,eta*lam**2,r,len(res)))
    for lo,hi in ((-2,-1),(-1,-.5),(-.5,-.2),(-.2,.0),(0,.2),(.2,.5),(.5,1.),(1.,2.)):
        q=res[(res[:,0]>=lo)&(res[:,0]<hi)]
        if len(q)==0: continue
        Ls=[lyap(lam,u,z*lamr,eta*lam**2) for z in q[:: max(1,len(q)//4),0]]
        print("   (E-f)/r_om in [%.1f,%.1f): %3d states, PR median %.1f max %.1f ; exponent of (27.1) min %.3f max %.3f"%(lo,hi,len(q),np.median(q[:,1]),q[:,1].max(),min(Ls),max(Ls)))
for fac in (1.2,0.3,0.05,0.01):
    run(20.,2.1,fac)
