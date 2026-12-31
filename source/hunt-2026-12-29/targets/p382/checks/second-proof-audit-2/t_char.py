# stress test of Proposition 6.1 ("every" unitary representation): maximise the spectral radius of L_{delta+ib} twisted by characters
# rho(g_1)=e^{i t1}, rho(g_2)=e^{i t2} (and sign cocycle, which is itself of this type up to a coboundary or not) over (t1,t2)
import numpy as np
from scipy.optimize import minimize
from t_spec_fn import setup
from ps import G,I,bar,J,delta
def mk(b,n,nodes,P):
    B={}
    for j in range(4):
        for i in range(4):
            if i!=bar(j): B[i,j]=(J(G[i],nodes[j])**(delta+1j*b))[:,None]*P[i,j]
    return B
def rad(t,B,n):
    ph=[np.exp(-1j*t[0]),np.exp(-1j*t[1]),np.exp(1j*t[0]),np.exp(1j*t[1])]
    M=np.zeros((4*n,4*n),complex)
    for (i,j),X in B.items(): M[j*n:(j+1)*n,i*n:(i+1)*n]=ph[i]*X
    return np.abs(np.linalg.eigvals(M)).max()
for b in (0.5,1,2,4,8,16,32,48):
    n=int(14+0.75*b); nodes,P=setup(n); B=mk(b,n,nodes,P)
    g=np.linspace(0,2*np.pi,11)[:-1]; best=(0,None)
    for a in g:
        for c in g:
            r=rad((a,c),B,n)
            if r>best[0]: best=(r,(a,c))
    o=minimize(lambda t:-rad(t,B,n),best[1],method='Nelder-Mead',options=dict(maxiter=60,xatol=1e-3,fatol=1e-6))
    print("b",b,"n",n,"max over characters",round(-o.fun,5),"at",np.round(o.x,3),flush=True)
