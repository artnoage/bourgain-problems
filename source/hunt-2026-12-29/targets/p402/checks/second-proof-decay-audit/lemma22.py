"""Numerical attack on Lemma 2.2.
(a) area of {z in E:|G(z)|<=s}/(s/sigma)^2 over random configurations, with adversarial choice of alpha'/alpha;
(b) the oscillatory integral  I = int e^{-i lam Re(alpha/(z-w)-alpha'/(z-w'))} b(z) dz, lam = T tau, against
    (tau/sigma)^2 + (1+log(sigma/tau))/(lam sigma)   (here phi linear, so tau enters only through lam and sigma>=tau).
"""
import numpy as np, math
rng=np.random.default_rng(5)
R=1.0
def grid(n,L=2.2):
    x=np.linspace(-L,L,n); h=x[1]-x[0]; X,Y=np.meshgrid(x,x); return X+1j*Y,h
Z,h=grid(1601)
worst=0
for trial in range(400):
    w=(rng.uniform(-1,1)+1j*rng.uniform(-1,1))
    sig=10**rng.uniform(-2.5,0)
    w2=w+sig*np.exp(2j*np.pi*rng.uniform())
    eps0=0.3
    a=np.exp(2j*np.pi*rng.uniform())*rng.uniform(0.5,2)
    # adversarial: choose alpha' so that G vanishes at a random point z0 of E
    z0=rng.uniform(-2,2)+1j*rng.uniform(-2,2)
    if min(abs(z0-w),abs(z0-w2))<eps0: continue
    a2=a*(z0-w2)**2/(z0-w)**2
    E=(np.abs(Z-w)>=eps0)&(np.abs(Z-w2)>=eps0)
    G=a/(Z-w)**2-a2/(Z-w2)**2
    for s in 10**np.linspace(-3,0.5,15):
        if s/sig*1.0<6*h: continue      # below the resolution of the grid
        ar=np.count_nonzero(E&(np.abs(G)<=s))*h*h
        worst=max(worst,ar/(s/sig)**2)
print("(a) sup of area/(s/sigma)^2 over trials:",worst)
def bump(r):
    out=np.zeros_like(r); m=r<1; out[m]=np.exp(1-1/(1-r[m]**2)); return out
res=[]
for lam in (30,100,300,1000):
    n=int(min(6001,max(1201,lam*8+1)))
    Zb,hb=grid(n,1.0)          # amplitude supported in |z|<1
    b=bump(np.abs(Zb))
    for sig in (1.0,0.3,0.1,0.03,0.01):
        m=0
        for trial in range(4):
            w=1.5*np.exp(2j*np.pi*rng.uniform()); w2=w+sig*np.exp(2j*np.pi*rng.uniform())
            z0=0.5*np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform())
            a=np.exp(2j*np.pi*rng.uniform()); a2=a*(z0-w2)**2/(z0-w)**2
            ph=np.real(a/(Zb-w)-a2/(Zb-w2))
            I=abs(np.sum(np.exp(-1j*lam*ph)*b))*hb*hb
            m=max(m,I)
        # smallest admissible tau for given lam is irrelevant for the main term; use tau=sigma/10 for a sample
        res.append((lam,sig,m,m*lam*sig))
print("(b) lam, sigma, max|I|, |I|*lam*sigma  (Lemma 2.2 predicts bounded up to a logarithm)")
for r in res: print("   %6d %6.2f %10.3e %8.3f"%r)
