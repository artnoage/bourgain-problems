"""High-precision check of the formula for (d_t-Delta)Psi0 used in test2 (finite differences with 60 digits)."""
import numpy as np, mpmath as mp
import importlib.util, sys, io, contextlib
src = open('test2_energy_pointwise.py').read().split("\nrun(1.2")[0]
exec(src)
mp.mp.dps = 60
rng = np.random.default_rng(11)
def psi_mp(W, t, x, w, k0, Th, eta):
    fs=[];phs=mp.mpf(0)
    for v in W:
        f=mp.mpf(0);h=[mp.mpf(0)]*3
        for a,H,d,d2 in zip(v.A,v.H,v.dz,v.d2):
            # recompute d2 exactly from d for consistency
            dd=[mp.mpf(float(c)) for c in d]; q=sum(c*c for c in dd)
            e=mp.expjpi(2*sum(c*y for c,y in zip(dd,x)))*mp.exp(-4*mp.pi**2*t*q)
            f+=(mp.mpc(complex(a))*e).real
            for l in range(3): h[l]+=(mp.mpc(complex(H[l]))*e).real
        fs.append(f); phs+=sum((c/f)**2 for c in h)
    z=mp.mpf(1)
    for f in fs: z*=f**w
    return z*(1+z/Th)**(-k0)*(1-eta*phs)
worst=0
for tr in range(12):
    mu=.02;kap=.12*mu
    C=np.array([1.,1.]); 
    if tr%2: C[tr%4//2]=10**(-2*rng.random())
    b=10**(-rng.random()); ev=np.exp(rng.uniform(np.log(b),np.log(1/b)))
    vp=np.array([-C[1],C[0],0])/np.hypot(*C); B=ev*np.outer(vp,vp); B[2,2]=1
    W=[make_wave(j,C[j],B,mu,kap,4,tr%3==0) for j in range(2)]
    dmax=max(np.sqrt(v.d2).max() for v in W)
    t=np.array([0.02/dmax**2*10**rng.uniform(-1,1)]); x=rng.normal(size=(1,3))/dmax
    q=1.5;k0=.2;w=q/2/(1-k0);Th=.7;eta=.01
    r=quantities(W,t,x,w,k0,Th,eta)
    tt=mp.mpf(float(t[0])); xx=[mp.mpf(float(c)) for c in x[0]]
    h=mp.mpf(10)**-15/mp.mpf(float(dmax)); ht=mp.mpf(10)**-15*tt
    F=lambda a,b: psi_mp(W,a,b,mp.mpf(w),mp.mpf(k0),mp.mpf(Th),mp.mpf(eta))
    P0=F(tt,xx); lap=mp.mpf(0)
    for m in range(3):
        xp=list(xx);xm=list(xx);xp[m]+=h;xm[m]-=h
        lap+=(F(tt,xp)+F(tt,xm)-2*P0)/h**2
    dt=(F(tt+ht,xx)-F(tt-ht,xx))/(2*ht)
    val=dt-lap
    rel=abs(float(val)-r['E'][0])/(r['Phi'][0]*r['D2t'][0])
    worst=max(worst,rel)
print("max relative error of the formula for (d_t-Lap)Psi0:",worst)
