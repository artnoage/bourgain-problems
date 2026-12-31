# Corollary 1.2, finite form.  For polynomials g in (H^1_0)^2 of degree <= n minimise  int dist(g, cone) dm / int |g| dm,
#   cone = union of three rays (densities (1,0),(-1,1),(0,-1) of nu1,nu2,nu3), in coordinates xi,eta: t(w^k, w^-k), w=e^{2 pi i/3}.
# Compare with two opposite rays (g scalar, dist = |Im g|), where the infimum is 0 (like c/log n).
# Non-convex local minimisation with several starts: gives upper bounds for the minimum only.
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
w=np.exp(2j*np.pi/3)
def field(a,L):
    c=np.zeros((a.shape[0],L),complex); c[:,1:a.shape[1]+1]=a
    return np.fft.ifft(c,axis=1)*L
def three(x,n,L,eps):
    a=(x[:2*n]+1j*x[2*n:]).reshape(2,n); f=field(a,L); xi,eta=f
    T=np.array([np.maximum(0,((xi*w**(-k)+eta*w**k).real)/2) for k in range(3)]); k=T.argmax(0); t=T.max(0)
    D=np.sqrt(np.maximum(abs(xi)**2+abs(eta)**2-2*t**2,0)+eps**2); R=np.sqrt(abs(xi)**2+abs(eta)**2+1e-30)
    p=w**k
    gD=np.array([(xi-t*p)/D,(eta-t*np.conj(p))/D]); gR=f/R
    A,B=D.mean(),R.mean()
    G=(gD*B-gR*A)/B**2
    c=np.fft.fft(G,axis=1)[:,1:n+1]/L
    return A/B,np.concatenate([c.real.ravel(),c.imag.ravel()])
def two(x,n,L,eps):
    a=(x[:n]+1j*x[n:]).reshape(1,n); g=field(a,L)[0]
    D=np.sqrt(g.imag**2+eps**2); R=abs(g)+1e-30
    G=(1j*g.imag/D*R.mean()-g/R*D.mean())/R.mean()**2
    c=np.fft.fft(G)[1:n+1]/L
    return D.mean()/R.mean(),np.concatenate([c.real,c.imag])
def run(arg):
    fun,n,seed=arg; rng=np.random.default_rng(seed); L=16*n
    d=2 if fun=='three' else 1
    # start: superposition of poles near the circle with random vector masses (log-uniform scales)
    m=rng.integers(2,7); pts=np.exp(2j*np.pi*(rng.random()+rng.random(m)*10**(-rng.uniform(0,2)))); rho=1-1/n**rng.uniform(0.5,1)
    ks=np.arange(1,n+1)
    mass=(rng.normal(size=(d,m))+1j*rng.normal(size=(d,m)))
    a=np.array([sum(mass[j,i]*(rho*np.conj(pts[i]))**ks for i in range(m)) for j in range(d)])
    a=a/np.sqrt((abs(field(a,L))**2).sum(0)).mean()
    x=np.concatenate([a.real.ravel(),a.imag.ravel()]); f=three if fun=='three' else two
    for eps in (1e-1,1e-2,1e-3):
        sc=1.0
        r=minimize(f,x,args=(n,L,eps),jac=True,method='L-BFGS-B',options=dict(maxiter=1500,maxcor=30)); x=r.x
        A=(x[:d*n]+1j*x[d*n:]).reshape(d,n); x=x/np.sqrt((abs(field(A,L))**2).sum(0)).mean()
    return f(x,n,L,1e-9)[0]
if __name__=="__main__":
    with Pool(8) as p:
        for n in (4,8,16,32,64,128,256):
            r3=p.map(run,[('three',n,s) for s in range(40)]); r2=p.map(run,[('two',n,s) for s in range(24)])
            print("n=%4d  three rays: min %.4f (median %.4f)   two rays: min %.4f (median %.4f)   1/log(n)=%.3f"%(n,min(r3),np.median(r3),min(r2),np.median(r2),1/np.log(n)),flush=True)
