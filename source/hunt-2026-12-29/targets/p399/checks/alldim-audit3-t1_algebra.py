# independent random test of (0.1),(0.2) and of the function F_S in Lemma 2.4, all dims p=1..d-1 and planes
import numpy as np
rng=np.random.default_rng(12345)
def rand_onb(d):
    q,_=np.linalg.qr(rng.normal(size=(d,d))); return q
def dist_sphere(xi,z,rho,P):      # P: (p+1) x d orthonormal rows
    e=xi-z; c=P@e; en=e-P.T@c
    return np.sqrt(np.dot(en,en)+(np.linalg.norm(c)-rho)**2), c, en
def gS(xi,z,rho,P):
    e=xi-z; c=P@e; en=e-P.T@c
    g1=(np.dot(e,e)-rho**2)/rho
    return np.sqrt(g1**2+4*np.dot(en,en)), g1, en
worst=dict(lo=1e9,up=-1e9)
# (0.1)
for it in range(200000):
    d=rng.integers(2,6); p=rng.integers(1,d)
    Q=rand_onb(d); P=Q[:p+1]
    rho=10**rng.uniform(-3,3); z=rng.normal(size=d)*10**rng.uniform(-2,2)
    if rng.random()<.5:   # near the sphere
        w=rng.normal(size=p+1); w/=np.linalg.norm(w); xi=z+rho*(P.T@w)+rng.normal(size=d)*10**rng.uniform(-4,1)*rho
    else: xi=z+rng.normal(size=d)*rho*10**rng.uniform(-2,2)
    D,_,_=dist_sphere(xi,z,rho,P); G,_,_=gS(xi,z,rho,P)
    if D>1e-9*rho:
        worst['lo']=min(worst['lo'],G/D); worst['up']=max(worst['up'],G/(D*(2+D/rho)))
print("(0.1): min g_S/dist = %.6f (claimed >=1), max g_S/(dist(2+dist/rho)) = %.6f (claimed <=1)"%(worst['lo'],worst['up']))
