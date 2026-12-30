# n=4 (d=3): || sum_{k in [N]^3} prod a^{(i)}_{k_i} e(k.x+|k|^2 t) ||_p^p = int_0^1 prod_i ( int_0^1 |S_i(x,t)|^p dx ) dt
# Riemann sums; x-grid 4N.., t-grid 8N^2 over one half period (symmetry t->1-t for real a after conjugation & x->-x)
import numpy as np, sys
from multiprocessing import Pool
ps=[2.0,2.5,3.0,3.1,3.2,3.3,10/3,3.5,4.0]
def seqs(N):
    k=np.arange(1,N+1)
    return {'one':np.ones(N),'k^-1/2':k**-0.5}
def work(args):
    N,ts,Mt=args
    k=np.arange(1,N+1); Mx=4*N
    out={}
    for name,a in seqs(N).items():
        res=[]
        for t0 in range(0,len(ts),256):
            t=ts[t0:t0+256].astype(np.int64)
            ph=((k*k)[None,:]*t[:,None])%Mt
            v=np.zeros((len(t),Mx),complex); v[:,k]=a[None,:]*np.exp(2j*np.pi*ph/Mt)
            f=np.abs(np.fft.ifft(v,axis=1)*Mx)
            res.append(np.stack([np.mean(f**p,axis=1) for p in ps],1))
        out[name]=np.concatenate(res)
    return out
if __name__=='__main__':
    for N in [8,16,32,64,128,256]:
        Mt=8*N*N
        # shift of the grid by half a step avoids sampling exactly rationals: use grid t=(j+1/2)/Mt' via doubling
        Mt2=2*Mt; ts=np.arange(1,Mt2,2)
        ts=ts[:len(ts)//2]
        ch=np.array_split(ts,64)
        with Pool(8) as P: r=P.map(work,[(N,c,Mt2) for c in ch])
        I={nm:np.concatenate([x[nm] for x in r]) for nm in r[0]}
        k=np.arange(1,N+1); n1=N; n2=np.sum(1.0/k)
        line=[]
        for lab,fac,l2 in (('1,1,1',('one','one','one'),n1**3),('1,1,k^-1/2',('one','one','k^-1/2'),n1**2*n2),('1,k^-1/2,k^-1/2',('one','k^-1/2','k^-1/2'),n1*n2**2),('all k^-1/2',('k^-1/2',)*3,n2**3)):
            pr=I[fac[0]]*I[fac[1]]*I[fac[2]]
            vals=[np.mean(pr[:,i])**(1/p)/l2**.5 for i,p in enumerate(ps)]
            print(f"N={N:4d} a={lab:16s} "+" ".join(f"{p:.3g}:{v:.4f}" for p,v in zip(ps,vals)),flush=True)
