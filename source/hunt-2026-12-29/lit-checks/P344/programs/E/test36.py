"""Hill climbing for the constant in (36), dimension one, n different widths 1,2,...,2^(n-1).
Floating point, evidence only.  Ratio = av_B 1_{W_U<=u}|U|^2 / (u^((a-q)/a) (w*G_U)(0)^(1/a)), B=[-1,1]."""
import numpy as np, sys, time
L=5.
def setup(n):
    N=2**(n+8)
    x=np.linspace(-L,L,N,endpoint=False); dx=x[1]-x[0]
    w=(1+np.abs(x))**(-4.); w/=w.sum()*dx
    return x,dx,w,np.abs(x)<=1
def ratio(par,a,q,S):
    x,dx,w,B=S
    A,om,mu,p,p2,e,ph=par
    n=len(A); mu=np.exp(mu-np.logaddexp.reduce(mu))
    U=np.zeros(len(x),complex); W=np.zeros(len(x)); G=np.zeros(len(x))
    for j in range(n):
        s=2.**j
        env=np.exp(A[j]-np.pi*(s*(x-p[j])/3)**2)
        U+=env*np.exp(2j*np.pi*(1.5*s*x+ph[j]))
        Wj=np.exp(om[j])*(1+s*np.abs(x-p2[j]))**(2*np.tanh(e[j]))
        W+=Wj; G+=mu[j]**(1-q)*env**(2*a)/Wj**(a-q)
    I=np.where(B)[0]; o=I[np.argsort(W[I])]
    lhs=np.cumsum(np.abs(U[o])**2)*dx/2
    rhs=W[o]**((a-q)/a)*((w*G).sum()*dx)**(1/a)
    return (lhs/rhs).max()
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
for a,q in ((1.5,1.1),(1.9,1.1),(1.9,1.5)):
    out=[]
    for n in (1,2,3,4,6,8):
        S=setup(n); best=0
        for start in range(6):
            par=[rng.normal(0,1,n),rng.normal(0,1,n),rng.normal(0,1,n),rng.uniform(-1,1,n),rng.uniform(-1.5,1.5,n),rng.normal(0,1,n),rng.random(n)]
            r=ratio(par,a,q,S); st=.5; t0=time.time()
            for it in range(1200 if n<8 else 700):
                k=int(rng.integers(7)); new=[v.copy() for v in par]
                i=int(rng.integers(n)); new[k][i]+=st*rng.standard_normal()*(1. if k<6 else .3)
                rr=ratio(new,a,q,S)
                if rr>r: par,r=new,rr
                if it%200==199: st*=.7
            best=max(best,r)
        out.append('n=%d %.2f'%(n,best))
    print('a=%.1f q=%.1f '%(a,q),'  '.join(out),flush=True)
