# smallest singular value of b -> sum b_k g_k e^{-2 pi k h} on the level curve y_+(e)=h of the AMO; norm L^2(harmonic measure).
import numpy as np, sys
def L_of(lam,es,om,n,G=128):
    x=np.arange(G)/G; es=np.asarray(es,complex)[:,None]
    m=np.full((len(es),G),5.0+1j); dm=np.zeros_like(m)
    S=0
    for j in range(n,-1,-1):
        dm=1+dm/m**2; m=es-2*lam*np.cos(2*np.pi*(x-j*om))[None,:]-1/m
    return np.mean(np.log(np.abs(m)),axis=1),np.mean(dm/m,axis=1)
def curve(lam,h,om,P,n):
    X=np.linspace(-2*lam-2.5,2*lam+2.5,P)
    target=np.log(lam)+2*np.pi*h
    lo=np.full(P,1e-3); hi=np.full(P,2*lam+3+2*lam*np.exp(2*np.pi*h))
    Llo,_=L_of(lam,X+1j*lo,om,n)
    ok=Llo<target
    for _ in range(45):
        mid=(lo+hi)/2; Lm,_=L_of(lam,X+1j*mid,om,n)
        up=Lm>target; hi=np.where(up,mid,hi); lo=np.where(up,lo,mid)
    return X,(lo+hi)/2,ok
def green(lam,es,y,om,n,G):
    x=np.arange(G)/G; es=np.asarray(es,complex)[:,None]
    def it(s):
        m=np.full((len(es),G),5.0+1j)
        for j in range(n,0,-1): m=es-2*lam*np.cos(2*np.pi*(x+s*j*om+1j*y))[None,:]-1/m
        return 1/m
    return x,1/(es-2*lam*np.cos(2*np.pi*(x+1j*y))[None,:]-it(-1)-it(1))
if __name__=='__main__':
    P=240
    for om in (0.6180339887,0.0941797):
        for lam in (1.2,2.0):
            for h in (0.3,0.2,0.1,0.05,0.03):
                n=int(500 if om>0.5 else 900)
                X,t,ok=curve(lam,h,om,P,n)
                e=X+1j*t
                _,dw=L_of(lam,e,om,2*n)
                de=np.abs(np.gradient(e))
                wt=np.abs(dw)*de*ok
                e=e[ok]; wt=wt[ok]
                tot=wt.sum()/np.pi
                dy=0.012; K=100
                x,Gz=green(lam,e,h+dy,om,n,1024)
                ks=np.arange(1,K+1)
                M=(Gz@np.exp(-2j*np.pi*np.outer(x,ks)))/len(x)*np.exp(2*np.pi*ks*dy)[None,:]
                A=np.concatenate([M.real,M.imag])*np.sqrt(np.concatenate([wt,wt])/wt.sum())[:,None]
                sv=[np.linalg.svd(A[:,:k],compute_uv=False)[-1] for k in (5,10,20,40,60,80,100)]
                top=np.linalg.svd(A,compute_uv=False)[0]
                print(f'om={om:.4f} lam={lam} h={h}: points {len(e)}, total harm. measure {tot:.3f}, lam*sigma_min K=5,10,20,40,60,80,100: '+' '.join(f'{lam*s:.2e}' for s in sv)+f'  lam*max {lam*top:.2e}')
                sys.stdout.flush()
