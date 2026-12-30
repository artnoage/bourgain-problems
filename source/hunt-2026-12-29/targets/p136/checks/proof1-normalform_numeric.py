# numerical sanity check of the second normal form: (h2+eps^4 Z3) o Phi^1_chi - (h2 + eps^4 Z3^{k=0}) = O(eps^6) for non-resonant J
import numpy as np, itertools
from scipy.integrate import solve_ivp
G=2; idx=list(range(-G,G+1)); N=len(idx); lam=1.3
rng=np.random.default_rng(1)
Res=[]
for n in itertools.product(idx,repeat=3):
    for m in itertools.product(idx,repeat=3):
        if sum(n)==sum(m) and sum(a*a for a in n)==sum(a*a for a in m): Res.append((n,m))
z={}
for (n,m) in Res:
    if (n,m) not in z:
        c=rng.normal()+1j*rng.normal()
        if n==m: c=c.real
        z[(n,m)]=c; z[(m,n)]=np.conj(c)
K={}
for (n,m) in Res:
    k=np.zeros(N)
    for a in n: k[a+G]+=1
    for a in m: k[a+G]-=1
    K[(n,m)]=k
print(len(Res),"resonant sextuples, non trivial k:",sum(1 for r in Res if np.any(K[r]!=0)))
def mono(v,n,m): 
    p=1.0+0j
    for a in n: p*=v[a+G]
    for a in m: p*=np.conj(v[a+G])
    return p
def Zfun(v,sel): return sum((z[r]*mono(v,*r)).real for r in Res if sel(r))
nz=[r for r in Res if np.any(K[r]!=0)]
def XchiField(eps):
    def f(s,x):
        v=x[:N]+1j*x[N:]; J=np.abs(v)**2; g=np.zeros(N,complex)
        for r in nz:
            n,m=r; kJ=K[r]@J; c=eps**2*z[r]/(1j*lam*kJ); mm=mono(v,n,m)
            for q in range(3):
                mr=m[:q]+m[q+1:]
                g[m[q]+G]+=c*mono(v,n,mr)
            g+= -c*mm/kJ*K[r]*v
        w=-1j*g
        return np.concatenate([w.real,w.imag])
    return f
v0=np.array([0.31,0.83,1.07,0.57,0.44])*np.exp(1j*rng.uniform(0,6.28,N))
J0=np.abs(v0)**2
print("min |k.J| =",min(abs(K[r]@J0) for r in nz))
def h2(v,eps):
    J=np.abs(v)**2; return lam*eps**2*(J.sum()**2-0.5*(J@J))
prev=None
for eps in [0.08,0.04,0.02,0.01]:
    sol=solve_ivp(XchiField(eps),[0,1],np.concatenate([v0.real,v0.imag]),rtol=1e-13,atol=1e-15,method='DOP853')
    w=sol.y[:N,-1]+1j*sol.y[N:,-1]
    lhs=h2(w,eps)+eps**4*Zfun(w,lambda r:True)
    rhs=h2(v0,eps)+eps**4*Zfun(v0,lambda r:not np.any(K[r]!=0))
    d=abs(lhs-rhs); print(eps,d, (np.log2(prev/d) if prev else None), "h0,L drift:",abs(np.sum(np.array(idx)**2*(np.abs(w)**2-J0))),abs(np.sum(np.abs(w)**2-J0)))
    prev=d
