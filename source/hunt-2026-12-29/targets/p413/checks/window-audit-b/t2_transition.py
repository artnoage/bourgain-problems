# Direct test of the position of the transition: full operator on the strip |n-m|<=W, 0<=n<L (Dirichlet), v=cos, f=u*lam*delta_0,
# golden mean. The eigenvectors with energies in f(0)+[-0.3,1.1*s_max]/lam: participation ratio on the line and decay.
import numpy as np, sys
from scipy.sparse import lil_matrix, csc_matrix, coo_matrix
from scipy.sparse.linalg import eigsh
def build(L,W,lam,u,om,t,eta=0.0):
    v=lambda x: np.cos(2*np.pi*x)
    rows=[];cols=[];vals=[]
    ind=lambda n,m: n*(2*W+1)+(m-n+W)
    for n in range(L):
        for d in range(-W,W+1):
            m=n+d; i=ind(n,m)
            rows.append(i);cols.append(i);vals.append(lam*(v(t+n*om)+v(t+0.5+eta+m*om))+(u*lam if d==0 else 0))
            for (dn,dm) in ((1,0),(0,1)):
                n2,m2=n+dn,m+dm
                if n2<L and abs(n2-m2)<=W:
                    j=ind(n2,m2); rows+= [i,j]; cols+=[j,i]; vals+=[1.,1.]
    D=L*(2*W+1)
    return csc_matrix(coo_matrix((vals,(rows,cols)),shape=(D,D)))
def run(L,W,lam,u,om,t):
    H=build(L,W,lam,u,om,t)
    s2=np.sin(np.pi*om)**2
    r=2*u/(lam*s2); kap=u*u/s2
    print("L=%d W=%d lam=%g u=%g  r_omega=%.5f  varkappa=%.4f  2/(varkappa-4)=%.3f  s_max(|mu|)>=%.3f"%(L,W,lam,u,r,kap,2/(kap-4),2/(kap-4)))
    mus=[];prs=[];dec=[]
    # collect all eigenpairs in the window by several shifts
    lo=u*lam-0.3*r; hi=u*lam+2.6*r
    got={}
    grid=np.linspace(lo,hi,60)
    for sig in grid:
        w,X=eigsh(H,k=60,sigma=sig,which='LM')
        for a,b in zip(w,X.T):
            if lo<=a<=hi:
                key=round(a,10)
                if key not in got: got[key]=b
    es=np.array(sorted(got)); 
    out=[]
    for e in es:
        x=got[e]
        P=(x.reshape(L,2*W+1)**2).sum(axis=1)       # weight at given n (all m)
        pr=1/np.sum(P**2)/L
        c=np.sum(P*np.arange(L)); 
        # localization length by regression of log P against distance from the maximum
        n0=int(np.argmax(P)); dist=np.abs(np.arange(L)-n0); 
        sel=(P>1e-26)&(dist>5)&(dist<200)
        A=np.vstack([dist[sel],np.ones(sel.sum())]).T
        slope=np.linalg.lstsq(A,0.5*np.log(P[sel]),rcond=None)[0][0]
        out.append(((e-u*lam)/r,pr,-slope))
    return np.array(out)
om=(np.sqrt(5)-1)/2
for (L,W,lam,u) in ((900,3,20.,2.1),(900,3,60.,2.1)):
    o=run(L,W,lam,u,om,0.1234)
    print("  number of eigenvalues found in the window:",len(o))
    bins=[-0.3,0,0.2,0.4,0.6,0.8,0.9,0.95,1.0,1.05,1.1,1.2,1.4,1.6,1.8,2.0,2.2,2.6]
    print("  mu-range        number  median PR/L   min PR/L  max PR/L   median decay  log(mu) range")
    for a,b in zip(bins[:-1],bins[1:]):
        q=o[(o[:,0]>=a)&(o[:,0]<b)]
        if len(q): print("  [%5.2f,%5.2f)   %4d   %9.4f   %9.4f  %9.4f   %8.4f     %s"%(a,b,len(q),np.median(q[:,1]),q[:,1].min(),q[:,1].max(),np.median(q[:,2]),("%.3f..%.3f"%(np.log(a),np.log(b)) if a>0 else "-")))
    np.save("t2_%d_%g_%g.npy"%(L,lam,u),o)
