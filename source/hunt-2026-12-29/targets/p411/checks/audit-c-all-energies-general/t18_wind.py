import numpy as np
from gen import *
def wind(c,om,y,e,Nx=1024,nit=60):
    x=np.arange(Nx)/Nx; z=x+1j*y; E=np.atleast_1d(e)[:,None]
    m=E-pot(c,z+nit*om)[None,:]
    for j in range(nit-1,-1,-1): m=E-pot(c,z+j*om)[None,:]-1/m
    an=np.unwrap(np.angle(np.concatenate([m,m[:,:1]],1)),axis=1); return (an[:,-1]-an[:,0])/(2*np.pi),np.log(np.abs(m)).mean(1),np.abs(m).min(1)
lam=2.0; om=0.0941797; h=0.10; level=np.log(lam)+2*np.pi*h
for d in (0.0,-0.03,-0.04,-0.045,-0.06):
    c={1:lam,3:d}; e=curve(c,om,level,80,int(40/level)+30)
    print('d',d,end=': ')
    for y in (0.10,0.11,0.12,0.142,0.156,0.16,0.18):
        w,L,mn=wind(c,om,y,e); print(f'y={y}: winds {sorted(set(np.round(w).astype(int)))} ell range {(L-2*np.pi*y).min():.3f}..{(L-2*np.pi*y).max():.3f} min|m| {mn.min():.2f};',end=' ')
    print()
