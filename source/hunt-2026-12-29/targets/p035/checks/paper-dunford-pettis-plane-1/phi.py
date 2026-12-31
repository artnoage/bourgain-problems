#!/usr/bin/env python3
"""Appendix G, §3: Upsilon, Phi and their second derivatives, exactly (Poisson-binomial law of the number of large terms, Gauss quadrature).
Tests of Lemma G4 and Lemma G5 for random data; own code."""
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(1)
# density f in C_c^infty((1,2)) and its distribution function on a fine grid
G=20001; w=np.linspace(1,2,G); x=(w-1)*(2-w)
f=np.where(x>0,np.exp(-1/np.maximum(x,1e-300)),0.0); dw=w[1]-w[0]; Z=np.trapezoid(f,w); f/=Z
F=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*dw)]); F/=F[-1]
def fF(v): return np.interp(v,w,F,left=0.0,right=1.0)
def ff(v): return np.interp(v,w,f,left=0.0,right=0.0)
Es=np.trapezoid(w*f,w)
# even functions rho0, rho1: second derivatives given by smooth cut-offs
def smoothstep(t):   # C^infty, 0 for t<=0, 1 for t>=1
    t=np.clip(t,0,1); a=np.where(t>0,np.exp(-1/np.maximum(t,1e-300)),0); b=np.where(t<1,np.exp(-1/np.maximum(1-t,1e-300)),0); return a/(a+b)
Zg=np.linspace(0,60,1200001); dz=Zg[1]-Zg[0]
r0pp=2*(1-smoothstep(Zg-1)); r1pp=1.5*smoothstep(2*Zg-1)          # rho1''=0 on [0,1/2], =1.5 (>=1) for z>=1
def cum(g): return np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*dz)])
r0p=cum(r0pp); r0=cum(r0p); r1p=cum(r1pp); r1=cum(r1p)
r0inf=r0p[-1]
def rho(j,z,t):
    a=np.abs(z)/t; s=np.sign(z)
    if j==0:
        big=a>50
        v=np.where(big,r0[int(50/dz)]+r0inf*(a-50),np.interp(np.minimum(a,50),Zg,r0)); d=np.interp(np.minimum(a,50),Zg,r0p); dd=np.interp(np.minimum(a,50),Zg,r0pp)
    else:
        big=a>50; k=int(50/dz); e=a-50
        v=np.where(big,r1[k]+r1p[k]*e+0.75*e*e,np.interp(np.minimum(a,50),Zg,r1)); d=np.where(big,r1p[k]+1.5*e,np.interp(np.minimum(a,50),Zg,r1p)); dd=np.interp(np.minimum(a,50),Zg,r1pp)
    return t*t*v,t*s*d,dd
def pbin_le(p,K):
    """P(number of successes <= K) for K given, vectorized in u: p has shape (nlabels,nu)"""
    nu=p.shape[1]; P=np.zeros((max(K,-1)+2,nu)); 
    if K<0: return np.zeros(nu)
    P=np.zeros((K+1,nu)); P[0]=1
    for row in p:
        Q=P*(1-row); Q[1:]+=P[:-1]*row; P=Q
    return P.sum(0)
gx,gw=leggauss(400); W=1.5+0.5*gx; WW=0.5*gw
fW=ff(W)
def Ups(r,s,t0):
    """value, gradient, Hessian of Upsilon in r_1..r_q"""
    q=len(r); R=np.concatenate([np.full(s,t0),r]); n=len(R)
    # value by the layer cake formula
    top=2*R.max(); pts=np.unique(np.concatenate([[t0],R[R>0.25*t0],2*R[R>0.25*t0],[top]])); pts=pts[pts>=t0]
    val=s*t0
    for a,b in zip(pts[:-1],pts[1:]):
        if b-a<1e-15: continue
        u=(a+b)/2+(b-a)/2*gx[::1]; ww=(b-a)/2*gw
        with np.errstate(divide='ignore'):
            p=np.array([1-fF(u/x) if x>0 else np.zeros_like(u) for x in R])
        # E min(s,#)= sum_{k<s} P(#>k)
        val+=np.sum(ww*sum(1-pbin_le(p,k) for k in range(s)))
    g=np.zeros(q); H=np.zeros((q,q))
    for j in range(q):
        rj=r[j]
        if rj<=t0/2: continue
        u=rj*W
        p=np.array([1-fF(u/x) if x>0 else np.zeros_like(u) for x in R])
        o=[i for i in range(n) if i!=j+s]
        g[j]=np.sum(WW*W*fW*pbin_le(p[o],s-1))
        for m in range(q):
            if m==j or r[m]<=t0/2: continue
            o2=[i for i in o if i!=m+s]
            h=pbin_le(p[o2],s-1)-pbin_le(p[o2],s-2)
            H[j,m]=-np.sum(WW*W*fW*h*(u/r[m]**2)*ff(u/r[m]))
        # second derivative: int w^2 f H'(r_j w) dw, H'=sum over m of (H1-H2) f(u/r_m)/r_m
        tot=0
        for m in range(n):
            if m==j+s or R[m]<=0: continue
            o2=[i for i in o if i!=m]
            h=pbin_le(p[o2],s-1)-pbin_le(p[o2],s-2)
            tot+=np.sum(WW*W*W*fW*h*ff(u/R[m])/R[m])
        H[j,j]=tot
    return val,g,H
def Phi(z,s,t,t0):
    a0,b0,c0=rho(0,z,t); a1,b1,c1=rho(1,z,t)
    v,g,H=Ups(a1,s,t0)
    val=a0.sum()+v; gr=b0+g*b1
    HH=np.diag(c0+g*c1)+H*np.outer(b1,b1)
    return val,gr,HH
def t0_of(t,eb): return min(eb**2,0.5*min(t)**2*np.interp(1.0,Zg,r1))
if __name__=='__main__':
    # check derivatives by differences
    s=2; q=5; eta=np.array([.02,.01,.03,.004,.05])**2; eb=np.sqrt(eta).sum(); t=np.sqrt(eta)/(16*eb); t0=t0_of(t,eb)
    z=np.array([.3,-.02,.25,.0,.31]); v,g,H=Phi(z,s,t,t0); h=1e-5
    gn=np.array([(Phi(z+h*e,s,t,t0)[0]-Phi(z-h*e,s,t,t0)[0])/(2*h) for e in np.eye(q)])
    Hn=np.array([(Phi(z+h*e,s,t,t0)[1]-Phi(z-h*e,s,t,t0)[1])/(2*h) for e in np.eye(q)])
    print('gradient error',np.abs(g-gn).max(),' Hessian error',np.abs(H-Hn).max(),' max|H|',np.abs(H).max(),' sum t_m',t.sum())
    worst=dict(val=0,val2=-9,grad=0,gradm=0,lowS=9,upS=0,c_off=0,c_diag=0,mineig=9,iv0=-9,ivn=0,b=9)
    for it in range(4000):
        s=int(rng.integers(1,4)); q=int(rng.integers(1,9))
        eta=(10**rng.uniform(-4,0,q))**2; eb=np.sqrt(eta).sum()
        k=rng.uniform(.05,1)/eb; eta*=k*k; eb*=k
        t=np.sqrt(eta)/(16*eb); t0=t0_of(t,eb)*rng.uniform(.01,1)
        mode=rng.integers(0,4)
        if mode==0: z=rng.uniform(-1,1,q)
        elif mode==1: z=np.clip(t*rng.normal(size=q)*3,-1,1)
        elif mode==2: z=np.clip(rng.uniform(.8,1.2)*np.ones(q)*10**rng.uniform(-3,0)*rng.choice([-1,1],q),-1,1)
        else: z=np.where(rng.random(q)<.5,rng.uniform(-.4999,.4999,q)*t,rng.uniform(-1,1,q))
        v,g,H=Phi(z,s,t,t0)
        worst['val']=max(worst['val'],v/(2*s+1)); worst['val2']=max(worst['val2'],(v-(2*s*t0+3*(z**2).sum())))
        worst['grad']=max(worst['grad'],np.abs(g).sum()/(4*s+1)); nz=np.abs(z)>1e-12
        if nz.any(): worst['gradm']=max(worst['gradm'],(np.abs(g[nz])/np.abs(z[nz])).max())
        worst['mineig']=min(worst['mineig'],np.linalg.eigvalsh((H+H.T)/2)[0])
        a1=rho(1,z,t)[0]; _,gu,Hu=Ups(a1,s,t0)
        for j in range(q):
            for m in range(q):
                if a1[j]>0 and a1[m]>0:
                    if j!=m: worst['c_off']=max(worst['c_off'],abs(Hu[j,m])*np.sqrt(a1[j]*a1[m]))
                    else: worst['c_diag']=max(worst['c_diag'],Hu[j,j]*a1[j])
        # S
        S=rng.permutation(q)[:int(rng.integers(0,min(s,q)+1))]; mS=np.zeros(q,bool); mS[S]=True
        zS=np.where(mS,z,0); _,_,HS=Phi(zS,s,t,t0)
        if len(S):
            e=np.linalg.eigvalsh((HS+HS.T)[np.ix_(S,S)]/2); worst['lowS']=min(worst['lowS'],e[0]); worst['upS']=max(worst['upS'],e[-1])
        exc=(np.abs(z)>t/2)&~mS; n=exc.sum()
        for _ in range(5):
            vv=rng.normal(size=q)*10**rng.uniform(-2,0,q)
            d=abs(vv@H@vv-(vv*mS)@HS@(vv*mS)); base=2*(vv[~mS]**2).sum()
            if n==0: worst['iv0']=max(worst['iv0'],d-base)
            else: worst['ivn']=max(worst['ivn'],(d-base)/((1+n)*((vv[mS]**2).sum()+(vv[exc]**2).sum())))
    print(worst); print('E varsigma',Es)
