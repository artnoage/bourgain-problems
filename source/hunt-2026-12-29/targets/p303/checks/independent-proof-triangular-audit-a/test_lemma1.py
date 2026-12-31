# Lemma 1: (a) rank of dPi (7 = full) for s != 0, also when an off-diagonal entry vanishes; behaviour for s = 0.
# (b) lifting of piecewise linear paths in {S>0} by the horizontal ODE.
import numpy as np
from coins import *
rng=np.random.default_rng(7)
basis=[]
for i in range(3):
    E=np.zeros((3,3),complex);E[i,i]=1;basis.append(E)
for i in range(3):
    for j in range(i+1,3):
        E=np.zeros((3,3),complex);E[i,j]=E[j,i]=1/np.sqrt(2);basis.append(E)
        E=np.zeros((3,3),complex);E[i,j]=1j/np.sqrt(2);E[j,i]=-1j/np.sqrt(2);basis.append(E)
def dPi(C):
    # columns: images of i H C ; rows Re c0,Im c0,..., tr H
    M=np.zeros((7,9))
    for a,H in enumerate(basis):
        d=np.diag(1j*H@C); M[:6,a]=np.ravel(np.column_stack([d.real,d.imag])); M[6,a]=np.trace(H).real
    return M
def Pi(C): return np.diag(C).copy(), det(C)
def sv(C): return np.linalg.svd(dPi(C),compute_uv=False)[-1]
rows=[(abs(inv_data(C)['s']),sv(C)) for C in (haar(rng) for _ in range(4000))]
rows.sort(); print("4000 Haar coins: smallest singular value of dPi / |s| : min %.3f  max %.3f"%(min(b/a for a,b in rows),max(b/a for a,b in rows)))
# coins with C01=0, s != 0
m=9
for t in range(300):
    v=rng.normal(size=3)+1j*rng.normal(size=3); v[1]=0; v/=np.linalg.norm(v)
    u=rng.normal(size=3)+1j*rng.normal(size=3); u-=v*np.vdot(v,u); u/=np.linalg.norm(u)
    w=np.conj(np.cross(v,u)); C=np.array([v,u,w]); assert np.allclose(C@C.conj().T,np.eye(3))
    if abs(inv_data(C)['s'])>.02: m=min(m,sv(C)/abs(inv_data(C)['s']))
print("coins with C01=0, |s|>.02: min of smallest singular value/|s| = %.3f"%m)
# rank at s=0: symmetric unitary coins
C=haar(rng); C=C@C.T; print("symmetric coin: s=%.1e, smallest singular values"%inv_data(C)['s'],np.linalg.svd(dPi(C),compute_uv=False)[-2:])
def S(c,de):
    r=abs(c);e1=(r**2).sum();e2=(r[0]*r[1])**2+(r[1]*r[2])**2+(r[2]*r[0])**2
    return (1-e1)**2-4*e2+8*np.real(np.conj(de)*c.prod())
from scipy.linalg import expm
worst=0;n=0;signs=True
while n<40:
    C=haar(rng);c,de=Pi(C)
    if abs(inv_data(C)['s'])<.05: continue
    # piecewise linear path (3 random corners) in (c, arg delta)
    P=[np.append(np.column_stack([c.real,c.imag]).ravel(),np.angle(de))]
    for k in range(3): P.append(P[-1]+rng.normal(size=7)*.25)
    f=lambda q:(q[0:6:2]+1j*q[1:6:2],np.exp(1j*q[6]))
    N=600;ok=all(S(*f(P[k]+(P[k+1]-P[k])*x))>1e-3 for k in range(3) for x in np.linspace(0,1,101))
    if not ok: continue
    n+=1;s0=np.sign(inv_data(C)['s'])
    for k in range(3):
        v=(P[k+1]-P[k])
        def vel(C):
            a=np.linalg.pinv(dPi(C))@v
            return 1j*sum(x*H for x,H in zip(a,basis))
        for i in range(N):   # Lie group RK4 (left trivialised by exponentials)
            h=1/N;k1=vel(C);k2=vel(expm(h/2*k1)@C);k3=vel(expm(h/2*k2)@C);k4=vel(expm(h*k3)@C)
            C=expm(h/6*(k1+2*k2+2*k3+k4))@C
    c1,d1=Pi(C);e=max(np.max(abs(c1-f(P[-1])[0])),abs(d1-f(P[-1])[1]));worst=max(worst,e);signs&=(np.sign(inv_data(C)['s'])==s0)
print("40 lifted piecewise linear paths: worst end point error %.1e, sign of s kept: %s"%(worst,signs))
