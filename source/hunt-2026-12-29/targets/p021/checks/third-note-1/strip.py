# scale-invariant version of the three-ray test.  g(z)=G(log z)/z on the half-plane, G analytic and T-periodic on the strip 0<Im<pi.
# |g|dt = |G|ds on both sides;  g in K  <=>  G(s) in K (lower side),  -G(s+i pi) in K (upper side).
# minimise  r(T) = int dist / int |G|  over one period (both sides).  Local minimisation, several starts.
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
w=np.exp(2j*np.pi/3)
def dist_three(f,eps):
    xi,eta=f
    T=np.array([np.maximum(0,((xi*w**(-k)+eta*w**k).real)/2) for k in range(3)]); k=T.argmax(0); t=T.max(0); p=w**k
    D=np.sqrt(np.maximum(abs(xi)**2+abs(eta)**2-2*t**2,0)+eps**2)
    return D,np.array([(xi-t*p)/D,(eta-t*np.conj(p))/D])
def obj(x,T,m,L,eps):
    n=2*m+1; c=(x[:2*n]+1j*x[2*n:]).reshape(2,n); k=np.arange(-m,m+1); om=2*np.pi*k/T
    lo=np.where(om>=0,1.0,np.exp(np.pi*np.minimum(om,0))); up=np.where(om>=0,np.exp(-np.pi*np.maximum(om,0)),1.0)
    num=0;den=0;grN=0;grD=0
    for wt,sg in ((lo,1),(up,-1)):
        F=np.zeros((2,L),complex); F[:,k%L]=sg*wt*c
        f=np.fft.ifft(F,axis=1)*L
        D,gD=dist_three(f,eps); R=np.sqrt((abs(f)**2).sum(0)+1e-30); gR=f/R
        num+=D.mean(); den+=R.mean()
        grN=grN+sg*wt*(np.fft.fft(gD,axis=1)[:,k%L]/L); grD=grD+sg*wt*(np.fft.fft(gR,axis=1)[:,k%L]/L)
    G=(grN*den-grD*num)/den**2
    return num/den,np.concatenate([G.real.ravel(),G.imag.ravel()])
def run(a):
    T,seed=a; m=int(max(12,6*T)); L=8*m; rng=np.random.default_rng(seed)
    n=2*m+1; k=np.arange(-m,m+1); dec=np.exp(-abs(k)/max(1,rng.uniform(.3,2)*T))
    x=np.concatenate([(rng.normal(size=(2,n))*dec).ravel(),(rng.normal(size=(2,n))*dec).ravel()])
    for eps in (3e-1,1e-1,1e-2,1e-3):
        v,_=obj(x,T,m,L,1e-9); c=(x[:2*n]+1j*x[2*n:]).reshape(2,n); x=x/np.sqrt((abs(c)**2).sum())
        r=minimize(obj,x,args=(T,m,L,eps),jac=True,method='L-BFGS-B',options=dict(maxiter=3000,maxcor=30)); x=r.x
    return obj(x,T,m,L,1e-9)[0]
if __name__=="__main__":
    with Pool(8) as p:
        for T in (.5,1,2,3,4,5,6,8,10,12,16,20,30):
            r=np.array(p.map(run,[(T,s) for s in range(64)])); print("T=%5.1f  min r(T) = %.4f  (5 best: %s)"%(T,r.min(),np.round(np.sort(r)[:5],4)),flush=True)
