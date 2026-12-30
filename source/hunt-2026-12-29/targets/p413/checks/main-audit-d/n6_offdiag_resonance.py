# Energies near f(k), k != 0, type II only: v = c(sin 2pi x + a cos 6pi x) (not odd up to a shift for a != 0), phi = 1/2 + k*om + delta.
# (i) delta=0: exact bounded solution, singular value 0 at E=f(k); (ii) delta != 0: spread of the eigenvectors near f(k).
import os
os.environ["OMP_NUM_THREADS"]="8"
import numpy as np
from scipy.linalg import eigh
om=(np.sqrt(5)-1)/2; a=0.35
xs=np.linspace(0,1,20001); f0=lambda x: np.sin(2*np.pi*x)+a*np.cos(6*np.pi*x); A=np.max(np.abs(f0(xs))); v=lambda x:f0(x)/A
# test that v has no odd symmetry about any point: min over s of max_x |v(s+x)+v(s-x)|
ss=np.linspace(0,1,2001); print("min_s max_x |v(s+x)+v(s-x)| =",min(np.max(np.abs(v(s+xs[::20])+v(s-xs[::20]))) for s in ss)," ; max |v(x+1/2)+v(x)| =",np.max(np.abs(v(xs+.5)+v(xs))))
L=30; n=np.arange(-L,L+1); N=len(n); lam=30.
fd={0:0.6,1:0.35,-1:0.2,2:-0.45}
W=np.array([[fd.get(int(p-q),0.) for q in n] for p in n]).ravel()
def H(t,phi):
    h=lambda x: np.diag(v(x+n*om))+(np.eye(N,k=1)+np.eye(N,k=-1))/lam
    M=np.kron(h(t),np.eye(N))+np.kron(np.eye(N),h(t+phi)); M[np.arange(N*N),np.arange(N*N)]+=W; return M
rng=np.random.default_rng(11); t=rng.random()
for k in (1,2,0):
    phi=0.5+k*om
    M=H(t,phi); psi=np.array([[(-1.)**q if p-q==k else 0. for q in n] for p in n]).ravel()
    r=M@psi-fd[k]*psi
    print(f"k={k}: phi=1/2+k*om: ||(H-f(k))psi||/||psi|| = {np.linalg.norm(r)/np.linalg.norm(psi):.1e}")
    for d in (0.,1e-4,1e-3,1e-2,5e-2):
        w,U=eigh(H(t,phi+d),subset_by_value=(fd[k]-0.02,fd[k]+0.02),driver='evr')
        P=(U**2).reshape(N,N,-1); n1=n[:,None,None]; n2=n[None,:,None]
        m1=(P*n1).sum((0,1)); m2=(P*n2).sum((0,1)); sp=np.sqrt((P*((n1-m1)**2+(n2-m2)**2)).sum((0,1)))
        print(f"    delta={d:g}: eigenvectors with |E-f(k)|<0.02: {len(w)}, rms spread median {np.median(sp):.2f}, max {sp.max():.2f}")
