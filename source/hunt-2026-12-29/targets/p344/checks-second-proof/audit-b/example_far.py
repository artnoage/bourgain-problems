# Example of Section 8 with a far index k of fixed small size: the frequencies of wave k fill the hyperplane {z_k ~ 0}.
# A slab |D.g - a| <= r with |D - e_l| <= kappa_1 (l != k) has mass ~ r / |tangential part of B D|, so M_kl is unchanged
# if the length of the part of B D orthogonal to e_k is bounded below. Minimum over random systems (1,1 among the C's).
import numpy as np
rng=np.random.default_rng(11)
for n in (3,4,5,6):
    for ck in (0.0,1e-3,1e-2):
        worst=9
        for _ in range(4000):
            v=rng.choice([0.0,1e-3,1.0,-1.0],size=n); v=np.where(v<0,rng.uniform(0,1,size=n),v)
            k,a,b_=rng.choice(n,3,replace=False); v[k]=ck; v[a]=v[b_]=1
            Q,_r=np.linalg.qr(np.column_stack([v/np.linalg.norm(v),rng.normal(size=(n,n-1))])); P=Q[:,1:]
            O,_r=np.linalg.qr(rng.normal(size=(n-1,n-1)))
            B=P@O@np.diag(np.exp(rng.uniform(-1,1,size=n-1)))@O.T@P.T
            for l in range(n):
                if l==k: continue
                for _j in range(3):
                    y=rng.normal(size=n); D=np.eye(n)[l]+1e-3*y/np.linalg.norm(y)
                    w=B@D; w[k]=0
                    worst=min(worst,np.linalg.norm(w))
        print('n',n,'C_k',ck,' min |(B D) orthogonal to e_k| =',round(worst,4))
