# independent computation (auditor): delta, Patterson-Sullivan functional mu, h0, kappa_* for
# Gamma = <+-e, (2,3;1,2), (6,35;1,6)>
import numpy as np
from scipy.optimize import brentq
g1=np.array([[2.,3.],[1.,2.]]); g2=np.array([[6.,35.],[1.,6.]])
inv=lambda m: np.array([[m[1,1],-m[0,1]],[-m[1,0],m[0,0]]])
G=[g1,g2,inv(g1),inv(g2)]            # letters 0,1,2,3 ; bar i = i+-2
bar=lambda i:(i+2)%4
I=[(1.,3.),(5.,7.),(-3.,-1.),(-7.,-5.)]
n=26
k=np.arange(n); ch=np.cos((2*k+1)*np.pi/(2*n))      # Chebyshev nodes (first kind)
bw=(-1.)**k*np.sin((2*k+1)*np.pi/(2*n))             # barycentric weights
nodes=[0.5*(a+b)+0.5*(b-a)*ch for a,b in I]
def interp_row(j,x):
    d=x-nodes[j]
    e=np.where(np.abs(d)<1e-15)[0]
    if len(e): r=np.zeros(n); r[e[0]]=1; return r
    r=bw/d; return r/r.sum()
def J(m,x): return (m[1,0]*x+m[1,1])**(-2.)
def mob(m,x): return (m[0,0]*x+m[0,1])/(m[1,0]*x+m[1,1])
def Lmat(s):
    M=np.zeros((4*n,4*n),dtype=complex if np.iscomplexobj(s) else float)
    for j in range(4):
        for a,x in enumerate(nodes[j]):
            for i in range(4):
                if i==bar(j): continue
                M[j*n+a, i*n:(i+1)*n]+= J(G[i],x)**s*interp_row(i,mob(G[i],x))
    return M
def rad(s): return np.max(np.abs(np.linalg.eigvals(Lmat(s))))
delta=brentq(lambda s: rad(s)-1,0.2,0.5,xtol=1e-14)
M=Lmat(delta)
w,vl=np.linalg.eig(M.T); q=np.argmin(abs(w-1)); mu=np.real(vl[:,q]); mu/=mu.sum()     # mu as weights on the nodes; mu(1)=1
w,vr=np.linalg.eig(M); q=np.argmin(abs(w-1)); hh=np.real(vr[:,q])
X=np.concatenate(nodes); lab=np.repeat(np.arange(4),n)
def muint(f,j=None):   # integral of f (smooth on each I_i) against mu, optionally over I_j only
    v=f(X)*mu
    return v.sum() if j is None else v[lab==j].sum()
def h0(x):             # integral over Lambda \ I_j of |x-xi|^{-2 delta}
    j=[t for t in range(4) if I[t][0]-1e-9<=x<=I[t][1]+1e-9][0]
    m=lab!=j
    return (np.abs(x-X[m])**(-2*delta)*mu[m]).sum()
H0=np.array([h0(x) for x in X])
# tau0 has a log singularity at g_i(infty) inside I_i (outside Lambda): integrate after pulling back by g_i
kappa=0.
for i in range(4):
    m=lab!=bar(i)
    y=mob(G[i],X[m]); hy=np.array([h0(t) for t in y])
    kappa+=(-np.log(J(G[i],X[m]))*hy*J(G[i],X[m])**delta*mu[m]).sum()
muh0=(H0*mu).sum()
if __name__=="__main__":
    print("delta",repr(delta)); print("kappa_*",kappa," mu(h0)",muh0," nu(tau0)",kappa/muh0)
    print("h0 eigenfunction check", np.max(np.abs(M@H0-H0)), " ratio const:", np.ptp(H0/hh)/abs(H0/hh).mean())
    # conformality check mu(g_i(A)) for f: int_{Lambda cap I_i} f dmu = int_{Lambda\I_ibar} f(g_i x) J^delta dmu
    for i in range(4):
        f=lambda x: np.cos(x)+x**2/7
        m=lab!=bar(i)
        print(i,(f(X)*mu)[lab==i].sum(),(f(mob(G[i],X[m]))*J(G[i],X[m])**delta*mu[m]).sum())
