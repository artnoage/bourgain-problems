# Lemma 1(a), uniformity in e: decay rate of <1,Q_e^n 1>/(2 pi) >= E||A_n||^{-1} (L^2 picture, Fourier-Galerkin) against sqrt(q_0),
# and Lyapunov exponent gamma(e) against (1/2) log(1/q_0) (Jensen)
import numpy as np
from q0c import P
def Q(e,s,p,K):
    k=np.arange(-K,K+1,2); M=0
    for v,w in ((0.,1-p),(s,p)):
        Gi=np.array([[0.,1.],[-1.,e-v]])      # A_e(v)^{-1}
        M=M+w*P(Gi,k,k)
    return M,len(k)//2
def lyap(e,s,p,n=200000,seed=1):
    rng=np.random.default_rng(seed); V=np.where(rng.random((n//200,200))<p,s,0.)
    x=np.ones(n//200); y=np.zeros(n//200); L=0.; 
    for j in range(200):
        x,y=(e-V[:,j])*x-y,x
        r=np.hypot(x,y); x/=r; y/=r
        if j>=40: L+=np.log(r).mean()
    return L/160
if __name__=="__main__":
    for s,p,q in [(0.3,.5,0.997452),(1,.5,0.9753),(2,.5,0.9116),(1,.1,0.9916),(2,.1,0.9727)]:
        es=np.linspace(-2.6,2.6+s,53); out=[]
        for e in es:
            M,i0=Q(e,s,p,240); f=np.zeros(M.shape[0],complex); f[i0]=1; a=[]
            for n in range(400):
                f=M@f; a.append(abs(f[i0]))
            a=np.array(a); r=(a[399]/a[199])**(1/200) if a[399]>1e-280 else np.nan
            viol=np.max(np.log(np.maximum(a,1e-300))-np.floor(np.arange(1,401)/2)*np.log(q))
            out.append((r,viol,lyap(e,s,p)))
        o=np.array(out); i=np.nanargmax(o[:,0]); j=o[:,2].argmin()
        print("sigma=%g p=%g: max_e rate %.5f (e=%.2f) <= sqrt(q0)=%.5f ; max_{e,n<=400} log(<1,Q^n 1>/2pi)-floor(n/2)log q0 = %.4f ; min_e gamma(e)=%.4f (e=%.2f) >= 0.5 log(1/q0)=%.4f"%(s,p,o[i,0],es[i],np.sqrt(q),o[:,1].max(),o[j,2],es[j],-.5*np.log(q)),flush=True)
