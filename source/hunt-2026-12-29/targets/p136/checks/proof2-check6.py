# normal form: K(Phi(v)) - E(v) - Q(v) should scale like r^6 ; also compare its sextic part with G_6 + (1/2){Q_nr,chi}+{Q_r,chi}
import numpy as np
from scipy.integrate import solve_ivp
lam=0.9
nmin,nmax=-12,15
ns=np.arange(nmin,nmax+1); M=len(ns); idx={n:i for i,n in enumerate(ns)}
quads=[]
for a in ns:
    for b in ns:
        for c in ns:
            d=a+b-c
            if d in idx: quads.append((idx[a],idx[b],idx[c],idx[d],a*a+b*b-c*c-d*d))
quads=np.array(quads)
A,B,C_,Dd,Om=quads.T
nr=Om!=0
def Q(v): return (lam/2*np.sum(v[A]*v[B]*np.conj(v[C_]*v[Dd]))).real
def E(v): return np.sum(ns**2*abs(v)**2)
def S(v): 
    g=lambda n:v[idx[n]]
    return abs(g(0)*g(4)*g(5)-g(1)*g(2)*g(6))**2
def K(v): 
    L=np.sum(abs(v)**2)
    return E(v)+lam*L**2-lam/2*np.sum(abs(v)**4)+lam*S(v)
co=lam/(2j*Om[nr]); a_,b_,c_,d_=A[nr],B[nr],C_[nr],Dd[nr]
def X(v):
    # -i d chi/d conj v_n ; chi=sum co v_a v_b conj(v_c v_d)
    out=np.zeros(M,complex)
    np.add.at(out,c_,co*v[a_]*v[b_]*np.conj(v[d_])); np.add.at(out,d_,co*v[a_]*v[b_]*np.conj(v[c_]))
    return -1j*out
rng=np.random.default_rng(3)
v0=np.zeros(M,complex)
for n in range(0,7): v0[idx[n]]=(rng.normal()+1j*rng.normal())/3
for r in (0.4,0.2,0.1,0.05):
    v=r*v0
    f=lambda s,u:(lambda d:np.concatenate([d.real,d.imag]))(X(u[:M]+1j*u[M:]))
    s=solve_ivp(f,[0,1],np.concatenate([v.real,v.imag]),rtol=1e-13,atol=1e-18,method='DOP853')
    w=s.y[:M,-1]+1j*s.y[M:,-1]
    R=K(w)-E(v)-Q(v)
    print("r",r,"R",R,"R/r^6",R/r**6," for comparison quartic nonres. size/r^4",abs(Q(v)-(lam*np.sum(abs(v)**2)**2-lam/2*np.sum(abs(v)**4)))/r**4)
