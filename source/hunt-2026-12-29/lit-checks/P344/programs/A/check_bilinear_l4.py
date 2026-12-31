# Test of (17) at a=q=2 (even exponent, so the integral is an exact count of solutions of integer equations).
# Caps of width s_*=1 at points of Z^d, phase phi(k)=k^T G k with an integer positive definite G, periodic mean values.
# f=sum_{k in A} a_k e(k.x+phi(k)t), g likewise on B, |a|_2=|b|_2=1 (mass one).  mean |fg|^2 = sum_{(n,t)} |sum_{k1+k2=n, phi(k1)+phi(k2)=t} a_k1 b_k2|^2.
# For fixed b the supremum over a is the squared norm of a matrix; alternate in a and b (complex coefficients = arbitrary translates).
# Claim (17): sup <= C (1 + l^2/(D s_*)).   (l = R radius of A,B; D distance; s_*=1.)
import numpy as np, itertools, sys
rng=np.random.default_rng(2)
def sup(A,B,G,starts=6,it=60):
    A=np.array(A);B=np.array(B); d=A.shape[1]
    ph=lambda K:np.einsum('ni,ij,nj->n',K,G,K)
    S=(A[:,None,:]+B[None,:,:]).reshape(-1,d); T=(ph(A)[:,None]+ph(B)[None,:]).reshape(-1)
    _,idx=np.unique(np.concatenate([S,T[:,None]],1),axis=0,return_inverse=True); idx=idx.reshape(len(A),len(B)); m=idx.max()+1
    best=0.
    for st in range(starts):
        if st==0: b=np.ones(len(B),complex)
        elif st==1: b=(rng.random(len(B))<.3).astype(complex)+1e-9
        else: b=rng.normal(size=len(B))+1j*rng.normal(size=len(B))
        b/=np.linalg.norm(b); a=rng.normal(size=len(A))+1j*rng.normal(size=len(A)); a/=np.linalg.norm(a); old=0
        for _ in range(it):
            for _ in range(4):
                r=np.zeros(m,complex); np.add.at(r,idx.ravel(),(a[:,None]*b[None,:]).ravel()); a=(r[idx]*b.conj()[None,:]).sum(1); a/=np.linalg.norm(a)
            for _ in range(4):
                r=np.zeros(m,complex); np.add.at(r,idx.ravel(),(a[:,None]*b[None,:]).ravel()); b=(r[idx]*a.conj()[:,None]).sum(0); b/=np.linalg.norm(b)
            v=(np.abs(r)**2).sum()
            if abs(v-old)<1e-5*v: break
            old=v
        best=max(best,v)
    return best
def ball(c,R,d,plane=None,B0=1.0):
    P=[np.array(p) for p in itertools.product(range(-R,R+1),repeat=d) if sum(x*x for x in p)<=R*R]
    if plane is not None: P=[p for p in P if np.linalg.norm(p-plane@(plane.T@p))<=B0]
    return [p+np.array(c) for p in P]
G2=np.array([[2,1],[1,3]]); G3=np.array([[2,1,0],[1,3,1],[0,1,2]])
print("d=2, d0=2, G=[[2,1],[1,3]]")
for R in (3,5,8):
    for D in (10*R,10*R+1,3*R*R+7,20*R*R):
        A=ball((0,0),R,2);B=ball((D,1),R,2); v=sup(A,B,G2); print(" R=%2d D=%5d |A|=%4d  1+R^2/D=%.2f  sup>=%.3f  ratio %.2f"%(R,D,len(A),1+R*R/D,v,v/(1+R*R/D)),flush=True)
print("d=2, d0=2, G=I (circles: large symmetric energy possible)")
for R in (3,5,8):
    for D in (10*R,3*R*R+7,20*R*R):
        A=ball((0,0),R,2);B=ball((D,0),R,2); v=sup(A,B,np.eye(2,dtype=int)); print(" R=%2d D=%5d |A|=%4d  1+R^2/D=%.2f  sup>=%.3f  ratio %.2f"%(R,D,len(A),1+R*R/D,v,v/(1+R*R/D)),flush=True)
print("d=3, d0=2 (centres within 1 of a plane not parallel to nabla phi(c')-nabla phi(c)), G 3x3")
n=np.array([1.,2.,2.])/3; Q,_=np.linalg.qr(np.stack([n,[1.,0,0],[0,1.,0]],1)); L=Q[:,1:]
for R in (3,5):
    for m in (10,40):
        c=np.rint(m*R*np.array([2,1,-2])/3).astype(int); D=np.linalg.norm(c)
        A=ball((0,0,0),R,3,L);B=ball(c,R,3,L); v=sup(A,B,G3,4,40); print(" R=%2d D=%6.1f |A|=%4d  1+R^2/D=%.2f  sup>=%.3f  ratio %.2f"%(R,D,len(A),1+R*R/D,v,v/(1+R*R/D)),flush=True)
