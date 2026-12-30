# Sanity test of the construction in Section 9 with small A (evidence only).
import numpy as np, itertools, sys
rng=np.random.default_rng(1)
def lip(F,rho):            # F: (..., M) ; max |F(x)-F(y)|/rho
    M=rho.shape[0]; iu=np.triu_indices(M,1)
    d=np.abs(F[...,iu[0]]-F[...,iu[1]])/rho[iu]
    return d.max(axis=-1)
def lipvec(f,rho):         # f: (M,n)
    M=rho.shape[0]; iu=np.triu_indices(M,1)
    return (np.sqrt(((f[iu[0]]-f[iu[1]])**2).sum(1))/rho[iu]).max()
def first_approx(f,rho,A,Xi):
    G=Xi@f.T               # (#xi, M)
    M=rho.shape[0]
    Fp=np.empty_like(G); bad=np.zeros(M)
    for a in range(G.shape[0]):
        g=G[a]
        D=np.abs(g[:,None]-g[None,:])
        S=np.all(D<=A*rho+1e-12,axis=1)
        bad+=~S
        if S.any():
            F0=(g[S][None,:]+A*rho[:,S]).min(axis=1)
        else: F0=np.zeros(M)
        Fp[a]=F0-F0[0]
    h=(Xi[:,:,None]*Fp[:,None,:]).mean(0).T   # (M,n)
    return Fp,h,bad/G.shape[0],G
def run(name,f,rho,A,Xi,J=60):
    f=f-f[0]; f=f/lipvec(f,rho)
    fj=f.copy(); F=np.zeros((Xi.shape[0],rho.shape[0])); 
    G=Xi@f.T; LG=lip(G,rho)
    worst=0
    for j in range(J):
        Fp,h,bad,_=first_approx(fj,rho,A,Xi)
        q=lipvec(fj-h,rho); worst=max(worst,q)
        if j==0: print(name,'A=%.2f'%A,'Lip G_xi max %.3f mean %.3f'%(LG.max(),LG.mean()),'max P(x not in S)=%.3f'%bad.max(),'Lip(f-h)=%.3f'%q)
        if q>0.5+1e-9: print('   contraction 1/2 fails at step',j,'q=%.3f'%q); return
        F+=2.0**(-j)*Fp; fj=2*(fj-h)
    err=np.abs((Xi[:,:,None]*F[:,None,:]).mean(0).T-f).max()
    print('   worst contraction %.3f'%worst,' sup_xi Lip(F_xi)=%.3f'%lip(F,rho).max(),' 2A=%.2f'%(2*A),' max|E[xi F]-f|=%.2e'%err)
def signs(n): return np.array(list(itertools.product([-1.,1.],repeat=n)))
# example after Theorem 5
for n in (4,6,8):
    Xi=signs(n); inc=Xi/np.sqrt(n); inc=inc[rng.permutation(len(inc))]
    f=np.vstack([np.zeros(n),np.cumsum(inc,axis=0)]); t=np.arange(2**n+1.)
    rho=np.abs(t[:,None]-t[None,:])
    for A in (1.2,1.5,2.0,2.5): run('line n=%d'%n,f,rho,A,Xi)
# grid, multi-scale Fourier map
m=11; P=np.array([(a,b) for a in range(m+1) for b in range(m+1)],float)
rho=np.sqrt(((P[:,None]-P[None])**2).sum(-1))
ks=[(1,0),(0,1),(1,1),(2,0),(0,2),(2,1),(1,2),(3,0),(0,3),(3,3)]
for trial in range(2):
    ph=rng.uniform(0,2*np.pi,len(ks))
    f=np.stack([np.cos(2*np.pi*(P@np.array(k))/(m+1)+p)/np.hypot(*k) for k,p in zip(ks,ph)],1)
    for A in (1.2,1.6,2.0,2.5): run('grid n=%d'%len(ks),f,rho,A,signs(len(ks)))
