import numpy as np
from gen import *
lam=2.0; om=0.0941797
for h in (0.10,0.14):
  for d in (0.0,-0.03,-0.04,-0.045,-0.05,-0.06):
    c={1:lam,3:d}; level=np.log(lam)+2*np.pi*h; nit=int(40/level)+30
    e=curve(c,om,level,60,nit)
    # L on real axis: maximum in gaps, and where L<level
    es=np.linspace(0,6.5,2601)+1e-7j
    L=w_dw(c,es,om,200)[0]; r=es.real
    ab=r[L>level]; 
    # local maxima of L below the top of the spectrum
    loc=[(round(r[i],3),round(L[i],3)) for i in range(1,len(r)-1) if L[i]>L[i-1] and L[i]>L[i+1]]
    print(f'h={h} d={d}: symmetric? {np.abs(e+np.conj(e[::-1])).max():.1e}; level {level:.3f}; e0={e[0]:.3f}; first r with L>level: {ab.min():.3f}; gap maxima of L: {sorted(loc,key=lambda t:-t[1])[:4]}')
