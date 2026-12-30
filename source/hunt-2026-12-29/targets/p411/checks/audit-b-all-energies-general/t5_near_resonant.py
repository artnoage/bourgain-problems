# Attempt to break Theorem 1: tau=+1, line n1-n2=p with x-y+p*om = s small, U = eta*u(n1-n2) (one diagonal / periodic along the diagonal)
import numpy as np, scipy.linalg as sl, sys, time
om=(5**.5-1)/2
lam,mu=4.0,0.9
def v(x):  return 2*lam*np.cos(2*np.pi*x)+2*mu*np.sin(4*np.pi*x)
L=30
r=np.arange(-L,L+1); n=2*L+1
N1,N2=np.meshgrid(r,r,indexing='ij'); N1=N1.ravel(); N2=N2.ravel()
S=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); I=np.eye(n)
hop=np.kron(S,I)-np.kron(I,S)
def test(x,s,p,U,E0win=None):
    # phases (x, y) with x-y+p*om=s  => y=x+p*om-s
    y=x+p*om-s
    pot=v(x+N1*om)-v(y+N2*om)+U(N1,N2)
    A=hop+np.diag(pot)
    e,w=sl.eigh(A,overwrite_a=True,check_finite=False,driver='evd')
    # modes that live on the line n1-n2=p: weight in |n1-n2-p|<=2 >= 1/2, centre within |n1+n2|<=L
    line=np.abs(N1-N2-p)<=2
    wt=(w[line]**2).sum(0)
    c=((N1+N2)/2*(w.T**2)).sum(1); sp=np.sqrt((((N1+N2)/2)**2*(w.T**2)).sum(1)-c**2)
    ipr=(w**4).sum(0)
    sel=(wt>0.5)&(np.abs(c)<L*0.6)
    return e,ipr,sp,sel,wt
if __name__=="__main__":
    rng=np.random.default_rng(1)
    x=0.2137
    print("U=eta*1[n1=n2], p=0; line modes: number, energies range, median and max spread along the diagonal, min IPR")
    for s in (0.05,0.005,0.0005):
        for eta in (0.0,0.1*s,s,10*s,100*s):
            if eta>1: continue
            e,ipr,sp,sel,wt=test(x,s,0,lambda a,b: eta*(a==b))
            near=sel&(np.abs(e-eta)<20*max(s,0)+3*eta)
            print(f"s={s:.4f} eta={eta:.5f}: line modes {near.sum()}  spread median {np.median(sp[near]):.2f} max {sp[near].max():.2f} min IPR {ipr[near].min():.3f}",flush=True)
    print("periodic along the diagonal: U=eta*1[n1=n2]*(-1)^n1")
    for s,eta in ((0.05,0.005),(0.005,0.0005),(0.005,0.05),(0.0005,0.05)):
        e,ipr,sp,sel,wt=test(x,s,0,lambda a,b: eta*(a==b)*(-1.0)**a)
        near=sel&(np.abs(e)<20*s+3*eta)
        print(f"s={s:.4f} eta={eta:.5f}: line modes {near.sum()}  spread median {np.median(sp[near]):.2f} max {sp[near].max():.2f} min IPR {ipr[near].min():.3f}",flush=True)
    print("exact resonance s=0:")
    for eta in (0.001,0.05):
        e,ipr,sp,sel,wt=test(x,0.0,0,lambda a,b: eta*(a==b))
        near=sel&(np.abs(e-eta)<4*eta)
        print(f"s=0 eta={eta}: line modes {near.sum()} spread median {np.median(sp[near]):.2f} max {sp[near].max():.2f} min IPR {ipr[near].min():.3f}",flush=True)
