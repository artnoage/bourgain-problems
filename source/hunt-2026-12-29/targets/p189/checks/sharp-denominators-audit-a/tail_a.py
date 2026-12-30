# tails for Theorem A(a) and Lemma 3: P(dist(0,spec L)<=s) and P(min_c max_x|sum c_i phi_i(x)^2|/|c|_2 < theta) for small N
# (for the second one the smallest singular value sigma of (phi_i(x)^2) is used: sigma/sqrt(N) <= min_c max_x <= sigma)
import numpy as np, sys, math, time
rng=np.random.default_rng(4242)
def cant(ratio):
    # Cantor law with ratio r: V=(1-r) sum r^k d_k, alpha=log2/log(1/r)
    def f(size):
        K=int(math.ceil(45/math.log2(1/ratio)))
        d=rng.integers(0,2,size=(K,)+size).astype(float)
        p=(1-ratio)*ratio**np.arange(K)
        return np.tensordot(p,d,axes=(0,0))
    return f
laws=[('uniform',1.0,lambda size: rng.random(size)),('cantor1/3',math.log(2)/math.log(3),cant(1/3)),('cantor1/4',0.5,cant(1/4)),('cantor1/16',0.25,cant(1/16))]
def Lbatch(V,b):
    S,N=V.shape; pts=[(a,c) for a in range(1,N+1) for c in range(1,a)]; idx={p:i for i,p in enumerate(pts)}; n=len(pts)
    M=np.zeros((S,n,n))
    for (a,c),i in idx.items():
        M[:,i,i]=V[:,a-1]-V[:,c-1]
        if (a+1,c) in idx: j=idx[(a+1,c)]; M[:,i,j]=M[:,j,i]=b[a-1]
        if (a,c+1) in idx: j=idx[(a,c+1)]; M[:,i,j]=M[:,j,i]=-b[c-1]
    return M
def Jbatch(V,b):
    S,N=V.shape; M=np.zeros((S,N,N))
    for i in range(N):
        M[:,i,i]=V[:,i]
        if i+1<N: M[:,i,i+1]=M[:,i+1,i]=b[i]
    return M
ss=[1e-1,3e-2,1e-2,3e-3,1e-3,3e-4,1e-4,3e-5]
for N,S in [(2,2000000),(3,2000000),(4,1000000),(5,600000),(7,200000)]:
    for bname,b in [('b=1',np.ones(N-1)),('b=0.1',0.1*np.ones(N-1))]:
        for name,al,f in laws:
            dist=[];sig=[]
            left=S
            while left>0:
                k=min(left,50000); left-=k
                V=f((k,N))
                dist.append(np.abs(np.linalg.eigvalsh(Lbatch(V,b))).min(axis=1))
                w,U=np.linalg.eigh(Jbatch(V,b))
                A=U**2; G=np.einsum('kxi,kxj->kij',A,A)
                sig.append(np.sqrt(np.clip(np.linalg.eigvalsh(G)[:,0],0,None)))
            dist=np.concatenate(dist); sig=np.concatenate(sig)
            r1=[np.mean(dist<=s)/s**al for s in ss]; r2=[np.mean(sig<=s)/s**al for s in ss]
            print('N=%d %-5s %-10s alpha=%.3f  Lemma 3: P/s^alpha = %s | (a): P/theta^alpha = %s'%(N,bname,name,al,' '.join('%.2f'%z for z in r1),' '.join('%.2f'%z for z in r2)),flush=True)
