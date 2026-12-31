"""Second derivation of the reflection lemma: for d(R_e N, N2) <= eps, g = sin(theta1) = d(N,N2), v1 in N, u2 in N^perp top singular vectors:
 e is within C eps/g of one of the four lines  cos(th/2) v1 +- sin(th/2) u2 ,  sin(th/2) v1 +- cos(th/2) u2   (theta1 = th).
Random e, N; N2 = small perturbation (size eps) of R_e N; e at a random angle to N, also almost in N, almost orthogonal, or at 45 degrees (g near 1).
Distances are computed as |e-<a,e>a| (stable), not as sqrt(1-<a,e>^2). Evidence only."""
import numpy as np
rng=np.random.default_rng(11)
def orth(A): return np.linalg.qr(A)[0]
def ratio(d,l,eps,phi):
    Q=orth(rng.normal(size=(d,d))); N=Q[:,:l]; Np=Q[:,l:]
    e1=N@rng.normal(size=l); e1/=np.linalg.norm(e1); e2=Np@rng.normal(size=d-l); e2/=np.linalg.norm(e2)
    e=np.cos(phi)*e1+np.sin(phi)*e2
    R=np.eye(d)-2*np.outer(e,e)
    N2=orth(R@N+eps*rng.normal(size=(d,l))*rng.random())
    P,P2=N@N.T,N2@N2.T
    ep=np.linalg.norm(R@P@R-P2,2)
    U,s,Vt=np.linalg.svd((np.eye(d)-P)@P2); g=s[0]; u2=U[:,0]
    _,_,Wt=np.linalg.svd((np.eye(d)-P2)@P); v1=Wt[0]
    th=np.arctan2(g,np.linalg.norm(P@Vt[0]))
    L=[np.cos(th/2)*v1+np.sin(th/2)*u2,np.cos(th/2)*v1-np.sin(th/2)*u2,np.sin(th/2)*v1+np.cos(th/2)*u2,np.sin(th/2)*v1-np.cos(th/2)*u2]
    return min(np.linalg.norm(e-(a@e)*a) for a in L)/((ep+1e-14)/g), (s[1]/(ep+1e-14) if len(s)>1 else 0)
for d in (4,6,8):
    p=(d-2)//2
    for l in (p,p+1):
        m=0; m2=0
        for it in range(40000):
            eps=10**rng.uniform(-9,-2)
            c=rng.integers(4)
            phi={0:rng.uniform(0,np.pi/2),1:10**rng.uniform(-6,0),2:np.pi/2-10**rng.uniform(-6,0),3:np.pi/4+rng.choice([-1,1])*10**rng.uniform(-9,-1)}[int(c)]
            a,b=ratio(d,l,eps,phi); m=max(m,a); m2=max(m2,b)
        print(f"d={d} l={l}: max dist(e, four lines)/(eps/g) = {m:.3f};  max s_2/eps = {m2:.3f} (Weyl: <= 1)")
