# Numerical check of the properties of F_C in Lemma 2.4 (Step 1) for random circles.
import numpy as np
from scipy.special import j0
from scipy.integrate import quad
rng=np.random.default_rng(1)
# radial bump phi on B(0,1), normalised
f=lambda r: np.exp(-1/(1-r*r)) if r<1 else 0.0
Z=2*np.pi*quad(lambda r:f(r)*r,0,1)[0]
R=np.linspace(0,1,4001)[:-1]; fr=np.exp(-1/(1-R*R)); dr=R[1]-R[0]
def phihat(t):
    t=np.atleast_1d(t).astype(float)
    out=np.empty_like(t)
    for i in range(0,len(t),2000):
        tt=t[i:i+2000]
        out[i:i+2000]=2*np.pi*(j0(2*np.pi*np.outer(tt,R))*(fr*R)).sum(1)*dr/Z
    return out
ts=np.concatenate([np.linspace(1e-3,3,3000),np.linspace(3,60,6000)])
ph=phihat(ts)
cphi=min(1.0,np.min((1/np.abs(ph)-1)/ts**2))
print('c_phi (numerical, for this bump) =',cphi, ' check phihat>=1-2pi^2 t^2:',np.all(ph>=1-2*np.pi**2*ts**2-1e-9))
cphi*=0.99
grid_t=np.linspace(0,60,60001); grid_ph=phihat(grid_t)
ph_i=lambda t: np.interp(t,grid_t,grid_ph)
worst1=0;worst2=0;worst3=0
for kappa0 in [0.9,0.5,0.2,0.05]:
    q1=2*int(np.ceil(5/(kappa0**2*cphi)))
    w1=0;w2=0;w3=0
    for trial in range(400):
        a=rng.uniform(-1,1)*(rng.random()<0.8)
        # choose e with |e|>=kappa0 and |b|^2=1+a e>=0
        while True:
            e=kappa0*np.exp(rng.exponential(1.0))*rng.choice([-1,1]) if rng.random()<0.7 else kappa0*rng.choice([-1,1])
            if 1+a*e>=0: break
        b=np.sqrt(1+a*e)*np.exp(2j*np.pi*rng.random())
        # sample zeta : radial grid near 0 and up to few kappa0/sqrt(..) plus large
        rad=np.concatenate([np.linspace(0,5*kappa0,200),np.linspace(0,10,300)])
        ang=np.exp(2j*np.pi*rng.random(len(rad))); ang2=np.exp(1j*np.angle(b))
        z=np.concatenate([rad*ang,rad*ang2,rad*1j*ang2])
        g=lambda z:a*np.abs(z)**2+2*(np.conj(b)*z).real+e
        P=ph_i(np.abs(z))
        # |P|^q1 via log
        F=g(z)*g(-z)/e**2*np.sign(P)**q1*np.exp(q1*np.log(np.maximum(np.abs(P),1e-300)))
        w1=max(w1,np.max(np.abs(F)))
        # on the 2 nu1 neighbourhood of the (rescaled) circle
        for nu1 in [kappa0/33,kappa0/300]:
            # points of the circle g=0 near 0
            if abs(a)<1e-9:
                n=b/abs(b); base=-e/2*n; t=np.linspace(-6,6,801); pts=base+1j*n*t
            else:
                c=-b/a; r=1/abs(a); t=np.linspace(0,2*np.pi,4001); pts=c+r*np.exp(1j*t)
            pts=pts[np.abs(pts)<8]
            if len(pts)==0: continue
            pts=pts+2*nu1*np.sqrt(rng.random(len(pts)))*np.exp(2j*np.pi*rng.random(len(pts)))
            P=ph_i(np.abs(pts))
            F=np.abs(g(pts)*g(-pts)/e**2)*np.exp(q1*np.log(np.maximum(np.abs(P),1e-300)))
            w2=max(w2,np.max(F)/(16*nu1/kappa0))
        z=np.linspace(0,1,200)*ang[0]
        P=ph_i(np.abs(z)); F=g(z)*g(-z)/e**2*np.exp(q1*np.log(np.maximum(np.abs(P),1e-300)))*np.sign(P)**q1
        w3=max(w3,np.max(np.abs(F[1:]-1)/np.abs(z[1:])**2))
    print(f'kappa0={kappa0}: q1={q1}, max|F_C|={w1:.6f} (<=1), max |F_C|/(16nu1/kappa0) on C^(2H) = {w2:.4f} (<=1), sup |F-1|/|zeta|^2 = {w3:.1f} (finite, depends on kappa0)')
