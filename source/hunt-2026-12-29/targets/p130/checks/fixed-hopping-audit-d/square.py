# Section 11, item 5: unit square in Z^2 with potentials p (opposite corners) and p' (other two): eigenvalues p, p', r_+, r_-, r_+ + r_- = p+p'; gradient of r_+ + r_- - p - p' vanishes
import numpy as np
T=np.array([[0,1,0,1],[1,0,1,0],[0,1,0,1],[1,0,1,0]],float)  # sites in cyclic order
def f(V):
    E,Q=np.linalg.eigh(np.diag(V)+T); return E,Q
p,pp=3.0,0.7; V=np.array([p,pp,p,pp]); E,Q=f(V); print(E, 'p,pp',p,pp)
i=[int(np.argmin(abs(E-p))),int(np.argmin(abs(E-pp)))]; o=[k for k in range(4) if k not in i]
print('r+ + r- - p - p\' =',E[o].sum()-E[i].sum(),' gradient',(Q[:,o]**2).sum(1)-(Q[:,i]**2).sum(1))
rng=np.random.default_rng(0)
for eps in (1e-1,1e-2,1e-3):
    d=rng.normal(size=4)*eps; E2,Q2=f(V+d); print(eps,'combination',E2[o].sum()-E2[i].sum(),'max grad',np.abs((Q2[:,o]**2).sum(1)-(Q2[:,i]**2).sum(1)).max())
