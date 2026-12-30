# floating-point sanity checks of the two deterministic facts used for m eigenvalues (NOT part of the proof)
import numpy as np, math
rng=np.random.default_rng(5)
pi=math.pi
def lift(e,lam,v,phi):
    # tau_{e-lam v}(phi+pi/2)
    p=phi+pi/2; s=e-lam*v
    m=math.floor((p+pi/2)/pi)      # p in (m pi - pi/2, m pi + pi/2]
    q=p-m*pi
    if abs(abs(q)-pi/2)<1e-13: return p
    return m*pi+math.atan(math.tan(q)+s)
def ell(a,b,lam,V,phi0):
    pa=pb=phi0; out=[0.0]; Pa=[pa]
    for v in V:
        pa=lift(a,lam,v,pa); pb=lift(b,lam,v,pb); out.append(pb-pa); Pa.append(pa)
    return np.array(out),Pa
bad=0; tot=0
for trial in range(20000):
    lam=rng.uniform(0.05,0.5)*rng.choice([-1,1]); n=int(rng.integers(3,60))
    V=rng.choice([-1,1],size=n); h=rng.uniform(0.01,1.5); a=rng.uniform(-2-abs(lam),2+abs(lam)-h) if h<4 else -2; b=a+h
    phi0=rng.uniform(0,pi)
    L,Pa=ell(a,b,lam,V,phi0)
    w=np.where(L>=pi/2)[0]
    if len(w)==0: continue
    j=w[0]   # kappa = j
    L2,_=ell(a,b,lam,V[j-1:],Pa[j-1])
    for k in range(j-1,n+1):
        tot+=1
        if L[k]>pi+L2[k-(j-1)]+1e-9: bad+=1
print("recursion ell_k <= pi + ell_k^{[kappa]}: tested",tot,"bad",bad)
# edge: number of eigenvalues in [E*-eps,E*] <= number of good blocks
bad=0; hit=0
for trial in range(6000):
    lam=rng.uniform(0.3,0.5); eps=rng.uniform(0.002,min(lam**2,1/16)*0.999)
    n=int(rng.integers(20,200)); p=rng.choice([0.5,0.9,0.97]); V=np.where(rng.random(n)<p,1,-1)
    H=np.diag(lam*V.astype(float))+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    ev=np.linalg.eigvalsh(H); m=int(np.sum(ev>=2+lam-eps))
    Lb=int(math.floor(0.5*eps**-0.5)); off=0
    good=sum(1 for i in range(0,n//Lb) if np.all(V[i*Lb:(i+1)*Lb]==1))
    if m>0: hit+=1
    if m>good: bad+=1
print("edge: cases with m>=1:",hit,"violations of m<=#good blocks:",bad)
# exhaustive check of P(N>=m) <= 2 q_{1/2} q_{m-3/2} with sup over a grid of starting directions (n small)
import itertools
for n,lam,a,b in [(9,0.45,-0.6,0.6),(10,0.3,0.2,1.3),(11,0.4,-1.2,0.0)]:
    Vs=list(itertools.product([-1,1],repeat=n))
    cnt={}
    for V in Vs:
        H=np.diag(lam*np.array(V,float))+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
        ev=np.linalg.eigvalsh(H); N=int(np.sum((ev>=a)&(ev<=b))); cnt[N]=cnt.get(N,0)+1
    def q(r):
        best=0
        for x in np.linspace(0,pi,7)[:-1]:
            c=sum(1 for V in Vs if ell(a,b,lam,V,x)[0].max()>=r*pi)
            best=max(best,c)
        return best/len(Vs)
    q12=q(0.5)
    for m in (2,3,4):
        P=sum(c for N,c in cnt.items() if N>=m)/len(Vs)
        print(n,lam,(a,b),"m=",m,"P(N>=m)=",round(P,4),"2 q_1/2 q_{m-3/2} >=",round(2*q12*q(m-1.5),4))
