"""check6: identities and inequalities of Sections 10 and 11 on random examples.
(a) (10.1) cut formula, (b) end-port identities (10.3), (c) Lemma 10.1 (Monte Carlo, uniform density),
(d) G_[1,N](1,N) = -P_N^{-1} (proof of Lemma 10.2), (e) flux inequality 11.7 for random sets, (f) 10.5: ||T||<1."""
import numpy as np
rng=np.random.default_rng(11)
def strip(L,W,diag):
    n=L*W; M=np.diag(np.asarray(diag,complex)); ix=lambda a,b:a*W+b%W
    for a in range(L):
        for b in range(W):
            M[ix(a,b),ix(a,b+1)]+=1; M[ix(a,b+1),ix(a,b)]+=1
            if a+1<L: M[ix(a,b),ix(a+1,b)]+=1; M[ix(a+1,b),ix(a,b)]+=1
    return M
W=4; E=0.7
err=[0]*6
for tr in range(50):
    L=9; s=4
    V=rng.normal(size=L*W)*2; pas=1j*rng.random(L*W)*(rng.random(L*W)<.2); pas[s*W:(s+1)*W]=0
    M=strip(L,W,V-E-pas); G=np.linalg.inv(M)
    Gl=np.linalg.inv(M[:s*W,:s*W]); Gr=np.linalg.inv(M[(s+1)*W:,(s+1)*W:])
    lhs=G[:s*W,(s+1)*W:]; rhs=Gl[:,(s-1)*W:s*W]@G[s*W:(s+1)*W,s*W:(s+1)*W]@Gr[:W,:]
    err[0]=max(err[0],np.abs(lhs-rhs).max()/np.abs(lhs).max())
    e1=np.zeros(L*W); e1[:W]=1; eM=np.zeros(L*W); eM[-W:]=1
    cc=np.linalg.inv(M); co=np.linalg.inv(M-1j*np.diag(eM)); oo=np.linalg.inv(M-1j*np.diag(e1+eM))
    I=np.eye(W); a=slice(0,W); b=slice((L-1)*W,L*W)
    err[1]=max(err[1],np.abs(co[a,b]-(I-1j*co[a,a])@oo[a,b]).max()/np.abs(co[a,b]).max(),np.abs(cc[a,b]-co[a,b]@(I-1j*cc[b,b])).max()/np.abs(cc[a,b]).max())
    # (d)
    M0=strip(L,W,V-E).real; G0=np.linalg.inv(M0)
    AW=np.roll(I,1,0)+np.roll(I,-1,0)
    u0=np.zeros((W,W)); u1=np.eye(W)
    for n in range(L):
        u0,u1=u1,(np.diag(E-V[n*W:(n+1)*W])-AW)@u1-u0
    err[2]=max(err[2],np.abs(G0[a,b]+np.linalg.inv(u1)).max()/np.abs(G0[a,b]).max())
    # (e) flux
    j=rng.integers(W); D=np.zeros(L*W,bool); D[:W]=True; D|=rng.random(L*W)<.5; D[-W:]=False
    u=oo[:,j]; J=np.sum(np.abs(u[-W:])**2)
    adj=(np.abs(M-np.diag(np.diag(M)))>0)
    bnd=0.5*sum(abs(u[y])**2+abs(u[z])**2 for y in range(L*W) if D[y] for z in np.where(adj[y])[0] if not D[z])
    err[3]=max(err[3],J/bnd)
    # (f)
    U=np.abs(rng.normal(size=L*W))*(rng.random(L*W)<.5); Dg=np.diag(4+U); A=strip(L,W,np.zeros(L*W)).real
    lam=min(np.linalg.eigvalsh(Dg-A).min(),np.linalg.eigvalsh(Dg+A).min())
    T=np.linalg.norm(np.diag((4+U)**-.5)@A@np.diag((4+U)**-.5),2)
    err[4]=max(err[4],T)
print("(a) cut formula rel.err %.1e  (b) end ports rel.err %.1e  (d) transfer matrix rel.err %.1e"%tuple(err[:3]))
print("(e) max J/bound = %.3f (must be <=1)   (f) max ||T|| = %.4f (must be <1)"%(err[3],err[4]))
# (c) density uniform on [0,1]: ||rho||=1
worst=0
for tr in range(300):
    a,e=[rng.uniform(-.5,1.5)+1j*10**rng.uniform(-6,0) for _ in range(2)]
    im=np.sqrt(a.imag*e.imag); b=10**rng.uniform(-3,1)*rng.choice([-1,1])+1j*rng.uniform(-1,1)*im
    X=rng.random(200000); Y=rng.random(200000)
    G=np.abs(b/((X-a)*(Y-e)-b*b))
    for s in [2,5,10,50,200]:
        worst=max(worst,s*np.mean(G>=s))
print("(c) max s*P(|G_xy|>=s)/||rho|| = %.2f (bound 8)"%worst)
