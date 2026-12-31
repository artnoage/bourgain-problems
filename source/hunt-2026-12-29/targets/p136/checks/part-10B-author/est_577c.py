# (57.6),(57.7): fixed smooth background + a modulated high mode (1+0.8cos(x+th))cos(Kx) of size 1 in H^{p-1}; ratios must stay bounded for K->infinity
import numpy as np
from est_common import *
def f(x,u): return np.cos(x)*u**3+(1+np.sin(2*x))*u**2+np.sin(u)*np.cos(x)+np.cos(3*x)
co=(7.,35.,7.)
print('    K  | KdV p=3: (57.7)  (57.6)  | BO p=3: (57.7)  (57.6) | BO p=4: (57.7)  (57.6)  | control (not allowed in Th. 21): perturbation d_x(cos(x) u_x), KdV p=3')
for K in (8,16,32,64,128,256,512,1024):
    N=8*max(K,32); x=grid(N); out=[]
    for eq,p in (('K',3),('B',3),('B',4)):
        m7=m6=0; ctl=0
        for th in np.linspace(0,6,9):
            u=0.5*np.cos(x+1)+0.25*np.sin(2*x)+(1+0.8*np.cos(x+th))*np.cos(K*x)/K**(p-1)
            v=dx(f(x,u)).real; n=norm(u,p)
            if eq=='K':
                d=dJk(u,v,co); J=Jk(u,co)
            else:
                d=dJbo(u,v,p); J=Jbo(u,p)
            m7=max(m7,abs(d)/(1+n*n)); m6=max(m6,abs(J-0.5*n*n)/(1+n))
            if eq=='K':
                vb=dx(np.cos(x)*dx(u).real).real   # perturbation d/dx (a(x) u_x): NOT local Hamiltonian of the form f(x,u)
                ctl=max(ctl,abs(dJk(u,vb,co))/(1+n*n))
        out+=[m7,m6]
        if eq=='K': c2=ctl
    print('%5d  |  %8.3f %8.3f     |  %8.3f %8.3f    |  %8.3f %8.3f    | control with d_x(a u_x): %9.2f'%((K,)+tuple(out)+(c2,)))
