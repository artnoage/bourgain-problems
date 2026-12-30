"""two-parameter family of coins around a symmetric A3^- point; (h,g) -> critical levels -> (lambda,eps) of the normal form P=s'+uY^2+vY-Y^4, u=6 lam^2, v=(-8+eps)lam^3"""
import mpmath as mp, numpy as np
from nf import *
from crit import terms,P,newton,alllevels
import os
DATA=dict(a='0.86',v1='0.92',v2='1.14',tau='0.91',T00='-0.53')
if os.environ.get('COIN2'): DATA=dict(a='0.6',v1='1.1',v2='-0.7',tau='-0.8',T00='-0.9')
if os.environ.get('COIN3'): DATA=dict(a='0.71',v1='0.92',v2='1.14',tau='-1.29',T00='-0.44')
if os.environ.get('COIN4'): DATA=dict(a='0.78',v1='0.8',v2='-1.2',tau='1.1',T00='-0.6')
D={k:mp.mpf(v) for k,v in DATA.items()}
def fam(h,g):
    v1,v2=D['v1'],D['v2']; nv=mp.sqrt(v1*v1+v2*v2)
    return coin(D['a'],Tmat(v1*v1+h,v1*v2,D['tau'],v2*v2+h,(0,0),(-g*v2/nv,g*v1/nv),D['T00']))
def npterms(tm):
    c=np.array([complex(t[0]) for t in tm]); e=np.array([[t[1],t[2],t[3]] for t in tm],float); return c,e
def nnewton(c,e,X,it=80):
    """vectorised Newton for (p,p_1,p_2)=0"""
    X=X.astype(complex).copy()
    for _ in range(it):
        E=np.exp(1j*(X@e.T))*c           # (n,16)
        F=np.stack([E.sum(1),(E*(1j*e[:,0])).sum(1),(E*(1j*e[:,1])).sum(1)],1)
        J=np.empty((len(X),3,3),complex)
        for i,m in enumerate([np.ones(16),1j*e[:,0],1j*e[:,1]]):
            for j in range(3): J[:,i,j]=(E*(m*1j*e[:,j])).sum(1)
        dx=np.zeros_like(X)
        for q in range(len(X)):
            try: dx[q]=np.linalg.solve(J[q],-F[q])
            except np.linalg.LinAlgError: dx[q]=1e-3*(1+q%3)
        nn=np.linalg.norm(dx,axis=1); f=np.minimum(1,0.3/np.maximum(nn,1e-300)); X=X+dx*f[:,None]
    return X,nn
def nearlevels(C,rmax,N=60,smax=0.3):
    tm=terms(C); c,e=npterms(tm); a=float(D['a']); b=(1-a*a)**.5
    rho=np.linspace(-1,1,2*N+1)*float(rmax)+1e-3*float(rmax)*np.sin(np.arange(2*N+1))
    X=np.stack([2*b*rho*float(D['v2']),-2*a*rho*float(D['v1']),0*rho],1); X[:,2]+=1e-4*float(rmax)
    Y,nn=nnewton(c,e,X); sol=[]
    for y,r in zip(Y,nn):
        if r>1e-9 or abs(y[0])>6*rmax or abs(y[1])>6*rmax or abs(y[2])>smax: continue
        if any(np.linalg.norm(y-z)<1e-6 for z in sol): continue
        sol.append(y)
    out=[]
    for y in sol:
        x=newton(tm,[mp.mpc(q) for q in y])
        if x is not None and all(mp.norm(x-y2)>1e-12 for y2 in out): out.append(x)
    return out
def crits(e):
    r=mp.polyroots([-4,-12,0,e],maxsteps=200,extraprec=200); r=sorted(r,key=lambda z:mp.re(z)); return [-(e*t-4*t**3-t**4) for t in r]
def params(sols):
    """three critical points (real s): returns lam, eps, s_mid ; the close pair is the fold pair"""
    s=sorted([mp.re(x[2]) for x in sols]); 
    if len(s)!=3: return None
    # the far one is the extremum
    far=s[0] if abs(s[1]-s[0])>abs(s[2]-s[1]) else s[2]; pr=[x for x in s if x!=far]; mid=sum(pr)/2; d=abs(pr[0]-pr[1])/2
    T=d/abs(far-mid)
    f=lambda e:(lambda c:abs(c[1]-c[2])/2/abs(c[0]-(c[1]+c[2])/2)-T)(crits(e))
    e=mp.findroot(f,(12*(27*T/4/mp.mpf(12)**.5*mp.sqrt(12)*mp.sqrt(12)/12)**(mp.mpf(2)/3),0.05),solver='secant',tol=1e-30,maxsteps=200)
    c=crits(e); lam=(abs(far-mid)/abs(c[0]-(c[1]+c[2])/2))**(mp.mpf(1)/4)
    return lam,e,mid,far,d
if __name__=="__main__":
    mp.mp.dps=40
    for h,g in ((0,0.2),(0.01,0.2),(-0.01,0.2),(0,0.05),(0.01,0.05),(-0.01,0.05),(0.02,0.05),(-0.02,0.05)):
        C=fam(mp.mpf(h),mp.mpf(g)); sol=nearlevels(C,rmax=3*g); print(h,g,[(mp.nstr(x[0],8),mp.nstr(x[1],8),mp.nstr(x[2],10)) for x in sol],flush=True)
