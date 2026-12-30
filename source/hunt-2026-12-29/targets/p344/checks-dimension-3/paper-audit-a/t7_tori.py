# Corollary D: try to break it. ratio = int_J int |u|^p / ((|J|+||S^-1||^2) ||a||^p) for p=3.5 (and 3.9), many S, J, a
import numpy as np
rng=np.random.default_rng(4)
def ratio(S,N,T,a_fun,p,ng=None):
    ng=ng or 4*N
    ks=np.arange(-N,N+1); K1,K2=np.meshgrid(ks,ks,indexing='ij'); mask=K1**2+K2**2<=N*N
    a=a_fun(K1,K2)*mask; nrm=np.sqrt((np.abs(a)**2).sum())
    Q=(S[0,0]*K1+S[0,1]*K2)**2+(S[1,0]*K1+S[1,1]*K2)**2
    Qm=Q[mask].max(); nt=int(max(64,min(20000,8*Qm*T))); tot=0
    ts=(rng.random()+np.arange(nt))/nt*T
    A=np.zeros((ng,ng),complex)
    for t in ts:
        A[:]=0; A[K1%ng,K2%ng]=a*np.exp(2j*np.pi*t*Q)
        u=np.fft.ifft2(A)*ng*ng; tot+=(np.abs(u)**p).mean()
    sm=1/np.linalg.svd(S)[1].min()**2
    return tot/nt*T/((T+sm)*nrm**p)
one=lambda K1,K2: np.ones(K1.shape)
def rnd(K1,K2): return rng.normal(size=K1.shape)+1j*rng.normal(size=K1.shape)
def line(K1,K2): return (K1==0)*1.0
def dec(K1,K2): return 1/(1+K1**2+K2**2)**0.5
def two(K1,K2): return np.exp(-(K1**2+K2**2)/4.)+0.2*(np.maximum(abs(K1),abs(K2))>=K1.max()-1)
out=[]
import time; t0=time.time()
for p in (3.5,3.9):
    for name,f in (('1',one),('random',rnd),('line',line),('1/|k|',dec),('two scales',two)):
        best=(0,None)
        for tr in range(14):
            N=int(rng.integers(3,11)); typ=tr%5
            if typ==0: S=np.eye(2)
            elif typ==1: S=np.diag([1,10**rng.uniform(-1.3,0)])
            elif typ==2: S=rng.normal(size=(2,2))
            elif typ==3: S=np.array([[1,0],[0.5,np.sqrt(3)/2]]) if tr%2 else np.array([[1,0.],[0,2**0.25]])
            else: S=np.array([[1,rng.uniform(0,1)],[0,rng.uniform(0.05,1)]])
            sm=1/np.linalg.svd(S)[1].min()**2
            T=sm*10**rng.uniform(-1.5,0.5)
            if 8*np.linalg.norm(S,2)**2*N*N*T>20000: continue
            r=ratio(S,N,T,f,p); 
            if r>best[0]: best=(r,(typ,N,round(T,3)))
        print('p=%.1f a=%-10s max ratio %.3f at %s'%(p,name,best[0],best[1]),flush=True)
print('time',round(time.time()-t0))
