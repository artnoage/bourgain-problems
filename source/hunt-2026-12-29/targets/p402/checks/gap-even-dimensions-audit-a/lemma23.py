"""Lemma 2.3, d=2 (M=128) : boxes with very different sides, sides equal to rho, H singular or not; nu, P = uniform on the box, or random
subsets of cells with density >= 1/4, or phases adapted to H (worst case for given moduli is a bounded function: we also test
|int int e(..) a(zeta) b(u)| with unimodular a,b found by alternating maximisation, which is what the proof bounds). Evidence only."""
import numpy as np
rng=np.random.default_rng(3); M=128.; rho=1/M
def box(r,O):
    ax=[(np.arange(max(1,int(np.ceil(2*ri/rho))))+.5)*rho-ri if ri>rho else np.array([0.]) for ri in r]
    g=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,2)
    return g@O.T
worst=0; worst_a=0
for it in range(260):
    r=np.maximum(rho,.5*M**-rng.choice([0,.25,.5,.75,1.],2)); s=np.maximum(rho,.5*M**-rng.choice([0,.25,.5,.75,1.],2))
    O1=np.linalg.qr(rng.normal(size=(2,2)))[0]; O2=np.linalg.qr(rng.normal(size=(2,2)))[0]
    if rng.random()<.5: O1=O2=np.eye(2)
    H=rng.normal(size=(2,2))
    c=rng.random()
    if c<.3: H=np.outer(rng.normal(size=2),rng.normal(size=2))
    elif c<.6: H=O1@np.diag([M**-rng.uniform(0,1),M**-rng.uniform(0,1)])@O2.T
    H/=max(1,np.linalg.norm(H,2))
    Z=box(r,O1); U=box(s,O2)
    if len(Z)*len(U)>6e7: continue
    h=np.abs(np.sum((O1.T@H@O2)*0,0)).sum()
    A=O1.T@H@O2; HB=max(abs(sum(A[i,l]*e1[i]*r[i]*e2[l]*s[l] for i in range(2) for l in range(2))) for e1 in ((1,1),(1,-1)) for e2 in ((1,1),(1,-1)))
    K=np.exp(1j*M*(Z@H@U.T)).astype(np.complex64)
    bd=(1+M*HB)**-.5
    keepZ=rng.random(len(Z))<rng.uniform(.25,1); keepU=rng.random(len(U))<rng.uniform(.25,1)
    if keepZ.sum()==0 or keepU.sum()==0: continue
    worst=max(worst,abs(K[np.ix_(keepZ,keepU)].mean())/bd,abs(K.mean())/bd)
    b=np.exp(2j*np.pi*rng.random(len(U)))
    for _ in range(25):
        a=K@b; a=np.conj(a)/np.maximum(abs(a),1e-9); b=a@K; b=np.conj(b)/np.maximum(abs(b),1e-9)
    worst_a=max(worst_a,abs(a@K@b)/len(Z)/len(U)/bd)
print(f"Lemma 2.3: |I|/(1+M|H|_BB)^(-1/2) <= {worst:.2f} (nu,P uniform or random dense subsets); with adapted unimodular weights <= {worst_a:.2f}")
