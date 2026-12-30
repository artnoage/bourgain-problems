# near-hidden potentials: v(x)=v0(x-eps*cos(t v(x)+phi)), v0=2 lam cos 2 pi x : (x_+ + x_-)/2 (s) = eps cos(t s+phi) exactly.
# claim (heuristic, WKB): a(E) = const + eps J0(2t) cos(tE+phi) + O(omega^2).   a'(E)=(1/2pi) Im W'(E), W'(E)=int G(x+iy;E)dx
import numpy as np
from scipy.special import j0, jn_zeros
def vfun(z,lam,eps,t,phi):
    # solve v=2 lam cos(2 pi (z-eps cos(t v+phi)))
    v=2*lam*np.cos(2*np.pi*z)
    for _ in range(200):
        g=v-2*lam*np.cos(2*np.pi*(z-eps*np.cos(t*v+phi)))
        dg=1+2*lam*2*np.pi*np.sin(2*np.pi*(z-eps*np.cos(t*v+phi)))*(-1)*eps*t*np.sin(t*v+phi)*(-1)*(-1)
        # derivative computed numerically for safety
        h=1e-7
        g2=(v+h)-2*lam*np.cos(2*np.pi*(z-eps*np.cos(t*(v+h)+phi)))
        dg=(g2-g)/h
        st=g/dg
        v=v-st
        if np.max(np.abs(st))<1e-13: break
    return v,np.max(np.abs(v-2*lam*np.cos(2*np.pi*(z-eps*np.cos(t*v+phi)))))
def aprime(lam,eps,t,phi,om,y,Es,n=1500,G=256):
    x=np.arange(G)/G
    Es=np.asarray(Es,float)[:,None]
    m=np.full((len(Es),G),5.0+1j); dm=np.zeros_like(m)
    res=0
    for j in range(n,-1,-1):
        V,r=vfun(x-j*om+1j*y,lam,eps,t,phi); res=max(res,r)
        dm=1+dm/m**2
        m=Es-V[None,:]-1/m
    L=np.mean(np.log(np.abs(m)),axis=1)
    return np.mean(dm/m,axis=1).imag/(2*np.pi), L, res
lam=2.0; y=0.12; phi=0.7; eps=0.01
t0=jn_zeros(0,1)[0]/2
Es=np.array([-1.5,-0.5,0.3,1.0])
print('t0=',t0,' J0(2t0)=',j0(2*t0))
for t in (t0,0.6):
    for om in (0.1/ (1+0.0618034),0.05/(1+0.0618034),0.025/(1+0.0618034),0.6180339887):
        ap,L,res=aprime(lam,eps,t,phi,om,y,Es,n=int(400/ min(1,om*10)) if om<0.5 else 400)
        ap2,L2,_=aprime(lam,eps,t,phi,om,y+0.005,Es,n=int(400/ min(1,om*10)) if om<0.5 else 400)
        pred=-eps*j0(2*t)*t*np.sin(t*Es+phi)
        print(f't={t:.4f} om={om:.5f} slope/2pi={np.round((L2-L)/0.005/2/np.pi,4)} a\'={np.array2string(ap,precision=3)} WKB {np.array2string(pred,precision=3)} ; local -eps t sin = {np.array2string(-eps*t*np.sin(t*Es+phi),precision=3)} (res {res:.0e})')
