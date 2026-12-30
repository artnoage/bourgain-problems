# d=3, p=1 (so d>2p): two independent conformal matrices with spread norms and constant <v, X1 X2 w> = 1.
# Exact check that suitable conformal matrices exist: X1^T v = a(s) = (1,s,0), X2 w = b(t) = (1,0,t), v = w = e1.
import numpy as np
rng=np.random.default_rng(0)
def conf(u,z):            # conformal matrix (scaled reflection) mapping the unit vector u to z
    n=np.linalg.norm(z); y=z/n; k=u-y
    R=np.eye(3) if np.linalg.norm(k)<1e-14 else np.eye(3)-2*np.outer(k,k)/(k@k)
    return n*R
e1=np.array([1.,0,0]); vals=[]; norms=[]
for _ in range(1000):
    s,t=rng.random(2)*2
    X1=conf(e1,np.array([1,s,0])).T; X2=conf(e1,np.array([1,0,t]))
    vals.append(e1@X1@X2@e1); norms.append((np.linalg.norm(X1,2),np.linalg.norm(X2,2)))
    assert np.allclose(X1.T@X1,np.linalg.norm(X1,2)**2*np.eye(3))
print("d=3,p=1: max |<v,X1X2w>-1| =",np.abs(np.array(vals)-1).max()," norm ranges:",np.min(norms,0),np.max(norms,0))
