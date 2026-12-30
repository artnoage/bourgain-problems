# numerical illustration (not used in any proof): resonant datum J_2=J_{-2}, J_1=J_{-1} for k=e_2+2e_{-1}-e_{-2}-2e_1, effective system h2+eps^4 Z3:
# the actions move by O(eps) (relative), for long times
import numpy as np, itertools
G=2; idx=list(range(-G,G+1)); N=len(idx); lam=1.0
rng=np.random.default_rng(7)
Res=[]
for n in itertools.product(idx,repeat=3):
    for m in itertools.product(idx,repeat=3):
        if sum(n)==sum(m) and sum(a*a for a in n)==sum(a*a for a in m): Res.append((n,m))
z={}
for (n,m) in Res:
    if (n,m) not in z:
        c=(rng.normal()+1j*rng.normal())*0.3
        if n==m: c=c.real
        z[(n,m)]=c; z[(m,n)]=np.conj(c)
Narr=np.array([[a+G for a in n] for n,m in Res]); Marr=np.array([[a+G for a in m] for n,m in Res]); zc=np.array([z[r] for r in Res])
def grad(v):
    a=v[Narr]; b=np.conj(v[Marr]); pn=zc*a[:,0]*a[:,1]*a[:,2]
    g=np.zeros(N,complex)
    np.add.at(g,Marr[:,0],pn*b[:,1]*b[:,2]); np.add.at(g,Marr[:,1],pn*b[:,0]*b[:,2]); np.add.at(g,Marr[:,2],pn*b[:,0]*b[:,1])
    return g
def f(v,e2):
    J=np.abs(v)**2; return -1j*(lam*(2*J.sum()-J)*v+e2*grad(v))
for eps in [0.2,0.1,0.05]:
    v=np.sqrt(np.array([0.6,0.9,1.3,0.9,0.6]))*np.exp(1j*np.array([0.3,1.1,2.0,-0.7,0.9])); J0=np.abs(v)**2
    dt=0.02; T=60/eps; mx=0; e2=eps**2
    for s in range(int(T/dt)):
        k1=f(v,e2);k2=f(v+dt/2*k1,e2);k3=f(v+dt/2*k2,e2);k4=f(v+dt*k3,e2); v=v+dt/6*(k1+2*k2+2*k3+k4)
        if s%20==0: mx=max(mx,np.abs(np.abs(v)**2-J0).max())
    print("eps",eps,"max |dJ| =",round(mx,5)," /eps =",round(mx/eps,4)," L drift",abs((np.abs(v)**2).sum()-J0.sum()))
