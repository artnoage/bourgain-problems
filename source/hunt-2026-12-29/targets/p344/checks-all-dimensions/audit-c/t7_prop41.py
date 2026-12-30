# Prop 4.1, n=2, b=2, exponential sums on T^2: LHS=|| sum_tau |F_tau|^2 ||_q ; RHS1=sum|a|^2, RHS2=mu^{alpha_q} sum_tau |F_tau|_p^2 (rho_tau ~ |F_tau|_p^2),
# mu taken as max of rho over 3 neighbouring tau (smaller than in the text). Also ratio with mu^{2 alpha_q}.
import numpy as np
from multiprocessing import Pool
ps=[3.0,4.0,5.0,8.0]
rng=np.random.default_rng(11)
def coef(kind,N):
    k=np.arange(N)
    if kind=='one': return np.ones(N)
    if kind=='rand': return np.random.default_rng(1).normal(size=N)+1j*np.random.default_rng(2).normal(size=N)
    if kind=='k^-1/2': return (k+1.0)**-.5
    if kind=='cantor': # digits base 4 in {0,3}
        a=np.zeros(N)
        for i in range(N):
            m=i; ok=True
            for _ in range(int(np.log2(N))//2):
                ok&=(m%4 in (0,3)); m//=4
            a[i]=ok
        return a
    if kind=='onetau': a=np.full(N,.1); a[:N//8]=1; return a
def work(z):
    N,a,j,t0,t1,Mt=z
    k=np.arange(N); Mx=4*N; nt=2**j; M=N//nt
    A=np.zeros(len(ps)); B=np.zeros((nt,len(ps)))
    for s in range(t0,t1,16):
        t=(2*np.arange(s,min(t1,s+16))+1).astype(np.int64)
        ph=np.exp(2j*np.pi*(((k*k)[None,:]*t[:,None])%Mt)/Mt)*a[None,:]
        v=np.zeros((len(t),nt,Mx),complex)
        for u in range(nt): v[:,u,u*M:(u+1)*M]=ph[:,u*M:(u+1)*M]
        f=np.abs(np.fft.ifft(v,axis=2)*Mx)**2; S=f.sum(1)
        for i,p in enumerate(ps):
            A[i]+=np.sum(S**(p/2)); B[:,i]+=np.sum(f**(p/2),axis=(0,2))
    return A,B
if __name__=='__main__':
    for kind in ('one','rand','k^-1/2','cantor','onetau'):
        for N in (64,128):
            a=coef(kind,N); L2=np.sum(np.abs(a)**2); Mt=8*N*N; n=Mt//2; ed=np.linspace(0,n,65).astype(int); J=int(np.log2(N))
            for j in (1,2,3,4,5,6):
                if j>J: continue
                with Pool(8) as P: r=P.map(work,[(N,a,j,ed[i],ed[i+1],Mt) for i in range(64)])
                A=sum(x[0] for x in r)/(n*4*N); B=sum(x[1] for x in r)/(n*4*N)
                out=[]
                for i,p in enumerate(ps):
                    q=p/2; al=.5*min(1/q,1-1/q); l=A[i]**(1/q); fp=B[:,i]**(2/p); rho=fp/fp.sum()
                    mu=min(1,np.convolve(rho,np.ones(3))[1:-1].max() if len(rho)>1 else 1)
                    out.append(f"p={p:.0f}: LHS {l/L2:7.3f} RHS {1+mu**al*fp.sum()/L2:7.3f} ratio {l/(L2+mu**al*fp.sum()):.3f}")
                print(f"{kind:7s} N={N:3d} j={j} | "+" | ".join(out),flush=True)
