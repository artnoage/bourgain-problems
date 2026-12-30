# Test of Theorem 6(b) in the special case phi=1/2, f=u*delta_0, E=0 (0 in the allowed set, so u!=0 is not small).
# Commutator form: hA-Ah+u*Pi(A)=0. For real A in l^2 and h with simple pure point spectrum: D=Pi(A) satisfies |D|^2=-u*sum_{i!=j} D_ij^2/(e_i-e_j)=0,
# so A=sum_j a_j psi_j psi_j^T with sum_j a_j |psi_j(n)|^2=0 for all n. So a zero mode exists iff the matrix Q_{jn}=|psi_j(n)|^2 has a kernel (on the left).
# (1) smallest singular value of Q for boxes [-N,N] and random theta_1, compared with min_p ||2 theta_1+p omega||.
# (2) exact symmetry 2 theta_1+p omega=0: parity-adapted eigenfunctions; all |psi_j|^2 are even about p/2, so the rank of Q is at most half of the size.
# (3) for p odd psi(n1,n2)=(-1)^{n2} delta_{n1+n2,p} is an exact bounded solution at E=0, for every u. So "a.e. theta_1" is necessary in (b).
import numpy as np
om=(np.sqrt(5)-1)/2
rng=np.random.default_rng(1)
def h1(lam,th,n):
    m=len(n)
    return np.diag(np.cos(2*np.pi*(th+n*om)))+(np.diag(np.ones(m-1),1)+np.diag(np.ones(m-1),-1))/lam
def Q(lam,th,N):
    e,v=np.linalg.eigh(h1(lam,th,np.arange(-N,N+1)))
    return (v**2).T
worst=1e9
for lam in (5.,20.):
    print('lambda=',lam)
    for th in list(rng.uniform(size=4)):
        out=[]
        for N in (50,100,200,400,800):
            s=np.linalg.svd(Q(lam,th,N),compute_uv=False)
            p=np.arange(-2*N,2*N+1); x=2*th+p*om; d=np.min(np.abs(x-np.round(x))); worst=min(worst,s[-1]/d)
            out.append('%.1e/%.1e'%(s[-1],d))
        print('  theta=%.4f  sigma_min / min_p||2theta+p om||  N=50,100,200,400,800: '%th,'  '.join(out))
print('smallest ratio sigma_min/min_p||2theta+p om||: %.1f'%worst)

for lam in (5.,20.):
    for p in (0,1,7):
        th=-p*om/2; N=60; n=np.arange(p-N,N+1) if p else np.arange(-N,N+1); m=len(n)        # box symmetric about p/2
        h=h1(lam,th,n); S=np.eye(m)[::-1]
        assert np.max(np.abs(S@h@S-h))<1e-12
        w,V=np.linalg.eigh(S); rows=[]
        for sg in (-1,1):
            B=V[:,np.abs(w-sg)<1e-9]; e,c=np.linalg.eigh(B.T@h@B); rows.append(((B@c)**2).T)
        s=np.linalg.svd(np.vstack(rows),compute_uv=False)
        print('exact symmetry p=%d lambda=%g: size %d, rank of Q %d'%(p,lam,m,int(np.sum(s>1e-10))))

lam=20.; L=12
for p in (1,-3,2):
    th=-p*om/2; th2=th+.5; res={}
    for u in (0.,7.,14.):
        psi=lambda a,b: (-1.)**b*(a+b==p); r=0.
        for a in range(-L,L+1):
            for b in range(-L,L+1):
                V=lam*np.cos(2*np.pi*(th+a*om))+lam*np.cos(2*np.pi*(th2+b*om))+u*(a==b)
                r=max(r,abs(psi(a+1,b)+psi(a-1,b)+psi(a,b+1)+psi(a,b-1)+V*psi(a,b)))
        res[u]=r
    print('p=%d: max |H psi| for psi=(-1)^{n2} delta_{n1+n2,p}, u=0,7,14:'%p,['%.1e'%res[u] for u in res])
