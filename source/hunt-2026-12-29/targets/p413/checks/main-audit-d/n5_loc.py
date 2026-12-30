# Illustration: eigenfunctions near E=0 and near f(k) for odd v (box, exact diagonalisation). No proof of anything.
import os
os.environ["OMP_NUM_THREADS"]="4"
import numpy as np
from scipy.linalg import eigh
om=(np.sqrt(5)-1)/2
def make(a2,a3):
    xs=np.linspace(0,1,20001); f=lambda x: np.sin(2*np.pi*x)+a2*np.sin(4*np.pi*x)+a3*np.sin(6*np.pi*x)
    A=np.max(np.abs(f(xs))); return lambda x:f(x)/A
def test(a2,a3,lam,phi,t,fdict,L,E0s,name):
    v=make(a2,a3); n=np.arange(-L,L+1); N=len(n)
    h=lambda x: np.diag(v(x+n*om))+(np.eye(N,k=1)+np.eye(N,k=-1))/lam
    W=np.array([[fdict.get(int(a-b),0.) for b in n] for a in n]).ravel()
    H=np.kron(h(t),np.eye(N))+np.kron(np.eye(N),h(t+phi)); H[np.arange(N*N),np.arange(N*N)]+=W
    for E0 in E0s:
        w,U=eigh(H,subset_by_value=(E0-0.03,E0+0.03),driver='evr')
        P=(U**2).reshape(N,N,-1); n1=n[:,None,None]; n2=n[None,:,None]
        m1=(P*n1).sum((0,1)); m2=(P*n2).sum((0,1)); spread=np.sqrt((P*((n1-m1)**2+(n2-m2)**2)).sum((0,1)))
        inn=(np.abs(m1)<0.7*L)&(np.abs(m2)<0.7*L)
        print(f"{name}: E near {E0:+.3f}: {inn.sum()} eigenvectors centred well inside; rms spread: median {np.median(spread[inn]):.2f}, 99% {np.quantile(spread[inn],.99):.2f}, max {spread[inn].max():.2f}",flush=True)
rng=np.random.default_rng(5)
for tr in range(2):
    t=rng.random()
    test(0.8,0.0,30.,0.37,t,{0:0.6,1:0.3,-1:0.2},30,[0.0,0.6,0.3],"odd v, phi=.37")
    test(0.0,0.0,30.,0.30,t,{0:0.6,1:0.3,-1:0.2},30,[0.0,0.6,0.3],"sin, phi=.30")
    test(0.0,0.0,30.,0.50,t,{0:0.6,1:0.3,-1:0.2},30,[0.0,0.6,0.3],"sin, phi=1/2 (excluded)")
