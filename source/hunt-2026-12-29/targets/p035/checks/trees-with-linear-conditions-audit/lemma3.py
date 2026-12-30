# Numerical test of (3.1)-(3.3) and Lemma 3 of NOTE-TREES-WITH-LINEAR-CONDITIONS.md with the exact definitions.
# theta = quintic smoothstep (C^2, decreasing, 1 on (-inf,0], 0 on [1,inf)).
import numpy as np
rng=np.random.default_rng(1)
def th(t):
    t=np.clip(t,0,1); return 1-(10*t**3-15*t**4+6*t**5)
def th1(t):
    t=np.clip(t,0,1); return -30*t**2*(1-t)**2
def th2(t):
    t=np.clip(t,0,1); return -60*t*(1-t)*(1-2*t)
C1=3.4
def mk(lam):
    def logabs(n):
        with np.errstate(divide='ignore'):
            return np.log(np.abs(n))
    def chi(n): return th(logabs(n)/lam-1)
    def phi(n): return n*chi(n)
    def dphi(n): return chi(n)+th1(logabs(n)/lam-1)/lam
    def ddphi(n):
        l=logabs(n)/lam-1
        with np.errstate(divide='ignore',invalid='ignore'):
            r=(th1(l)/lam+th2(l)/lam**2)/n
        return np.where((l>0)&(l<1),r,0.0)
    a,b=np.exp(lam/2),np.exp(3*lam)
    def dp(n):
        s=np.abs(n); l=np.clip(np.log(np.maximum(s,1e-300)),lam/2,3*lam)
        return np.sign(n)*C1/lam*(l-lam/2)
    def p(n):
        s=np.abs(n)
        # int_a^s C1/lam (log t - lam/2) dt = C1/lam [ t log t - t - lam/2 t ]_a^{min(s,b)} + slope*(s-b)+
        t=np.clip(s,a,b)
        P=C1/lam*((t*np.log(t)-t-lam/2*t)-(a*lam/2-a-lam/2*a))
        return P+np.where(s>b,C1/lam*(3*lam-lam/2)*(s-b),0)
    L=2*np.exp(2*lam)
    def H(n):
        s=np.abs(n); return np.where(s<=L,0.5*s*s,L*s-0.5*L*L)
    def dH(n): return np.clip(n,-L,L)
    def ell(x,y):
        lx=np.maximum(np.log(np.maximum(np.abs(x),1e-300)),-700); ly=np.log(np.maximum(np.abs(y),1e-300))
        lo=np.clip(np.minimum(lx,ly),lam,2*lam); hi=np.clip(np.maximum(lx,ly),lam,2*lam)
        return hi-lo
    return chi,phi,dphi,ddphi,p,dp,H,dH,ell,L
for lam in [4,5,7,10,20,50,100]:
    chi,phi,dphi,ddphi,p,dp,H,dH,ell,L=mk(lam)
    n=np.exp(np.linspace(-2,3.5*lam,400001))
    print("lam",lam,
      "| (3.1) sup phi/e^{2lam} %.3f"%np.max(np.abs(phi(n))/np.exp(2*lam)),
      "phi' %.3f"%np.max(np.abs(dphi(n))),
      "lam|phi-n phi'|/n %.3f"%np.max(lam*np.abs(phi(n)-n*dphi(n))/n),
      "lam n|phi''| %.3f"%np.max(lam*n*np.abs(ddphi(n))),
      "| (3.3) p/(3C1 n) %.3f"%np.max(p(n)/(3*C1*n)),
      "lam(np'-p)/(C1 n) %.4f min %.2e"%(np.max(lam*(n*dp(n)-p(n))/(C1*n)), np.min(n*dp(n)-p(n))))
    # random pairs
    N=4000000
    def rnd(N):
        k=rng.integers(0,6,N)
        l=np.where(k==0,rng.uniform(-3,3.6*lam,N),0)
        l=np.where(k==1,rng.uniform(lam-2,lam+2,N),l)
        l=np.where(k==2,rng.uniform(2*lam-2,2*lam+2,N),l)
        l=np.where(k==3,rng.uniform(3*lam-2,3*lam+2,N),l)
        l=np.where(k==4,rng.uniform(lam/2-2,lam/2+2,N),l)
        l=np.where(k==5,rng.uniform(lam-1,2*lam+1,N),l)
        s=rng.choice([-1,1],N)
        return s*np.exp(l)
    x=rnd(N); y=rnd(N)
    # near pairs for half of the sample
    h=N//2
    x[:h]=y[:h]*np.exp(rng.uniform(-1.2,1.2,h)*rng.choice([1,.1,.01],h))
    x[h:h+1000]=0; y[h+1000:h+2000]=0
    def B(q,dq): return q(x)-q(y)-dq(y)*(x-y)
    Bp=B(p,dp); BH=B(H,dH)
    # numerical stability: scale of rounding
    tolp=1e-9*(np.abs(p(x))+np.abs(p(y))+np.abs(dp(y))*(np.abs(x)+np.abs(y)))+1e-12
    lhsa=np.abs(phi(x)-phi(y)-dphi(y)*(x-y))
    bad=np.sum(lhsa>Bp*(1+1e-6)+tolp+1e-9*(np.abs(x)+np.abs(y)))
    dchi=np.abs(chi(x)-chi(y))
    bad32=np.sum(dchi>C1/lam*ell(x,y)+1e-9)
    with np.errstate(divide='ignore',invalid='ignore'):
        rat=np.abs(x)/np.abs(y)
    nearc=(x*y>0)&(rat>=np.exp(-1))&(rat<=np.e)
    big=(Bp>1e3*tolp)
    act=dchi>1e-7
    rb=(lam*np.abs(x)*dchi**2/Bp)[nearc&big&act]
    rc=(np.abs(x)*dchi/Bp)[(~nearc)&big&act]
    # any pair with dchi>0 but Bp ~ 0 in the other case?
    prob=np.sum((~nearc)&(~big)&(np.abs(x)*dchi>1e-6*np.abs(x))&(np.abs(x)>1e-6))
    tolH=1e-9*(H(x)+H(y)+np.abs(dH(y))*(np.abs(x)+np.abs(y)))
    okH=BH>1e3*tolH
    rd=((phi(x)-phi(y))**2/BH)[okH]
    print("   Lemma3 (a) violations",bad," (3.2) violations",bad32,
          " (b) sup %.3f"%rb.max()," (c) sup %.3f"%rc.max()," suspicious (c)",prob," (d) sup %.3f"%rd.max())
