"""Lemma 3.2 for the real parameters.  Annihilator of M = { (p0,p1): p0 B1 = p1 B0 on J^c }; must be 1-dimensional (mu const)."""
import numpy as np, random, time, sys
from sec3_transport import field
def rank_mod(A,q):
    A=A.copy()%q; m,n=A.shape; rk=0
    for c in range(n):
        nz=np.nonzero(A[rk:,c])[0]
        if len(nz)==0: continue
        p=rk+nz[0]
        if p!=rk: A[[rk,p]]=A[[p,rk]]
        A[rk,c:]=A[rk,c:]*pow(int(A[rk,c]),q-2,q)%q
        f=A[rk+1:,c].copy(); idx=np.nonzero(f)[0]
        A[rk+1+idx,c:]=(A[rk+1+idx,c:]-f[idx,None]*A[rk,c:][None,:])%q
        rk+=1
        if rk==m: break
    return rk
def run(P,s,J,seed=0):
    rng=random.Random(seed); q,z=field(3*P); pw=np.ones(3*P,dtype=np.int64)
    for i in range(1,3*P): pw[i]=pw[i-1]*z%q
    J=sorted(set(J)); g=rng.sample(range(P),2*s-len(J)); Z=[3*j for j in J]+[3*a+1 for a in g]
    x=np.arange(P); B0=pw[(-3*x*s)%(3*P)].copy(); B1=pw[(-6*x*s)%(3*P)].copy()
    for zz in Z:
        B0=B0*((pw[3*x%(3*P)]-pw[zz])%q)%q; B1=B1*((pw[6*x%(3*P)]-pw[2*zz%(3*P)])%q)%q
    assert list(np.where(B0==0)[0])==J and list(np.where(B1==0)[0])==J
    Jc=np.array([a for a in range(P) if a not in set(J)]); r=np.arange(-s,s+1)
    A=np.concatenate([pw[(3*np.outer(Jc,r))%(3*P)]*B1[Jc][:,None]%q, (-pw[(6*np.outer(Jc,r))%(3*P)]*B0[Jc][:,None])%q],axis=1)
    return A.shape[1]-rank_mod(A,q)
rng=random.Random(11)
for P,s in ((2187,136),(6561,410)):
    for name,J in (('empty',[]),('4 random',rng.sample(range(P),4)),('2s consecutive',range(2*s)),('2s random',rng.sample(range(P),2*s)),('coset-like',[ (P//9)*i for i in range(9)])):
        t=time.time(); d=run(P,s,J); print(P,s,name,'dim of annihilator =',d,'(must be 1)',round(time.time()-t,1),'s',flush=True)
