# Second derivation of Lemma 27.10(ii): the conserved current of the 2D operator through the cut {n+m<=2N}|{n+m>2N}.
# lam*Jcal_N = (1+sigma~(x_N)) j_N ; compare with 1+sigma from the text: the quotient must be constant.
import numpy as np
from scipy.sparse import lil_matrix, csc_matrix, identity
from scipy.sparse.linalg import splu
def run(lam,u,om,s,eta,t,N=30,W=7,Jmax=10):
    v=lambda x: np.cos(2*np.pi*x)
    sites=[(n,m) for n in range(-N-W,N+W+1) for m in range(-N-W,N+W+1) if abs(n-m)<=W]
    idx={p:i for i,p in enumerate(sites)}; D=len(sites)
    V=lambda n,m: lam*(v(t+n*om)-v(t+m*om+eta))+(u*lam if n==m else 0)
    H=lil_matrix((D,D)); nb=((1,0,1.),(-1,0,1.),(0,1,-1.),(0,-1,-1.))
    for (n,m),i in idx.items():
        H[i,i]=V(n,m)
        for dn,dm,c in nb:
            q=(n+dn,m+dm)
            if q in idx: H[i,idx[q]]=c
    H=csc_matrix(H); off=[i for i,p in enumerate(sites) if p[0]!=p[1]]; pos={i:j for j,i in enumerate(off)}
    G=H[off,:][:,off]; E=u*lam+s/lam
    lu=splu((E*identity(len(off),format='csc')-G).tocsc()); rng=list(range(-N,N)); K=len(rng)
    iota=np.zeros((len(off),K))
    for c,n in enumerate(rng): iota[pos[idx[(n,n+1)]],c]=1; iota[pos[idx[(n+1,n)]],c]=-1
    R=lu.solve(iota); Nn=-np.linalg.inv(lam*iota.T@R)
    x=np.array([t+n*om for n in rng]); w=v(x+om)-v(x); p=-(u*u-w*w)/(2*u); sl=lambda xx: s+lam**2*(v(xx+eta)-v(xx))
    uu=p.copy(); ww=np.zeros(K)
    X=lambda i: np.array([[1,sl(x[i]+om)],[0,1]])@np.array([[1,0],[uu[i],1+ww[i]]])
    for it in range(40):
        Xs=[X(i) for i in range(K)]; Xi=[np.linalg.inv(A) for A in Xs]; nu=np.zeros(K); nw=np.zeros(K)
        for i in range(K):
            acc=Nn[i,i]*np.array([1.,0.]); P=np.eye(2)
            for j in range(1,Jmax+1):
                if i+j>=K: break
                P=Xs[i+j-1]@P; acc=acc+Nn[i,i+j]*P[0]
            P=np.eye(2)
            for j in range(1,Jmax+1):
                if i-j<0: break
                P=Xi[i-j]@P; acc=acc+Nn[i,i-j]*P[0]
            nu[i],nw[i]=acc
        d=max(np.abs(nu-uu)[12:-12].max(),np.abs(nw-ww)[12:-12].max()); uu,ww=nu,nw
        if d<1e-15: break
    Xs=[X(i) for i in range(K)]; Xi=[np.linalg.inv(A) for A in Xs]
    sig=np.zeros(K)
    for n in range(12,K-12):
        rows={0:np.array([1.,0.])}; P=np.eye(2)
        for j in range(1,11): P=Xs[n+j-1]@P; rows[j]=P[0]
        P=np.eye(2)
        for j in range(1,11): P=Xi[n-j]@P; rows[-j]=P[0]
        sig[n]=sum(Nn[n+i,n+m]*(rows[i][0]*rows[m][1]-rows[i][1]*rows[m][0]) for i in range(0,11) for m in range(-10,0))
    def sol(Y0):
        c=K//2; Y=[None]*K; Y[c]=np.array(Y0)
        for i in range(c,K-1): Y[i+1]=Xs[i]@Y[i]
        for i in range(c,0,-1): Y[i-1]=Xi[i-1]@Y[i]
        J=np.array([y[0] for y in Y]); a=np.array([y[1] for y in Y]); Rf=R[:,:K-1]@(a[1:]-a[:-1])
        A={}
        for j,i in enumerate(off): A[sites[i]]=Rf[j]
        for c2,n in enumerate(rng): A[(n,n)]=a[c2]
        return J,a,A
    J1,a1,A1=sol([1.0,0.2]); J2,a2,A2=sol([-0.3,1.0])
    out=[]
    for c in range(20,K-20):
        n=rng[c]; cur=0.
        for l in range(-3,4):
            y=(n+l,n-l)
            if y not in A1: continue
            for q,cc in (((n+l+1,n-l),1.),((n+l,n-l+1),-1.)):
                if q in A1: cur+=cc*(A2[y]*A1[q]-A1[y]*A2[q])
        j=J1[c]*a2[c]-J2[c]*a1[c]
        out.append((lam*cur, j, lam*cur/j, 1+sig[c]))
    out=np.array(out)
    print("lam=%g s=%g eta=%g: current: relative variation %.1e ; (1+sigma~) ranges in [%.6f,%.6f]; quotient (1+sigma~)/(1+sigma): mean %.8f, relative variation %.1e"%(lam,s,eta,np.ptp(out[:,0])/abs(out[:,0]).max(),out[:,2].min(),out[:,2].max(),(out[:,2]/out[:,3]).mean(),np.ptp(out[:,2]/out[:,3])))
om=(np.sqrt(5)-1)/2
for lam in (10.,20.):
    run(lam,3.0,om,1.5,0.0,0.1234); run(lam,3.0,om,1.5,0.3/lam**2,0.77); run(lam,2.4,om,-0.4,0.0,0.31)
