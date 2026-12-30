# Test of the zero count (8.1) with n=2r in the situation of Lemma 25.5: T(s)=T0+u(s)T1, so zeros of det T, det That are generalized eigenvalues (exact arithmetic in mp).
import numpy as np
from mpmath import mp, mpf, matrix, eig, lu_solve, eigsy, sqrt, svd_r
import random
mp.dps=50
def trial(seed,nf,nc,r,eta,E,pos=None):
    rng=np.random.default_rng(seed)
    g=rng.uniform(.3,1,nf)*rng.choice([-1,1],nf) if pos is None else rng.uniform(.3,1,nf)*pos
    # Qc0: r eigenvalues in [-eta,eta] of tiny size, others >eta
    small=rng.uniform(-1,1,r)*10.**rng.uniform(-9,-2,r)*eta
    big=rng.uniform(2*eta,1,nc-r)*rng.choice([-1,1],nc-r)
    U=np.eye(nc)                                          # F_1 = first r coordinates
    T0=np.zeros((nf+nc,nf+nc)); T0[:nf,:nf]=-E*np.eye(nf); T0[nf:,nf:]=np.diag(np.concatenate([small,big]))
    T1=np.zeros_like(T0); T1[:nf,:nf]=np.diag(g); X=rng.normal(size=(nf,nc))/np.sqrt(nf+nc); T1[:nf,nf:]=X; T1[nf:,:nf]=X.T
    Y=rng.normal(size=(nc,nc))/np.sqrt(nc); T1[nf:,nf:]=(Y+Y.T)/2
    def zeros(idx):
        A=matrix(T0[np.ix_(idx,idx)].tolist()); B=matrix(T1[np.ix_(idx,idx)].tolist())
        M=-(B**-1)*A
        ev=eig(M,left=False,right=False)
        return [complex(z) for z in ev]
    allidx=list(range(nf+nc)); hat=[i for i in allidx if not nf<=i<nf+r]
    return zeros(allidx),zeros(hat),g
bad=0;worst=-99;nonreal=0
for seed in range(400):
    rng=random.Random(seed); nf=rng.randint(2,7); r=rng.randint(1,3); nc=r+rng.randint(1,4); eta=0.05; E=rng.choice([-1,1])*10.**rng.uniform(-11,-7)
    zf,zg,g=trial(seed,nf,nc,r,eta,E)
    C=1.0; us=np.sqrt(eta*abs(E)/52/5)
    rg=[z.real for z in zg if abs(z)<1e-3]; nonreal+=sum(abs(z.imag)>1e-20*0+1e-14*abs(z) for z in zg if abs(z)<1e-3)
    assert len(rg)==nf,(len(rg),nf)
    assert max(abs(x) for x in rg)<us
    rf=sorted(z.real for z in zf if abs(z)<1e-3 and abs(z.imag)<1e-14*abs(z))
    rg.sort()
    for i in range(len(rg)):
        for j in range(i,len(rg)):
            G=j-i+1; F=sum(rg[i]*(1-1e-12*np.sign(rg[i]))<=x<=rg[j]*(1+1e-12*np.sign(rg[j])) for x in rf)
            d=G-F; worst=max(worst,d-2*r); bad+=d>2*r
            if d>r and seed<400: pass
print('violations of (8.1) with n=2r:',bad,' max(#g-#f-2r)=',worst,' nonreal zeros of g near 0:',nonreal)
# largest defect relative to r
from collections import Counter
cnt=Counter()
for seed in range(400):
    rng=random.Random(seed); nf=rng.randint(2,7); r=rng.randint(1,3); nc=r+rng.randint(1,4); eta=0.05; E=rng.choice([-1,1])*10.**rng.uniform(-11,-7)
    zf,zg,g=trial(seed,nf,nc,r,eta,E)
    rf=sorted(z.real for z in zf if abs(z)<1e-3 and abs(z.imag)<1e-14*abs(z)); rg=sorted(z.real for z in zg if abs(z)<1e-3)
    m=0
    for i in range(len(rg)):
        for j in range(i,len(rg)):
            m=max(m,j-i+1-sum(rg[i]<=x<=rg[j] for x in rf))
    cnt[(r,m)]+=1
print('(r, max defect): count',dict(sorted(cnt.items())))
