# Along the true orbit through u0: |u_j|^2 varies like eps^4, while J_j o phi_{F_B}^{-1}(u(t)) varies only like eps^6 around xi'_j (Lemma 12).
# Also: T=0 consistency (phi=delta): F_B=0, omega_j=V_j+b_j|q_j|^2.
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(8)
n=4; W=3.0
V0=W*rng.random(n); b=1+rng.random(n)
def setup(T):
    lam,Q=np.linalg.eigh(np.diag(V0)+T); phi=Q.T
    C=np.einsum('x,ix,jx,kx,lx->ijkl',b,phi,phi,phi,phi)
    d2=lam[:,None]-lam[None,:]; d4=lam[:,None,None,None]+lam[None,:,None,None]-lam[None,None,:,None]-lam[None,None,None,:]
    r2=np.where(np.eye(n)>0,0,1j/np.where(np.abs(d2)<1e-13,1,d2))
    dg=np.zeros((n,)*4,bool)
    for i in range(n):
        for j in range(n): dg[i,j,i,j]=dg[i,j,j,i]=True
    r4=np.where(dg,0,1j/np.where(dg,1,d4))
    return lam,phi,C,r2,r4,np.abs(d2+10*np.eye(n)).min(),np.abs(np.where(dg,10,d4)).min()
def flowFB(u,h,t,phi,C,r2,r4):
    hm=np.einsum('x,ix,kx->ik',h,phi,phi)*r2; Cm=C*r4
    def f(_,y):
        w=y[:n]+1j*y[n:]
        g=np.einsum('ik,i->k',hm,w)+np.einsum('ijkl,i,j,l->k',Cm,w,w,w.conj())
        d=-1j*g; return np.concatenate([d.real,d.imag])
    s=solve_ivp(f,(0,t),np.concatenate([u.real,u.imag]),method='DOP853',rtol=1e-13,atol=1e-17).y[:,-1]
    return s[:n]+1j*s[n:]
T=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
lam,phi,C,r2,r4,m2,m4=setup(T); print("min divisors",m2,m4)
z=rng.normal(size=n)+1j*rng.normal(size=n); z/=np.abs(z).max(); hh=rng.normal(size=n)
prev=None
for eps in (0.08,0.04,0.02):
    u0=eps*z; h=eps**2*hh; V=V0+h; q0=phi.T@u0
    def f(t,y):
        q=y[:n]+1j*y[n:]; d=-1j*(V*q+T@q+b*np.abs(q)**2*q); return np.concatenate([d.real,d.imag])
    tt=np.linspace(0,400,161)
    sol=solve_ivp(f,(0,400),np.concatenate([q0.real,q0.imag]),method='DOP853',rtol=1e-13,atol=1e-16,t_eval=tt)
    U=((sol.y[:n]+1j*sol.y[n:]).T)@phi.T
    A=np.abs(U)**2; J=np.array([np.abs(flowFB(w,h,-1,phi,C,r2,r4))**2 for w in U])
    va=(A.max(0)-A.min(0)).max(); vj=np.abs(J-J[0]).max()
    print("eps",eps,"var|u|^2",va,"max|J o phi^-1(u(t))-J o phi^-1(u0)|",vj,"ratios",(prev[0]/va,prev[1]/vj) if prev else "")
    prev=(va,vj)
lam,phi,C,r2,r4,_,_=setup(np.zeros((n,n)))
print("T=0: max|F_B coefficients| =",max(np.abs(np.einsum('ix,jx->ijx',phi,phi)*r2[:,:,None]).max(),np.abs(C*r4).max()))
