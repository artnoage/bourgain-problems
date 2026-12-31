"""Point (g), explicit measures nu with ALL nontrivial coefficients small and int p dnu >= c |p|_inf, for non-Sidon sets over F_2.
(1) subspaces: q(x,y)=(-1)^{x.y} on F_2^{2h}, dsigma=(1+q)/(1+2^-h), p=q-2^-h (spectrum in U minus 0).
(2) sum sets {e_i+f_j}: x uniform in {1,-1}^h, y_j = eta_j sgn((A^T x)_j), eta_j=1 with prob. 3/4 and -1 with prob. 1/4, A Hadamard,
    p=h^{-3/2} sum a_ij x_i y_j, |p|_inf<=1.
(3) the same with a D-regular bipartite graph in place of the complete one: |Lambda cap W|=(D/2) dim W."""
import numpy as np, itertools, math
from scipy.linalg import hadamard
rng=np.random.default_rng(8)
def fwht(a):
    a=a.astype(float).copy(); h=1; n=a.shape[-1]
    while h<n:
        a=a.reshape(a.shape[0],-1,2,h); a=np.stack([a[:,:,0]+a[:,:,1],a[:,:,0]-a[:,:,1]],2).reshape(a.shape[0],-1); h*=2
    return a/n
for h in (1,2,3,4,5,6):
    n=2**h; X=np.array(list(itertools.product((0,1),repeat=h))); q=1-2*((X@X.T)%2); q=q.reshape(1,-1).astype(float)
    s=(1+q)/(1+2.**-h); c=fwht(s)[0]; p=q-2.**-h; ph=fwht(p)[0]
    print(f"(1) h={h}: mass {c[0]:.6f}, max nontrivial coefficient {abs(c[1:]).max():.4f}, p^(0)={ph[0]:.1e}, int p dsigma/|p| = {(p*s).mean()/abs(p).max():.4f} = (1-2^-h)/(1+2^-h) = {(1-2.**-h)/(1+2.**-h):.4f}")
def paley(q):
    qr={x*x%q for x in range(1,q)}; chi=lambda a:0 if a%q==0 else (1 if a%q in qr else -1)
    H=np.ones((q+1,q+1)); H[1:,1:]=[[chi(i-j)+(i==j) for j in range(q)] for i in range(q)]; H[1:,0]=-1
    assert np.allclose(H@H.T,(q+1)*np.eye(q+1)); return H
def test(A,name,rmax=3):
    h=A.shape[0]; N=2**h; bits=((np.arange(N)[:,None]>>np.arange(h))&1); X=1-2*bits.astype(np.int8)
    B=X.astype(np.int32)@A.astype(np.int32); sg=np.sign(B).astype(float)      # sgn(0)=0: a fair coin
    mx=0
    for r in range(1,rmax+1):
        for R in itertools.combinations(range(h),r):
            mx=max(mx,abs(fwht((.5**r*np.prod(sg[:,R],axis=1))[None,:])).max())
    mx=max(mx,.5**(rmax+1))                               # |R|>rmax: trivial bound 2^-|R|
    op=np.linalg.norm(A,2); val=.5*np.abs(B).mean(0).sum(); d=(A!=0).sum()/(2*h)
    print(f"{name} h={h}: |A|/dim W={d:.1f}, all nontrivial coefficients <= {mx:.3f}, int p dsigma >= {val/(h*op):.3f} |p|_inf   (using |p|_inf <= h*||A||_op)")
for A in (hadamard(4),hadamard(8),paley(11),hadamard(16)): test(A,"(2)")
for h,D in ((12,4),(14,6),(16,8)):
    A=np.zeros((h,h))
    best=None
    for _ in range(200):
        P=np.zeros((h,h)); sh=rng.choice(h,D,replace=False)
        for s in sh: P[np.arange(h),(np.arange(h)+s)%h]=rng.choice([-1,1],h)
        o=np.linalg.norm(P,2)
        if best is None or o<best[0]: best=(o,P)
    test(best[1],"(3)")
