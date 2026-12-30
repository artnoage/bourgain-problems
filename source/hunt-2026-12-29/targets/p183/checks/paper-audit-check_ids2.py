import numpy as np, scipy.sparse as sp
def stationary(E, l, n=2**17, tol=1e-13):
    h = np.pi/n; x = np.arange(n+1)*h; R=[];C=[];W=[]
    for v in (1,-1):
        c=E-l*v; X,Y=np.cos(x),np.sin(x); ph=np.unwrap(np.arctan2(X, c*X-Y)*2)/2
        lo,hi=ph[:-1],ph[1:]; L=hi-lo
        a=np.floor(lo/h).astype(np.int64); b=np.floor(hi/h-1e-12).astype(np.int64); m=(b-a+1)
        col=np.repeat(np.arange(n),m); off=np.arange(m.sum())-np.repeat(np.cumsum(m)-m,m); k=a[col]+off
        ov=np.maximum(np.minimum(hi[col],(k+1)*h)-np.maximum(lo[col],k*h),0)
        R.append(k%n);C.append(col);W.append(.5*ov/L[col])
    P=sp.csr_matrix((np.concatenate(W),(np.concatenate(R),np.concatenate(C))),shape=(n,n))
    m=np.full(n,1/n)
    for it in range(20000):
        m2=P@m; m2/=m2.sum()
        if it%20==0 and np.abs(m2-m).sum()<tol: break
        m=m2
    return m2/h,h
Nf=lambda f,h: f[:len(f)//2].sum()*h
def Np(f,h,E,l,S=8):
    n=len(f); tot=0
    for v in (1,-1):
        for s in (np.arange(S)+.5)/S:
            u=E-l*v-np.tan((np.arange(n)+s)*h); y=np.arctan(u)%np.pi
            tot+=.5*(f*f[np.minimum((y/h).astype(int),n-1)]/(1+u*u)).sum()*h/S
    return tot
if __name__=='__main__':
    for l in (0.5,0.3,0.15):
        for E in (1.9,2.0,2+l-0.1,2+l-0.05):
            for dE in (0.004,0.001):
                fp,h=stationary(E+dE,l); fm,_=stationary(E-dE,l); f,_=stationary(E,l)
                print(f"la={l} E={E:.3f} dE={dE}: dN/dE={(Nf(fp,h)-Nf(fm,h))/(2*dE):.5f} formula={Np(f,h,E,l):.5f} |f|_2={np.sqrt((f*f).sum()*h):.3f}", flush=True)
