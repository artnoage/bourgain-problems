# Test of Lemma 27.9 and Lemma 27.10 (exact cocycle) for finite lambda, v = cos(2 pi x), f = u*lambda*delta_0, k = 0.
# Everything is computed from the full 2D operator H' = Delta' + V_t on a strip |n-m|<=W, long in n.
import numpy as np, sys
from scipy.sparse import lil_matrix, csc_matrix, identity
from scipy.sparse.linalg import splu
def run(lam,u,om,s,eta,t,N=40,W=7,Jmax=12,verbose=True):
    v=lambda x: np.cos(2*np.pi*x)
    sites=[(n,m) for n in range(-N-W,N+W+1) for m in range(-N-W,N+W+1) if abs(n-m)<=W]
    idx={p:i for i,p in enumerate(sites)}
    D=len(sites)
    f=lambda j: (u*lam if j==0 else 0.0)
    V=lambda n,m: lam*(v(t+n*om)-v(t+m*om+eta))+f(n-m)
    H=lil_matrix((D,D))
    for (n,m),i in idx.items():
        H[i,i]=V(n,m)
        for (dn,dm,c) in ((1,0,1.),(-1,0,1.),(0,1,-1.),(0,-1,-1.)):
            q=(n+dn,m+dm)
            if q in idx: H[i,idx[q]]=c
    H=csc_matrix(H)
    off=[i for i,p in enumerate(sites) if p[0]!=p[1]]
    pos={i:j for j,i in enumerate(off)}
    G=H[off,:][:,off]
    E=f(0)+s/lam
    lu=splu((E*identity(len(off),format='csc')-G).tocsc())
    rng=range(-N,N)             # index n of the bonds (n,n+1),(n+1,n)
    iota=np.zeros((len(off),len(rng)))
    for c,n in enumerate(rng):
        iota[pos[idx[(n,n+1)]],c]=1; iota[pos[idx[(n+1,n)]],c]=-1
    R=lu.solve(iota)
    M=lam*iota.T@R
    Nn=-np.linalg.inv(M)
    x=np.array([t+n*om for n in rng])
    b=u
    w=v(x+om)-v(x)
    p=-(b*b-w*w)/(2*b)
    slam=lambda xx: s+lam**2*(v(xx+eta)-v(xx))
    print("lambda=%g u=%g s=%g eta=%g"%(lam,u,s,eta))
    mid=np.arange(15,len(rng)-15)
    print("  sup|N_0-p|*lam^2 = %.3g   sup|N_1|*lam^2=%.3g  sup|N_2|*lam^4=%.3g sup|N_3|*lam^6=%.3g  asym=%.1e"%(
        np.abs(np.diag(Nn)-p)[mid].max()*lam**2, np.abs(np.diag(Nn,1))[mid].max()*lam**2,
        np.abs(np.diag(Nn,2))[mid].max()*lam**4, np.abs(np.diag(Nn,3))[mid].max()*lam**6, np.abs(Nn-Nn.T).max()))
    # fixed point iteration for (u_n,w_n) = sum_j N_{n,n+j} row_j(x_n)
    K=len(rng); uu=p.copy(); ww=np.zeros(K)
    J=Jmax
    def Xmat(i): 
        return np.array([[1,slam(x[i]+om)],[0,1]])@np.array([[1,0],[uu[i],1+ww[i]]])
    for it in range(60):
        X=[Xmat(i) for i in range(K)]; Xi=[np.linalg.inv(A) for A in X]
        nu=np.zeros(K); nw=np.zeros(K)
        for i in range(K):
            r=np.array([1.,0.]); 
            acc=Nn[i,i]*r
            P=np.eye(2)
            for j in range(1,J+1):
                if i+j-1>=K-0 or i+j>=K: break
                P=X[i+j-1]@P; acc=acc+Nn[i,i+j]*P[0]
            P=np.eye(2)
            for j in range(1,J+1):
                if i-j<0: break
                P=Xi[i-j]@P; acc=acc+Nn[i,i-j]*P[0]
            nu[i],nw[i]=acc
        d=max(np.abs(nu-uu)[mid].max(),np.abs(nw-ww)[mid].max())
        uu,ww=nu,nw
        if d<1e-15: break
    X=[Xmat(i) for i in range(K)]; Xi=[np.linalg.inv(A) for A in X]
    print("  iterations %d, last change %.1e; sup|u-p|*lam^2=%.3g sup|w|*lam^2=%.3g"%(it,d,np.abs(uu-p)[mid].max()*lam**2,np.abs(ww)[mid].max()*lam**2))
    # sigma(x_n) = sum_{i>=0>m} N_{n+i,n+m} det(row_i;row_m)
    sig=np.zeros(K)
    for n in range(12,K-12):
        rows={0:np.array([1.,0.])}; P=np.eye(2)
        for j in range(1,11):
            P=X[n+j-1]@P; rows[j]=P[0]
        P=np.eye(2)
        for j in range(1,11):
            P=Xi[n-j]@P; rows[-j]=P[0]
        sig[n]=sum(Nn[n+i,n+m]*(rows[i][0]*rows[m][1]-rows[i][1]*rows[m][0]) for i in range(0,11) for m in range(-10,0))
    det=np.array([np.linalg.det(A) for A in X])
    mm=np.arange(16,K-17)
    print("  sup|sigma|*lam^2=%.3g   sup|det X -1|*lam^2=%.3g   residual of (1+sig(x+om))detX=1+sig(x): %.1e"%(
        np.abs(sig[mm]).max()*lam**2,np.abs(det[mm]-1).max()*lam**2,np.abs((1+sig[mm+1])*det[mm]-(1+sig[mm])).max()))
    # Lemma 27.9: take a solution of the cocycle; build A on Z^2, check H'A=EA in the middle
    Y=[None]*K; Y[K//2]=np.array([1.0,0.3])
    for i in range(K//2,K-1): Y[i+1]=X[i]@Y[i]
    for i in range(K//2,0,-1): Y[i-1]=Xi[i-1]@Y[i]
    Jn=np.array([y[0] for y in Y]); an=np.array([y[1] for y in Y])
    grad=an[1:]-an[:-1]
    Rf=R[:,:K-1]@grad
    A=np.zeros(D)
    for j,i in enumerate(off): A[i]=Rf[j]
    for c,n in enumerate(rng): A[idx[(n,n)]]=an[c]
    res=(H@A-E*A)
    cen=[i for i,pq in enumerate(sites) if abs(pq[0]+pq[1])<=2*(N-18) ]
    print("  residual of H'A=EA in the middle: %.1e (sup|A| there %.2g)"%(np.abs(res[cen]).max(),np.abs(A[cen]).max()))
    # same, checked separately at the three kinds of sites
    for name,cond in (("(n,n)",lambda n,m:n==m),("(n,n+1)",lambda n,m:m==n+1),("(n+1,n)",lambda n,m:n==m+1),("|n-m|>=2",lambda n,m:abs(n-m)>=2)):
        c2=[i for i in cen if cond(*sites[i])]
        print("     at %-9s %.1e"%(name,np.abs(res[c2]).max()))
    # ||A_s - B_s||
    err=[]
    for i in mm:
        As=np.sqrt(1+sig[i+1])*X[i]/np.sqrt(1+sig[i]); Bs=np.array([[1+s*p[i],s],[p[i],1]])
        err.append(np.abs(As-Bs).max())
    print("  sup|A_s-B_s|=%.3g ; lam^-2+lam^2|eta| = %.3g ; det A_s-1: %.1e"%(max(err),lam**-2+lam**2*abs(eta),max(abs(np.linalg.det(np.sqrt(1+sig[i+1])*X[i]/np.sqrt(1+sig[i]))-1) for i in mm)))
om=(np.sqrt(5)-1)/2
for lam in (10.,20.,40.):
    for (s,eta) in ((1.5,0.0),(-0.7,0.0),(1.5,0.2/lam**2)):
        run(lam,3.0,om,s,eta,0.1234)
run(40.,2.3,om,2.0,0.0,0.777)
