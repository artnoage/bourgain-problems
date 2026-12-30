# linearised version: v=v0-eps*cos(t v0+phi) v0' ; delta a(E)/eps = (1/2pi) Im int cos(t v0+phi) v0'(x+iy) G0(x+iy;E) dx  vs  J0(2t) cos(tE+phi)
import numpy as np
from scipy.special import j0, jn_zeros
def G0(lam,Es,y,om,n,G=1024):
    x=np.arange(G)/G; es=np.asarray(Es,complex)[:,None]
    v0=lambda z: 2*lam*np.cos(2*np.pi*z)
    def it(s):
        m=np.full((len(es),G),5.0+1j)
        for j in range(n,0,-1): m=es-v0(x+s*j*om+1j*y)[None,:]-1/m
        return 1/m
    return x,1/(es-v0(x+1j*y)[None,:]-it(-1)-it(1))
def da(lam,t,phi,om,y,Es,n):
    x,G=G0(lam,Es,y,om,n)
    z=x+1j*y; v=2*lam*np.cos(2*np.pi*z); dv=-4*np.pi*lam*np.sin(2*np.pi*z)
    return np.mean(np.cos(t*v+phi)[None,:]*dv[None,:]*G,axis=1).imag/(2*np.pi)
lam=2.0; phi=0.7; Es=np.array([-3.0,-1.5,-0.5,0.3,1.0,2.5,4.5])
t0=jn_zeros(0,1)[0]/2
np.set_printoptions(precision=4,suppress=False,linewidth=200)
for t in (t0,0.6):
    print('t=',round(t,4),' J0(2t)=%.4f'%j0(2*t),' J0(2t)cos(tE+phi)=',j0(2*t)*np.cos(t*Es+phi))
    for om in (0.6180339887,0.2/(1+0.0618034),0.1/(1+0.0618034),0.05/(1+0.0618034),0.025/(1+0.0618034),0.0125/(1+0.0618034)):
        d1=da(lam,t,phi,om,0.10,Es,int(60+40/om)); d2=da(lam,t,phi,om,0.12,Es,int(60+40/om))
        print(f'  om={om:.5f}: delta a/eps = {d1}   (y-independence {np.max(np.abs(d1-d2)):.1e})')
