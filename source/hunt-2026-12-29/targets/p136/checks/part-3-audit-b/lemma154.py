#!/usr/bin/env python3
"""Audit B: attack on Lemma 15.4 (second claim).
Scaling s = L_1 t, L_1 = w^(-1/2):  I_i(gamma)/w^(1/2) >= Phi := int_0^1 [ |d'(t)|^2/2 + sum_j omega_j( xi + t L_1 n_i + d(t) ) ] dt,
where d(0)=0 and 1-cos(phi)=|gamma'-n_i|^2/2 (the constraint |gamma'|=1 is dropped, so Phi is a LOWER value).
We minimize Phi over d(.) in V_1 (coordinates z,y_0..y_m with the exact metric (15.15)), over y with |y|_inf=r (one component
fixed to +-r), over the speeds u_j>=0 of the phases sigma'_j (free parameters), for random codes sigma_j in {A,B} and random types slow/fast.
Lemma 15.4 claims Phi >= c_5 Lam^-2 r^4 with (m+1)^4 <= c Lam^2; the proof gives Phi >= c (r/(m+1))^4."""
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def metric(m):
    # |v(z,y)|^2 = X^T M X, X=(z,y_0..y_m)
    n=m+2; M=np.zeros((n,n))
    def add(c): M[:]=M+10*np.outer(c,c)
    for j in range(m+1):
        yj=np.zeros(n); yj[1+j]=1; yj1=np.zeros(n)
        if j<m: yj1[2+j]=1
        z=np.zeros(n); z[0]=2.0**-j
        add(yj1-yj); add(yj1+yj-z); add(yj1); add(z)
    return M
def forms(m):
    n=m+2; A=np.zeros((m+1,n)); B=np.zeros((m+1,n))
    for j in range(m+1):
        A[j,1+j]-=1; B[j,1+j]+=1; B[j,0]-=2.0**-j
        if j<m: A[j,2+j]+=1; B[j,2+j]+=1
    return A,B
def attack(m,r,nt=40,starts=30,vary_speed=True):
    M=metric(m); A,B=forms(m); n=m+2; h=1.0/nt; tm=(np.arange(nt)+.5)*h
    best=(9e9,)
    for st in range(starts):
        code=rng.integers(0,2,m+1)         # 0: sigma=A, 1: sigma=B
        fast=rng.random(m+1)<rng.choice([0,0,.3])
        Sg=np.where(code[:,None]==0,A,B); Sp=np.where(code[:,None]==0,B,A)
        j0=rng.integers(0,m+1); sgn=rng.choice([-1,1])
        def unpack(q):
            y=q[:m+1].copy(); y[j0]=sgn*r; u=q[m+1:2*(m+1)]; d=q[2*(m+1):].reshape(nt,n); return y,u,d
        def f(q):
            y,u,d=unpack(q)
            X=np.vstack([np.zeros(n),d]); dm=np.diff(X,axis=0)/h
            kin=.5*h*np.einsum('ti,ij,tj->',dm,M,dm); gk=dm@M           # derivative wrt d_t: gk_t-gk_{t+1}
            mid=.5*(X[1:]+X[:-1])
            x0=np.concatenate([[0],y])
            a=(x0+mid)@Sg.T; b=(x0+mid)@Sp.T+np.outer(tm,u)
            ca,sa=1-np.cos(a),np.sin(a); cb,sb=1-np.cos(b),np.sin(b)
            cb2=np.where(fast,1.0,cb); sb2=np.where(fast,0.0,sb)
            val=kin+h*(ca*cb2).sum()
            ga=h*sa*cb2; gb=h*ca*sb2
            gmid=ga@Sg+gb@Sp
            gd=gk.copy(); gd[:-1]-=gk[1:]
            gd+=.5*gmid; gd[:-1]+=.5*gmid[1:]
            gy=gmid.sum(0)[1:]; gy[j0]=0
            gu=(gb*tm[:,None]).sum(0) if vary_speed else 0*u
            return val,np.concatenate([gy,gu,gd.ravel()])
        q0=np.concatenate([rng.uniform(-r,r,m+1),(rng.choice([0,1,1],m+1)*10**rng.uniform(-3,1.5,m+1))*(vary_speed),np.zeros(nt*n)])
        bnd=[(-r,r)]*(m+1)+[(0,None)]*(m+1)+[(None,None)]*(nt*n)
        res=minimize(f,q0,jac=True,bounds=bnd,method='L-BFGS-B',options=dict(maxiter=4000,maxfun=6000,ftol=1e-16,gtol=1e-11))
        if res.fun<best[0]:
            y,u,d=unpack(res.x); best=(res.fun,y,u,code,fast,j0)
    return best
if __name__=="__main__":
    print("  m     r      min Phi      Phi/r^4    Phi*(m+1)/r^4   Phi*(m+1)^4/r^4")
    for m in (0,1,2,3,5,8):
        for r in (0.1,0.03):
            b=attack(m,r,starts=24 if m<5 else 14)
            print("%3d  %5.2f  %.4e  %.4e  %.4e   %.4e   y=%s u=%s"%(m,r,b[0],b[0]/r**4,b[0]*(m+1)/r**4,b[0]*(m+1)**4/r**4,np.round(b[1]/r,2),np.round(b[2]/r,2)))
