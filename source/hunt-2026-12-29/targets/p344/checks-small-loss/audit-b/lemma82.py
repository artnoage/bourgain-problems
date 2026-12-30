# Lemma 8.2 numerically: v_j = sums of Gaussian cylinders with axes within mu of e_j; ratio P_1(prod v_j^a)(0)/prod(P_1 v_j(0))^a
import numpy as np, sys, time
from scipy.optimize import minimize
n=int(sys.argv[1]); a=float(sys.argv[2]); mu=float(sys.argv[3]); K=int(sys.argv[4]); trials=int(sys.argv[5]); seed=int(sys.argv[6])
M={3:44,4:22}[n]
x,w=np.polynomial.hermite.hermgauss(M)
keep=w>1e-14; x=x[keep]; w=w[keep]/np.sqrt(np.pi)
G=np.stack(np.meshgrid(*([2*x]*n),indexing='ij'),-1).reshape(-1,n)
W=w
for _ in range(n-1): W=np.multiply.outer(W,w)
W=W.reshape(-1)
def unpack(p):
    p=p.reshape(n,K,2*n+1)
    out=[]
    for j in range(n):
        L=[]
        for i in range(K):
            q=p[j,i]
            om=np.zeros(n); om[j]=1.0
            dv=q[:n].copy(); dv[j]=0
            nd=np.linalg.norm(dv)
            if nd>1: dv/=nd
            om=om+mu*dv
            om/=np.linalg.norm(om)
            y0=6*np.tanh(q[n:2*n]/3.0)
            wd=0.6+4*1/(1+np.exp(-q[2*n]))
            L.append((om,y0,wd))
        out.append(L)
    return out
def ratio(p):
    cf=unpack(p)
    logprod=0; den=0
    for j in range(n):
        v=0; pv=0
        for (om,y0,wd) in cf[j]:
            D=G-y0; s=D@om
            r2=(D*D).sum(1)-s*s
            v=v+np.exp(-r2/wd**2)
            z2=(y0@y0)-(y0@om)**2
            pv+=(1+4/wd**2)**(-(n-1)/2)*np.exp(-z2/(wd**2+4))
        logprod=logprod+a*np.log(v+1e-300); den+=a*np.log(pv)
    return np.log((W*np.exp(logprod)).sum())-den
rng=np.random.default_rng(seed)
best=-9;t0=time.time()
for t in range(trials):
    p=rng.normal(size=n*K*(2*n+1))*np.tile(np.r_[np.ones(n),2*np.ones(n),1.5],n*K)
    f=ratio(p)
    if t%5==0:
        r=minimize(lambda p:-ratio(p),p,method='Powell',options={'maxiter':3,'maxfev':1500 if n==3 else 500})
        f=-r.fun
    best=max(best,f)
print('n',n,'a',a,'mu',mu,'K',K,'trials',trials,'max ratio = %.4f'%np.exp(best),'time %.0f'%(time.time()-t0),flush=True)
