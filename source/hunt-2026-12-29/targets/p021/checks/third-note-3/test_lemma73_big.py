"""Lemma 7.3 for theta = z*B_N, xi = 1, larger N: does dist(U(1,.),E) stay bounded while U(1,1) = sum d0_l(1) grows like log N?
Symmetry zeta -> conj(zeta) is used: real unknowns, half of the circle."""
import numpy as np, cvxpy as cp, time, sys
from test_lemma73 import fejer_values, Phi, d0_l
def run(N, L=None):
    r=0.5**(1/N); lam=r*np.exp(2j*np.pi*np.arange(N)/N); zeros=[0.0]+list(lam)
    if L is None: L=int(np.floor(np.log2(1/(1-r))))+1
    # columns: 1/z ; for j: symmetrised real and imaginary parts
    pts=np.unique(np.concatenate([np.linspace(0,np.pi,12*N+1), np.geomspace(0.01/N,np.pi,300)]))
    z=np.exp(1j*pts)
    cols=[1/z]
    for j in range(0,N//2+1):
        a=(1-r)/(z-lam[j]); b=(1-r)/(z-np.conj(lam[j]))
        cols.append((a+b)/2)
        if j not in (0,N//2): cols.append((1j*a-1j*b)/2)      # coefficient i at lam_j, -i at conj(lam_j)
    A=np.array(cols).T
    d0=[d0_l(l,1.0,zeros) for l in range(L+1)]
    U=sum(d0[l]*Phi(l,z) for l in range(L+1))
    x=cp.Variable(A.shape[1]); t=cp.Variable()
    Re=A.real@x-U.real; Im=A.imag@x-U.imag
    prob=cp.Problem(cp.Minimize(t),[cp.norm(cp.vstack([Re,Im]),axis=0)<=t])
    prob.solve(solver=cp.CLARABEL)
    # check on a finer grid
    pf=np.unique(np.concatenate([np.linspace(0,np.pi,60*N+1), np.geomspace(0.001/N,np.pi,2000)])); zf=np.exp(1j*pf)
    cf=[1/zf]
    for j in range(0,N//2+1):
        a=(1-r)/(zf-lam[j]); b=(1-r)/(zf-np.conj(lam[j]))
        cf.append((a+b)/2)
        if j not in (0,N//2): cf.append((1j*a-1j*b)/2)
    up=np.abs(np.array(cf).T@x.value-sum(d0[l]*Phi(l,zf) for l in range(L+1))).max()
    return sum(d0),t.value,up
for N in (8,16,32,64,128,256):
    t0=time.time(); s,v,up=run(N)
    print('N=%4d  U(1,1)=sum d0_l = %.3f   dist(U(1,.),E): grid value %.4f, value of the found approximant on a 5 times finer grid %.4f   (%.0fs)'%(N,s,v,up,time.time()-t0)); sys.stdout.flush()
