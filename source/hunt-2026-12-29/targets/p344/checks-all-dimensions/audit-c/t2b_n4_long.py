# longer range for a=1 (d=3): p-th powers of the ratio and their increments; predicted increment ratio 2^{-(5-3p/2)}
import numpy as np
from multiprocessing import Pool
ps=[2.5,3.0,3.1,3.2,3.3,10/3]
def work(args):
    N,j0,j1,Mt=args
    k=np.arange(1,N+1); Mx=4*N; tot=np.zeros(len(ps))
    for a in range(j0,j1,128):
        t=(2*np.arange(a,min(j1,a+128))+1).astype(np.int64)
        ph=((k*k)[None,:]*t[:,None])%Mt
        v=np.zeros((len(t),Mx),complex); v[:,k]=np.exp(2j*np.pi*ph/Mt)
        f=np.abs(np.fft.ifft(v,axis=1)*Mx)
        for i,p in enumerate(ps): tot[i]+=np.sum(np.mean(f**p,axis=1)**3)
    return tot
prev=None; pinc=None
for N in [8,16,32,64,128,256,512,1024]:
    Mt=16*N*N; n=Mt//4
    ed=np.linspace(0,n,65).astype(int)
    with Pool(8) as P: r=sum(P.map(work,[(N,ed[i],ed[i+1],Mt) for i in range(64)]))
    val=r/n/np.array([N**(1.5*p) for p in ps])
    s=f"N={N:5d} "+" ".join(f"{p:.3g}:{v:.4f}" for p,v in zip(ps,val))
    if prev is not None:
        inc=val-prev
        if pinc is not None: s+="  inc.ratios "+" ".join(f"{x:.3f}" for x in inc/pinc)
        pinc=inc
    prev=val
    print(s,flush=True)
print("predicted inc. ratio 2^{-(5-3p/2)}:"," ".join(f"{2**(-(5-1.5*p)):.3f}" for p in ps))
