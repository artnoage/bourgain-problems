# DFT on (Z_N)^2, N=4^k. X = digits in E (all of Z_4^2 but one hole; X contains horizontal lines), Y = digits in D0 u D1,
# D0={0}xZ_4 (vertical line, "circular digit"), D1 = off-line digits. Z_alpha = frequencies with at least alpha*k digits in D1,
# the positions depend on the point. Norm of 1_X F 1_Z by power iteration (alpha=0 gives norm 1: orthogonal lines).
import numpy as np, itertools, sys
from scipy import fft
def digits_mask(k,E):
    N=4**k; idx=np.arange(N); ok=np.ones((N,N),bool); cnt=np.zeros((N,N),np.int8)
    return N,idx
def build(k,E,D1):
    N=4**k; a=np.arange(N)
    X=np.ones((N,N),bool); Y=np.ones((N,N),bool); cnt=np.zeros((N,N),np.int8)
    Em=np.zeros((4,4),bool); 
    for e in E: Em[e]=True
    D1m=np.zeros((4,4),bool)
    for d in D1: D1m[d]=True
    D0m=np.zeros((4,4),bool); D0m[0,:]=True
    for j in range(k):
        dj=(a//4**j)%4
        X&=Em[dj[:,None],dj[None,:]]
        o=D1m[dj[:,None],dj[None,:]]; l=D0m[dj[:,None],dj[None,:]]
        Y&=(o|l); cnt+=o
    return N,X,Y,cnt
def norm(X,Z,N,iters=400,tol=1e-6,seed=0):
    rng=np.random.default_rng(seed); v=np.zeros((N,N),np.complex64); m=Z.sum()
    v[Z]=rng.normal(size=m)+1j*rng.normal(size=m); v/=np.linalg.norm(v); s=0
    for it in range(iters):
        u=fft.fft2(v,norm='ortho',workers=8); u[~X]=0; w=fft.ifft2(u,norm='ortho',workers=8); w[~Z]=0
        s2=np.linalg.norm(w); v=w/s2
        if abs(s2-s)<tol*s2: break
        s=s2
    return np.sqrt(s2),it
full=[(i,j) for i in range(4) for j in range(4)]
for name,E,D1 in [('E=all but (1,2), D1={(2,1)}',[e for e in full if e!=(1,2)],[(2,1)]),
                  ('E=all but (1,2),(3,1), D1={(2,1),(3,3),(1,0)}',[e for e in full if e not in [(1,2),(3,1)]],[(2,1),(3,3),(1,0)])]:
    print(name)
    for num,den in [(0,1),(1,2),(1,1)]:
        out=[]
        for k in [2,4,6] if num else [2,4]:
            N,X,Y,cnt=build(k,E,D1); Z=Y&(cnt*den>=num*k)
            n,it=norm(X,Z,N); out.append((k,round(float(n),4)))
        r=[round(float((out[i+1][1]/out[i][1])**(1/2)),4) for i in range(len(out)-1)]
        print('  alpha=%d/%d: (k,norm)='%(num,den),out,' factor per level:',r)
