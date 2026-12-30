import numpy as np, time
rng=np.random.default_rng(1)
A=240
tau=1/30
def cosmat_V1_step(Ncos,h,x0):
    # V1 = h*(1_{x<x0} - 1_{x>x0}); int_0^pi V1 cos(m x) dx, m=0..Ncos
    m=np.arange(0,Ncos+1); out=np.zeros(Ncos+1)
    out[0]=h*(x0-(np.pi-x0)); out[1:]=h*2*np.sin(m[1:]*x0)/m[1:]
    return out
def Wmat(ccos):
    # W_ab = (2/pi) int V sin a x sin b x = (1/pi)[c(a-b)-c(a+b)], c(m)=int V cos mx
    a=np.arange(1,A+1); D=np.abs(a[:,None]-a[None,:]); S=a[:,None]+a[None,:]
    return (ccos[D]-ccos[S])/np.pi
def setup(N,K=1.5,frac=0.5):
    i=np.arange(1,N+1.0); kap=i**(-K); kap*= frac*tau/2/np.sum(np.arange(1,5000.)**(-K))
    return kap
def eig(v,h,x0):
    c=cosmat_V1_step(2*A+2,h,x0)
    for i,vi in enumerate(v,1):
        if 2*i<len(c): c[2*i]+=-2*vi*np.pi/2
    W=Wmat(c); H=np.diag(np.arange(1,A+1.0)**2)+W
    lam,U=np.linalg.eigh(H); U=U*np.sign(np.diag(U))[None,:]
    return lam,U
def derivs(lam,U,N):
    # d_i W_ab = 1{a+b=2i}-1{|a-b|=2i}; returns sum_i |d_i(lam_j - v_j)| j<=N and S_aj = sum_i |d_i U_aj|
    J=min(3*N,A//2)
    SU=np.zeros((A,J)); Sl=np.zeros(J)
    a=np.arange(1,A+1)
    for i in range(1,N+1):
        # (dW U)_{a j}
        X=np.zeros((A,A))
        idx=2*i-a; ok=(idx>=1)&(idx<=A); X[a[ok]-1]+=U[idx[ok]-1]
        idx=a-2*i; ok=(idx>=1); X[a[ok]-1]-=U[idx[ok]-1]
        idx=a+2*i; ok=(idx<=A); X[a[ok]-1]-=U[idx[ok]-1]
        G=U.T@X   # <psi_b, dV psi_j>
        dl=np.diag(G).copy(); 
        dl[i-1]-=1
        Sl+=np.abs(dl[:J])
        den=lam[None,:]-lam[:,None]; np.fill_diagonal(den,np.inf)
        dU=U@(G/den)
        SU+=np.abs(dU[:,:J])
    return Sl,SU
for N in (10,20,40):
    kap=setup(N)
    worst=0; wc=0; w32a=0; w32b=0; wu=0
    for t in range(4):
        v=kap*(rng.integers(0,2,N)*2-1) if t<3 else kap*rng.uniform(-1,1,N)
        h=tau/2*(1 if t%2 else -1); x0=rng.uniform(0.3,2.8)
        lam,U=eig(v,h,x0); Sl,SU=derivs(lam,U,N)
        J=SU.shape[1]; j=np.arange(1,J+1.0); a=np.arange(1,A+1.0)
        d=np.abs(a[:,None]**2-j[None,:]**2); 
        off=d>0
        worst=max(worst,Sl[:N].max()/tau)
        wu=max(wu,(np.abs(U[:,:J])*d)[off].max()/tau)
        T=np.abs(U[:,:J])+SU
        wc=max(wc,(T*d)[off].max())
        w32b=max(w32b,(np.sum(T*a[:,None]**-1.5,axis=0)*j**1.5).max())
        w32a=max(w32a,(np.sum(T*j[None,:]**-1.5,axis=1)[:J//2]*a[:J//2]**1.5).max())
    print("N=%d  max_j sum_i|d_i(lam_j-v_j)|/tau=%.3f (=> %.4f at tau=1/30)  |U_aj||a^2-j^2|/tau<=%.3f (claim 2)  sup ||U_aj|||a^2-j^2|=%.3f  Schur sums %.3f %.3f"%(N,worst,worst*tau,wu,wc,w32a,w32b))
