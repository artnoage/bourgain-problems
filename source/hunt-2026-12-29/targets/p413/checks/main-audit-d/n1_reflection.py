# Check of (21.2), of the diagonal structure of D(s) and of sg_i + O(s^3); finite symmetric interval (exact identities).
import numpy as np
rng=np.random.default_rng(1)
def vfun(a2,a3):
    xs=np.linspace(0,1,20001); f=lambda x: np.sin(2*np.pi*x)+a2*np.sin(4*np.pi*x)+a3*np.sin(6*np.pi*x)
    A=np.max(np.abs(f(xs))); return (lambda x: f(x)/A), (lambda x:(2*np.pi*np.cos(2*np.pi*x)+4*np.pi*a2*np.cos(4*np.pi*x)+6*np.pi*a3*np.cos(6*np.pi*x))/A)
om=(np.sqrt(5)-1)/2
for (a2,a3,lam,phi,p) in [(0.8,0.0,20.,0.37,0),(0.8,0.3,8.,0.11,3),(0.0,0.0,20.,0.5,0),(0.0,0.4,12.,0.21,-5)]:
    v,dv=vfun(a2,a3)
    L=30
    lo=(p//2)-L; hi=p-lo; n=np.arange(lo,hi+1)           # symmetric under n -> p-n
    N=len(n)
    def h(x):
        x=complex(x); 
        return np.diag(v(x+n*om)+0j)+(np.eye(N,k=1)+np.eye(N,k=-1))/lam
    Rm=np.zeros((N,N))
    for i,nn in enumerate(n): Rm[i,list(n).index(p-nn)]=(-1.)**nn
    for branch in (0,0.5):
        t=(-phi-p*om)/2+branch
        for s in (0.013,0.2+0.05j):
            err=np.abs(h(phi+t+s/2)@Rm+Rm@h(t-s/2)).max()
        e,psi=np.linalg.eigh(h(t).real); 
        Rpsi=Rm@psi
        g=np.einsum('ni,n,ni->i',psi,dv(t+n*om),psi)
        s=1e-3
        V1=(h(t+s/2)-h(t)).real; V2=(h(phi+t+s/2)-h(phi+t)).real
        A=psi.T@V1@psi; B=Rpsi.T@V2@Rpsi
        # flat modes Phi_i=psi_i x R psi_i : <Phi_i,V Phi_j> = A_ij delta_ij + delta_ij B_ij
        D=np.diag(np.diag(A)+np.diag(B)); offd=np.abs(D-np.diag(np.diag(D))).max()
        dd=np.diag(D)-s*g
        eigerr=np.abs(np.linalg.eigvalsh(h(phi+t).real)[::-1]+e).max()
        print(f"a2={a2} a3={a3} lam={lam} phi={phi} p={p} branch={branch}: (21.2) err {err:.1e}; spec(h(phi+t*))=-spec(h(t*)) err {eigerr:.1e}; max|D_ii-s g_i|/s^3 = {np.abs(dd).max()/s**3:.2f}; min|g_i|={np.abs(g).min():.2e}")
