# Proposition M (flat X_1 case of Prop 3.1) on the concrete limit set: relative measure on segments J, |J|=2^-1..., of
# E={zeta in J: dist(zeta,Lambda)<=s0, at least alpha n' of the scales s0*2^j are kappa-non-spherical}. Sanity only.
import numpy as np, math
from group import orbit
rng=np.random.default_rng(3); kap=.25
CC=orbit(2.0**-12); print("circles",len(CC))
def E_frac(P,u,J,n,alpha):
    s0=J*2.0**-n; m=2**(n+2); t=(np.arange(m)+.5)/m*J-J/2; pts=P+t[:,None]*u
    C=CC[CC[:,2]>=s0/8]; dc=np.abs(np.hypot(C[:,0]-P[0],C[:,1]-P[1])-C[:,2]); 
    near=np.full(m,9.); ns=np.zeros(m,int); mins=np.full((n+1,m),9.)
    C=C[dc<J*1.6]
    for k in range(0,len(C),4000):
        b=C[k:k+4000]; D=np.abs(np.hypot(pts[:,None,0]-b[None,:,0],pts[:,None,1]-b[None,:,1])-b[None,:,2])
        near=np.minimum(near,D.min(1))
        for j in range(n+1):
            q=b[:,2]>=s0*2.0**j
            if q.any(): mins[j]=np.minimum(mins[j],D[:,q].min(1))
    for j in range(n+1): ns+=mins[j]>=kap*s0*2.0**j
    on=near<=s0
    return on.mean(), [(on&(ns>=a*n)).mean() for a in alpha]
alpha=(.2,.4,.6)
mid=CC[(CC[:,2]<.3)&(CC[:,2]>.02)]
for J in (.25,):
    for n in range(3,10):
        best=np.zeros(3); bo=0
        for tr in range(160):
            th=rng.uniform(0,2*math.pi); nrm=np.array([math.cos(th),math.sin(th)])
            c=mid[rng.integers(len(mid))] if tr%2 else np.array([0,0,1.0])
            off=rng.choice([0,.5,1,2,4,-.5,-1,-2,-4])*J*2.0**-rng.integers(1,n+1)
            P=c[:2]+(c[2]+off)*nrm; u=np.array([-nrm[1],nrm[0]]) if tr%4<3 else np.array([math.cos(3*th),math.sin(3*th)])
            if np.hypot(*P)>1.05: continue
            o,e=E_frac(P,u,J,n,alpha); best=np.maximum(best,e); bo=max(bo,o)
        print("|J|=%.2f n'=%d  max |J∩Lambda(s0)|/|J|=%.3f   max |E|/|J| for alpha=.2,.4,.6: %s"%(J,n,bo,np.round(best,4)),flush=True)
