# (H1) for the truncated systems: sum_i |d lambda_j/d v_i - delta_ij| for the Dirichlet operator with V=V_1-2 sum v_i cos 2ix, ||V||_inf<=1/30.
import numpy as np
rng=np.random.default_rng(3)
def run(N,A,tau):
    a=np.arange(1,A+1)
    # W_ab for cos(mx): (2/pi) int cos(mx) sin ax sin bx = (1/2)[1_{|a-b|=m}-1_{a+b=m}] * (for m>=1), m=0: delta
    def Wcos(m):
        D=np.abs(a[:,None]-a[None,:]); S=a[:,None]+a[None,:]
        return .5*((D==m).astype(float)-(S==m).astype(float)) if m>0 else np.eye(A)
    kap=np.arange(1,N+1)**-1.5; kap=kap/kap.sum()*tau/4
    v=kap*rng.choice([-1,1],size=N)
    V=np.zeros((A,A)); dW=[]
    for i in range(1,N+1):
        d=-2*Wcos(2*i); dW.append(d); V+=v[i-1]*d
    # V_1: bounded function tau/2 * sign-like pattern through a cosine series of a step function
    x=(np.arange(4000)+.5)*np.pi/4000
    step=tau/2*np.sign(np.sin(rng.integers(1,9)*x+rng.uniform(0,6)))
    ph=np.sqrt(2/np.pi)*np.sin(np.outer(a,x))
    V+=(ph*step)@ph.T*np.pi/4000
    lam,U=np.linalg.eigh(np.diag(a.astype(float)**2)+V)
    out=[]
    for j in range(N):
        g=np.array([U[:,j]@d@U[:,j] for d in dW]); g[j]-=1
        out.append(np.abs(g).sum())
    return max(out),np.max(np.abs(lam[:N]-a[:N]**2))
m=0
for t in range(30):
    r,l=run(int(rng.choice([5,20,40])),160,1/30); m=max(m,r)
print("max_j sum_i |d_i(lambda_j-v_j)| =",m," (needed: <=1/4);  last max|lambda_j-j^2| =",l,"<= tau_*=",1/30)
