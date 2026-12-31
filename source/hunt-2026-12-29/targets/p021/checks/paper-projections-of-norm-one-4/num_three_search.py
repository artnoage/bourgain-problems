# Adversarial search (illustration only): minimise the lower bound V3 of num_three.py over labelled block partitions of the boundary of the strip.
# Coarse model for the search (R=4, K=16, 80 nodes per line, 20 blocks per line), the best partitions are evaluated again with K = 24, 40, 56 on finer grids.
import sys,os,time
os.environ['OMP_NUM_THREADS']='2'
import numpy as np, cvxpy as cp, warnings; warnings.filterwarnings('ignore')
R=4.0; NB=20
def model(K,n):
    x=-R+2*R*(np.arange(n)+.5)/n; k=np.arange(-K,K+1)
    E=np.exp(1j*np.pi*np.outer(x,k)/R); dec=np.exp(-np.pi**2*np.abs(k)/R)
    F=np.vstack([E*np.where(k>=0,1,dec),E*np.where(k>=0,dec,1)]); A,B=F.real,F.imag; d=2*K+1
    u1,v1,u2,v2=[cp.Variable(d) for _ in range(4)]; a=cp.Variable(3)
    re1=A@u1-B@v1; im1=A@v1+B@u1; re2=A@u2-B@v2; im2=A@v2+B@u2
    M=[cp.Parameter(2*n,nonneg=True) for _ in range(3)]
    c=[cp.SOC(np.ones(2*n),cp.vstack([re1,im1])),cp.SOC(np.ones(2*n),cp.vstack([re2,im2]))]
    big=4.0
    c+=[re1+big*(1-M[0])>=a[0],re2-re1+big*(1-M[1])>=a[1],-re2+big*(1-M[2])>=a[2],a<=1.0+0*a+1.0]
    p=cp.Problem(cp.Maximize(cp.sum(a)),c)
    def f(blocks):
        lab=np.repeat(blocks,n//NB)
        for i in range(3): M[i].value=(lab==i+1).astype(float)
        p.solve(solver=cp.CLARABEL); return p.value
    return f
f=model(16,80); rng=np.random.default_rng(1); t0=time.time(); res=[]
starts=[np.r_[np.ones(NB,int),2+(np.arange(NB)%2)],np.r_[1+np.arange(NB)%3,1+(np.arange(NB)+1)%3],rng.integers(1,4,2*NB),rng.integers(1,4,2*NB)]
for s,b in enumerate(starts):
    v=f(b); T=.03
    for it in range(140):
        c=b.copy(); i=rng.integers(0,2*NB); l=rng.integers(1,4); w=rng.integers(1,4); c[i:min(i+w,(i//NB+1)*NB)]=l
        if len(set(c))<3: continue
        vc=f(c)
        if vc<v or rng.random()<np.exp((v-vc)/T): b,v=c,vc
        T*=.98
    res.append((v,b)); print('start',s,'search value %.4f'%v,'labels',''.join(map(str,b[:NB])),''.join(map(str,b[NB:])),'%.0fs'%(time.time()-t0),flush=True)
res.sort(key=lambda t:t[0])
for K,n in ((24,120),(40,200),(56,280)):
    g=model(K,n); print('K=%d:'%K,['%.4f'%g(b) for v,b in res],flush=True)
print('done %.0fs'%(time.time()-t0))
