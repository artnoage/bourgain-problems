# third order contact: with three parameters (s,c,e) one can make E_a(x)+tau E_b(sx+c)-lam e vanish to order 3 at x0, never flat.
import numpy as np
from scipy.optimize import fsolve
om=(np.sqrt(5)-1)/2; lam=100.; J=np.arange(-6,7)
def mk(v):
    def E(x,target):  # eigenvalue closest to lam*v(x) (site 0)
        w=np.linalg.eigvalsh(np.diag(lam*v(x+J*om))+np.diag(np.ones(12),1)+np.diag(np.ones(12),-1)); return w[np.argmin(abs(w-lam*v(x)))]
    return E
for name,v in {'cos':lambda x:np.cos(2*np.pi*x),'nosym':lambda x:0.5*(np.cos(2*np.pi*x)+0.7*np.sin(4*np.pi*x+0.4))}.items():
    E=mk(v)
    rng=np.random.default_rng(0); worst=0
    for tr in range(300):
        x0=rng.uniform(0,1); y0=rng.uniform(0,1); tau=rng.choice([1,-1])
        h=1e-3; d=lambda x:(E(x+h,0)-E(x-h,0))/(2*h)
        s=-tau*d(x0)/d(y0) if abs(d(y0))>1 else 9
        if abs(s)>2: continue
        c=y0-s*x0; e=(E(x0,0)+tau*E(y0,0))/lam
        xs=x0+np.linspace(-0.02,0.02,801); F=np.array([E(x,0)+tau*E(s*x+c,0)-lam*e for x in xs])/lam
        eps=min([max(abs(s-s0),abs((c-c0+.5)%1-.5),abs(e)) for (s0,c0) in ({1:[(1,.5),(-1,.5)],-1:[(1,0),(-1,0)]}[tau] if name=='cos' else {1:[],-1:[(1,0)]}[tau])]+[1])
        r=np.mean(abs(F)<=1e-6*eps); worst=max(worst,r)
        if r>0.03: print(name,'x0=%.3f y0=%.3f tau=%d s=%.3f eps=%.2e fraction(|F|<=1e-6 eps)=%.3f'%(x0,y0,tau,s,eps,r))
    print(name,'worst fraction of |x-x0|<=0.02 with |F|<=1e-6*eps (first order contact forced):',worst)
