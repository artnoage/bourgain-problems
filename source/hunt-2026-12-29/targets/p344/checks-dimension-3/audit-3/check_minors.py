# numerical check of B.8, rank 2 -> 3, with small kappa_2: minors of L_1 and size of the O(kappa_2) terms;
# also (S1): third minor {i,3} is O(kappa_2) (not needed), ||L_1||.
import numpy as np
rng=np.random.default_rng(0)
def run(kap, b, n=2000):
    worst=1e9; dev=0; nm=0; third=0
    for _ in range(n):
        th=rng.uniform(0,2*np.pi); eh=np.array([np.cos(th),np.sin(th)]); ep=np.array([-eh[1],eh[0]])
        L=np.array([-np.sqrt(b)*eh, np.sqrt(b)*eh, ep]); B=L@L.T
        i=rng.integers(0,2); k=1-i
        R=rng.uniform(0,1)*kap
        g=[rng.normal(size=3) for _ in range(2)]
        g=[kap*v/np.linalg.norm(v)*rng.uniform(0,1) for v in g]
        d0=np.array([rng.uniform(-3,3),rng.uniform(-3,3),rng.choice([-1,1])*rng.uniform(0.2,3)])
        N0=np.eye(3)
        for q in range(2): N0[q]+=2*g[q]
        D=np.eye(3); D[i,i]=R
        U=np.linalg.inv(N0)@D
        H=np.eye(3); H[2]=np.eye(3)[i]+2*U.T@B@d0
        L1=np.linalg.inv(H).T@U.T@L
        m1=abs(np.linalg.det(L1[[i,k]])); m2=abs(np.linalg.det(L1[[k,2]])); m3=abs(np.linalg.det(L1[[i,2]]))
        tgt=np.sqrt(b)/abs(H[2,2])
        dev=max(dev,abs(m1-tgt),abs(m2-tgt)); worst=min(worst,m1/tgt,m2/tgt); nm=max(nm,np.linalg.norm(L1,2)); third=max(third,m3)
    return dev/kap, worst, nm, third/kap
for b in (0.3,0.05,0.01):
    for kap in (1e-2,1e-3,1e-4,1e-5):
        print("b=%.2f kappa2=%.0e  dev/kappa=%.2f  worst ratio=%.3f  ||L1||<=%.2f  minor(i,3)/kappa<=%.2f"%((b,kap)+run(kap,b)))
