# special case (f): d=4,p=2, V=W=span(e1,e2), X = t * O, O maps W into the plane at angle pi/2-phi from V; t uniform in [1,2]
# P_V X P_W = t sin(phi) I_2 , J = E_{v,w in unit discs} | E_t exp(i M t sin(phi) <v,w>) |
import numpy as np
rng=np.random.default_rng(0); m=2_000_000
def disc(m):
    r=np.sqrt(rng.random(m)); a=2*np.pi*rng.random(m); return r*np.cos(a),r*np.sin(a)
v=disc(m); w=disc(m); s=v[0]*w[0]+v[1]*w[1]
for M in (1e3,1e6,1e9):
    row=[]
    for e in (None,1,1/2,1/8,1/13,0):
        z=0*s if e is None else M*(M**-e)*s/2
        row.append(np.abs(np.sinc(z/np.pi)).mean())
    print("M=%.0e  J for |P_V X P_W| = 0, M^-1, M^-1/2, M^-1/8, M^-1/13, 1:"%M,np.array2string(np.array(row),precision=2))
# own second derivation of 'c is small' (Prop. 3): T = |y1|^-2 A* A' , c = T* c + O(eps/rho0)
def randO(d):
    q,r=np.linalg.qr(rng.standard_normal((d,d))); return q*np.sign(np.diag(r))
worst=0
for _ in range(2000):
    p=int(rng.integers(1,4)); d=2*p; rho0=10**rng.uniform(-2,-.5); eps=rho0**2*10**rng.uniform(-3,-1)
    # build configurations with A*D, A'*D small: G=span(e_{p+1..d}) , D: W->G
    A=np.vstack([randO(p),np.zeros((p,p))]); T0=randO(p)*(1+rho0); A2=A@T0+eps/rho0*rng.standard_normal((d,p))/10
    B=rng.uniform(.5,2)*np.linalg.qr(rng.standard_normal((d,p)))[0]
    T=A.T@A2; c=A.T@B; err=np.linalg.norm(A2.T@B-T.T@c,2); tt=np.linalg.norm(T@T.T-(1+rho0)**2*np.eye(p),2)
    worst=max(worst,err/(eps/rho0),tt/(eps/rho0))
print("second derivation, max error constants:",worst)
