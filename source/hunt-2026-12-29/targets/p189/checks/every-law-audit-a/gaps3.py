# Prop B: enumeration of ALL 2^n Bernoulli potentials: exact law (p=1/2) of the smallest gap (double precision, gaps are >> 1e-13)
import numpy as np, itertools, sys
def allgaps(n,vals):
    out=np.empty(2**n); B=2**15
    base=np.zeros((n,n)); i=np.arange(n-1); base[i,i+1]=1; base[i+1,i]=1
    for s in range(0,2**n,B):
        m=np.arange(s,min(s+B,2**n)); bits=(m[:,None]>>np.arange(n))&1
        V=np.where(bits==1,vals[1],vals[0]).astype(float)
        H=np.broadcast_to(base,(len(m),n,n)).copy(); H[:,np.arange(n),np.arange(n)]=V
        w=np.linalg.eigvalsh(H); out[m]=np.diff(w,axis=1).min(axis=1)
    return out
for vals in ((0,1),(-1,1),(0,2),(-2,2)):
    for n in (8,10,12,14,16,18):
        g=allgaps(n,vals); k=int(np.argmin(g)); V=''.join(str((k>>j)&1) for j in range(n))
        qs=[np.quantile(g,p) for p in (0.5,0.1,0.01,0.001)]
        print("V in %-7s n=%2d min gap over all potentials %.2e (n^-%.2f) at %s; share with gap<n^-4: %.5f, <n^-5: %.6f; quantiles 50%% %.1e 10%% %.1e 1%% %.1e 0.1%% %.1e"%(vals,n,g[k],-np.log(g[k])/np.log(n),V,(g<n**-4.).mean(),(g<n**-5.).mean(),*qs),flush=True)
