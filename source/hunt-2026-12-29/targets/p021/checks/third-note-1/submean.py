# Direct test of the plurisubharmonicity of u(z,w) and of  int u(g,h) dm >= u(g(0),h(0)) with random polynomial discs,
# N = x1^3/(x1^2+x2^2), delta = 0.1, C1 = 1000, C2 = 3000 (numerically sufficient constants), chi as in psh_test.
import numpy as np
from psh_test import chiN
rng=np.random.default_rng(7)
delta,C1,C2=0.1,1000.0,3000.0
def uu(z,w):
    x,y=z.real,z.imag
    n2=(x**2+y**2).sum(0); n=np.sqrt(n2); ny=np.sqrt((y**2).sum(0))
    wedge2=(x[0]*y[1]-x[1]*y[0])**2
    with np.errstate(all='ignore'):
        v=np.where(ny>0,-wedge2/(ny*n2),0.0)
        G=np.where(n>0,chiN(z),0)
    return (G*w).real+C1*v+C2*ny+delta*n*(1+np.exp(abs(w)**2))
M=2**14
th=2*np.pi*np.arange(M)/M; e=np.exp(1j*th)
def poly(c): # c[...,k], k=0..deg
    C=np.zeros(c.shape[:-1]+(M,),complex); C[...,:c.shape[-1]]=c
    return np.fft.ifft(C,axis=-1)*M
worst={}
def rec(name,val,scale):
    r=val/scale
    if name not in worst or r<worst[name]: worst[name]=r
for trial in range(3000):
    deg=rng.integers(1,12)
    kind=rng.integers(0,6)
    c=(rng.normal(size=(2,deg+1))+1j*rng.normal(size=(2,deg+1)))*np.exp(-rng.uniform(0,1)*np.arange(deg+1))
    h=(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1))
    if kind==0: c[:,0]=0;            nm='g(0)=0'
    elif kind==1: c[:,0]=c[:,0].real; nm='g(0) real'
    elif kind==2: c[:,1:]*=1e-2;  c[:,0]=c[:,0].real; nm='g(0) real, small disc'
    elif kind==3:                      # disc in a complex line with real direction
        a=rng.normal(size=2); p=rng.normal(size=deg+1)+1j*rng.normal(size=deg+1)
        x0=rng.normal(size=2); c=np.outer(a,p); c[:,0]+=x0; nm='line x0+C a, a real'
    elif kind==4: c[:,1:]*=1e-2; nm='small disc, general'
    else:
        a=rng.normal(size=2); p=rng.normal(size=deg+1)+1j*rng.normal(size=deg+1); c=np.outer(a,p); c[:,1:]+=1e-2*(rng.normal(size=(2,deg))+1j*rng.normal(size=(2,deg))); nm='near C a'
    g=poly(c); hh=poly(h); hh=hh/abs(hh).max()*rng.uniform(0,1.99); h0=hh.mean()
    val=uu(g,hh).mean()-uu(c[:,:1],np.array([h0]))[0]
    rec(nm,val,np.sqrt((abs(g-c[:,:1])**2).sum(0)).mean())
for k,v in worst.items(): print("%-28s min (mean - centre)/osc = %.3e"%(k,v))
