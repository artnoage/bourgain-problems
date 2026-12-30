import numpy as np, sys
from t9_thin import L_of, green
def curve(lam,h,om,P,n):
    tmax=2*lam*np.cosh(2*np.pi*h)+3
    X=np.linspace(-tmax,tmax,P)
    target=np.log(lam)+2*np.pi*h
    lo=np.full(P,1e-4); hi=np.full(P,tmax+1)
    Llo=np.concatenate([L_of(lam,c+1e-4j,om,n,G=64)[0] for c in np.array_split(X,8)])
    ok=Llo<target
    X=X[ok]; lo=lo[ok]; hi=hi[ok]
    for _ in range(34):
        mid=(lo+hi)/2; Lm=np.concatenate([L_of(lam,c,om,n,G=64)[0] for c in np.array_split(X+1j*mid,8)])
        up=Lm>target; hi=np.where(up,mid,hi); lo=np.where(up,lo,mid)
    return X,(lo+hi)/2
cases=[(0.6180339887,1.2,0.1),(0.6180339887,1.2,0.05),(0.6180339887,1.2,0.03),(0.6180339887,2.0,0.05),(0.0941797,2.0,0.3),(0.0941797,2.0,0.2),(0.0941797,2.0,0.1),(0.0941797,2.0,0.05),(0.0941797,1.2,0.1)]
for om,lam,h in cases:
    n=400 if om>0.5 else 700
    X,t=curve(lam,h,om,1800,n); e=X+1j*t
    dw=np.concatenate([L_of(lam,c,om,2*n)[1] for c in np.array_split(e,8)])
    # arc length weights, separate components (gaps in X)
    dX=np.median(np.diff(X)); de=np.zeros(len(e))
    seg=np.abs(np.diff(e)); br=np.diff(X)>1.5*dX
    for i in range(len(e)-1):
        if br[i]: de[i]+=t[i]/2; de[i+1]+=t[i+1]/2
        else: de[i]+=seg[i]/2; de[i+1]+=seg[i]/2
    de[0]+=t[0]/2; de[-1]+=t[-1]/2
    wt=np.abs(dw)*de
    dy=0.012; K=100; ks=np.arange(1,K+1)
    rows=[]
    for c in np.array_split(e,12):
        x,Gz=green(lam,c,h+dy,om,n,1024)
        rows.append((Gz@np.exp(-2j*np.pi*np.outer(x,ks)))/len(x)*np.exp(2*np.pi*ks*dy)[None,:])
    M=np.concatenate(rows)
    A=np.concatenate([M.real,M.imag])*np.sqrt(np.concatenate([wt,wt])/np.pi)[:,None]
    sv=[np.linalg.svd(A[:,:k],compute_uv=False)[-1] for k in (5,10,20,40,60,80,100)]
    top=np.linalg.svd(A,compute_uv=False)[0]
    print(f'om={om:.4f} lam={lam} h={h}: points {len(e)}, comps {br.sum()+1}, harm. measure {wt.sum()/np.pi:.3f}, lam*sigma_min K=5,10,20,40,60,80,100: '+' '.join(f'{lam*s:.2e}' for s in sv)+f'  lam*max {lam*top:.2e}')
    sys.stdout.flush()
