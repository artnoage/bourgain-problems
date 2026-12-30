# tau=-1, theta1+theta2-c in Z (exact crossing p=0 for every omega): K = h(t)x1 - 1xh(-t... ) + W, phases x=y=z ; W=eta*w(n1+n2).
# (i) eigenvectors with |d|>1e-9 on the box are localized (claim (a) of Theorem 1, E != E0), (ii) statistics of the smallest singular value near the crossing (Prop. 6.1)
import numpy as np, scipy.linalg as sl
om=(5**.5-1)/2; lam,mu=4.0,0.9
def v(x):  return 2*lam*np.cos(2*np.pi*x)+2*mu*np.sin(4*np.pi*x)
L=26; r=np.arange(-L,L+1); n=2*L+1
N1,N2=np.meshgrid(r,r,indexing='ij'); N1=N1.ravel(); N2=N2.ravel()
S=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); I=np.eye(n)
hop=np.kron(S,I)-np.kron(I,S)
w={0:1.0,1:-0.6,-1:0.4,2:0.3}
W=np.zeros(n*n)
for k,c in w.items(): W[(N1+N2)==k]=c
def K(z,s,eta): return hop+np.diag(v(z+N1*om+s/2)-v(z+N2*om-s/2)+eta*W)
z=0.377
for eta in (0.3,0.03):
    e,u=sl.eigh(K(z,0.0,eta),overwrite_a=True,check_finite=False,driver='evd')
    line=np.abs(N1-N2)<=2
    wt=(u[line]**2).sum(0)
    pos=(N1+N2)/2
    c=(pos[:,None]*u**2).sum(0); sp=np.sqrt(((pos**2)[:,None]*u**2).sum(0)-c**2)
    sel=(wt>0.5)&(np.abs(e)>1e-9)&(np.abs(e)<1.0)
    zero=(wt>0.5)&(np.abs(e)<=1e-9)
    print(f"eta={eta}: exact crossing, line modes with 1e-9<|d|<1: {sel.sum()}, max spread {sp[sel].max():.2f}; numerically zero modes: {zero.sum()}")
rng=np.random.default_rng(0)
eta=0.3
for d in (0.0,1e-5,-1e-7):
    smin=[]
    A0=K(z,0.0,eta)
    for s in rng.uniform(-1e-3,1e-3,60):
        e=sl.eigh(K(z,s,eta)-d*np.eye(n*n),eigvals_only=True,check_finite=False)
        smin.append(np.abs(e).min())
    smin=np.sort(smin)
    print(f"d={d:+.0e}: |s|<1e-3, quantiles of min|spec(K-d)| over 60 random s: min {smin[0]:.1e}  10% {smin[6]:.1e}  50% {smin[30]:.1e}",flush=True)
