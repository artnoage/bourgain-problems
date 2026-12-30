"""Theorem 3 (contact interaction and the interaction 1_{-1,0,1}, theta2=theta1+1/2+k omega):
 - H_eps psi = eps w(k) psi for psi=(-1)^{n2} on the line n1-n2=k (exact check on a box, interior sites)
 - conservation law (9.2), - growth of time averaged moments against eps=0.
Box with Dirichlet conditions, Chebyshev time stepping. Double precision."""
import numpy as np
from scipy.special import jv
om=(np.sqrt(5)-1)/2
def setup(lam,th1,k,L,w,eps):
    n=np.arange(-L,L+1)
    th2=th1+0.5+k*om
    V=2*lam*np.cos(2*np.pi*(th1+n*om))[:,None]+2*lam*np.cos(2*np.pi*(th2+n*om))[None,:]
    D=n[:,None]-n[None,:]
    V=V+eps*w(D)
    return n,D,V
def apply(V,f):
    g=V*f
    g[1:,:]+=f[:-1,:]; g[:-1,:]+=f[1:,:]; g[:,1:]+=f[:,:-1]; g[:,:-1]+=f[:,1:]
    return g
def evolve(V,f,dt,R):
    # exp(-i dt H) f by Chebyshev, spectrum in [-R,R]
    z=dt*R; m=int(z+12*z**(1/3)+25)
    c=jv(np.arange(m+1),z)
    T0=f; T1=apply(V,f)/R
    out=c[0]*T0+2*(-1j)*c[1]*T1
    for j in range(2,m+1):
        T2=2*apply(V,T1)/R-T0
        out=out+2*(-1j)**j*c[j]*T2
        T0,T1=T1,T2
    return out
def eigfun_check(lam,th1,k,L,w,eps):
    n,D,V=setup(lam,th1,k,L,w,eps)
    psi=np.where(D==k,(-1.0)**n[None,:],0.0)
    r=apply(V,psi)-eps*w(np.array(k))*psi
    return abs(r[2:-2,2:-2]).max()
contact=lambda k0: (lambda D: (D==k0)*1.0)
w3=lambda D:(abs(D)<=1)*1.0
alt=lambda D:np.where(np.asarray(D)%2==0,1.0,-1.0)
print("bounded solution residual:",[eigfun_check(1.5,0.1234,k,30,w,0.7) for k,w in ((0,contact(0)),(3,contact(3)),(2,w3),(0,w3),(1,alt))])
def run(lam,th1,k,L,w,eps,T,dt,q=(1.5,2.0)):
    n,D,V=setup(lam,th1,k,L,w,eps)
    R=4+4*lam+abs(eps)*1.0+0.01
    f=np.zeros((2*L+1,2*L+1),complex)
    a=L; b=L-k  # site n=(0,-k)
    f[a,b]=1
    X=np.maximum(abs(n)[:,None],abs(n)[None,:])
    sgn=(-1.0)**n
    line=[(i,i-k) for i in range(2*L+1) if 0<=i-k<=2*L]
    I=np.array([i for i,j in line]); J=np.array([j for i,j in line])
    e=eps*w(np.array(k))
    acc={qq:0.0 for qq in q}; rec=[]; steps=int(T/dt); maxdev=0; nxt=10
    s0=sgn[b]
    for s in range(1,steps+1):
        f=evolve(V,f,dt,R)
        p=abs(f)**2
        for qq in q: acc[qq]+=((1.0+X)**qq*p).sum()
        tr=(f[I,J]*sgn[J]).sum()*s0
        maxdev=max(maxdev,abs(tr-np.exp(-1j*e*s*dt)))
        if s*dt>=nxt:
            rec.append((s*dt,)+tuple(acc[qq]/s for qq in q)+(p[X>L-5].sum(),)); nxt*=2
    return rec,maxdev,abs(p.sum()-1)
import sys
for lam,k,w,name in ((1.5,0,contact(0),'contact k=0'),(1.5,2,w3,'1_{-1,0,1}, k=2')):
    for eps in (0.0,0.3,1.5):
        rec,dev,un=run(lam,0.1234,k,60,w,eps,6000,0.5)
        print(name,"eps",eps,"max |trace - e^{-iEt}| = %.2e"%dev,"norm defect %.1e"%un)
        print("   T, avg moment q=1.5, q=2, mass near the edge")
        for r in rec: print("   %8.1f  %10.4f  %10.4f  %.1e"%r)
        sys.stdout.flush()
