"""Numerical search (evidence, not a proof) for bad coefficients, d=2:
 sup_a int_{T^3}|sum a_k e(k.x+|k|^2 t)|^p / (sum|a_k|^2)^(p/2) over k in {0..N-1}^2, by the monotone
 iteration a <- normalised coefficients of |F|^(p-2)F.  Starts: constant, random, one heavy + rest, lacunary masses,
 one line, one narrow strip.  Prop. 1.3 predicts a bound independent of N for p<4."""
import numpy as np, sys
rng=np.random.default_rng(3)
def run(N,p,iters=60):
    Lx=4*N; Lt=8*N*N
    k=np.arange(N); K1,K2=np.meshgrid(k,k,indexing='ij'); w=(K1**2+K2**2)
    def synth(a):
        A=np.zeros((Lt,Lx,Lx),dtype=np.complex64); A[w,K1,K2]=a
        return np.fft.ifftn(A).astype(np.complex64)*(Lt*Lx*Lx)
    def coeff(G):
        B=np.fft.fftn(G)/(Lt*Lx*Lx); return B[w,K1,K2]
    starts={'const':np.ones((N,N),complex),'random':rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))}
    h=np.full((N,N),0.05+0j); h[0,0]=1; starts['one heavy']=h
    starts['lacunary']=(2.0**(-0.5*np.floor(np.log2(1+K1+K2))))+0j
    l=np.full((N,N),1e-3+0j); l[:,0]=1; starts['line']=l
    s=np.full((N,N),1e-3+0j); s[:,:max(1,N//4)]=1; starts['strip']=s
    res={}
    for name,a in starts.items():
        a=a/np.linalg.norm(a); first=None
        for it in range(iters):
            F=synth(a); m=np.abs(F); val=float(np.mean(m**p,dtype=np.float64))
            if first is None: first=val
            b=coeff((m**(p-2)*F).astype(np.complex64)); a=b/np.linalg.norm(b)
        res[name]=(first,val,float(np.max(np.abs(a))**2),int(np.sum(np.abs(a)**2>0.1/N**2)))
    return res
for p in (3.0,3.7):
    for N,itn in ((2,80),(4,80),(8,40),(16,12)):
        r=run(N,p,itn)
        print('p=%.1f N=%2d '%(p,N)+'; '.join('%s: %.3f->%.3f'%(n,v[0],v[1]) for n,v in r.items()),flush=True)
