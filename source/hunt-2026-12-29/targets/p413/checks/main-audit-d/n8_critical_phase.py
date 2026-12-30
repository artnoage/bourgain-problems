# Illustration for Theorem 4 / Prop. 23.7: v odd (not type II), phi such that a flat mode at the exact resonance has slope 0.
# Box, exact diagonalisation in double precision. No proof of anything.
import os
os.environ["OMP_NUM_THREADS"]="6"
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
om=(np.sqrt(5)-1)/2
def make(a2):
    xs=np.linspace(0,1,200001); f=lambda x: np.sin(2*np.pi*x)+a2*np.sin(4*np.pi*x)
    A=np.max(np.abs(f(xs))); v=lambda x:f(x)/A
    dv=lambda x:(2*np.pi*np.cos(2*np.pi*x)+4*np.pi*a2*np.cos(4*np.pi*x))/A
    return v,dv
def run(a2,lam,b,L,fdict,W0E):
    v,dv=make(a2)
    # critical point xc of v
    g=np.linspace(0.01,0.49,2000); d=dv(g); i=np.where(d[:-1]*d[1:]<0)[0][0]; xc=brentq(dv,g[i],g[i+1])
    n=np.arange(-L,L+1); N=len(n)
    h=lambda x: np.diag(v(x+n*om))+(np.eye(N,k=1)+np.eye(N,k=-1))/lam
    # tune x_* so that the one-particle mode at site b has slope exactly 0 (Hellmann-Feynman)
    def slope(x):
        w,U=eigh(h(x)); k=np.argmax(np.abs(U[b+L])); u=U[:,k]; return float(np.sum(u*u*dv(x+n*om)))
    x0=xc-b*om; ys=np.linspace(x0-0.02,x0+0.02,41); sl=np.array([slope(y) for y in ys]); j=np.where(sl[:-1]*sl[1:]<0)[0][0]
    xs=brentq(slope,ys[j],ys[j+1],xtol=1e-14)
    phi=-2*xs
    print(f"a2={a2} lam={lam} b={b}: xc={xc:.4f} x_*={xs%1:.6f} phi={phi%1:.6f}  slope of mode b: {slope(xs):.1e}; |phi-1/2|={abs((phi-0.5+0.5)%1-0.5):.3f}")
    W=np.array([[fdict.get(int(p-q),0.) for q in n] for p in n]).ravel()
    for s in (3e-2,3e-3,3e-4,3e-5):
        t=xs+s/2
        H0=np.kron(h(t),np.eye(N))+np.kron(np.eye(N),h(t+phi)); H=H0.copy(); H[np.arange(N*N),np.arange(N*N)]+=W
        for nm,M in (("W=0",H0),("W",H)):
            w,U=eigh(M,subset_by_value=(-W0E,W0E),driver='evr')
            P=(U**2).reshape(N,N,-1); n1=n[:,None,None]; n2=n[None,:,None]
            m1=(P*n1).sum((0,1)); m2=(P*n2).sum((0,1)); spread=np.sqrt((P*((n1-m1)**2+(n2-m2)**2)).sum((0,1)))
            inn=(np.abs(m1)<0.75*L)&(np.abs(m2)<0.75*L)
            near=inn&(np.abs(m1+m2)<1.5)&(np.abs(w)<20*s)
            print(f"  s={s:.0e} {nm:4s}: {inn.sum():4d} eigenvectors inside, rms spread median {np.median(spread[inn]):.2f}, max {spread[inn].max():.2f}; on the resonant antidiagonal (|E|<20s): {near.sum():3d}, max spread {spread[near].max() if near.any() else 0:.2f}, min|E|/s {np.min(np.abs(w[near]))/s if near.any() else 0:.1e}",flush=True)
f={0:0.6,1:0.3,-1:0.2}
run(0.4,30.,2,30,f,0.03)
run(0.8,30.,1,30,f,0.03)
run(0.8,30.,-3,30,{0:-0.7,1:0.1,-1:0.5},0.03)
