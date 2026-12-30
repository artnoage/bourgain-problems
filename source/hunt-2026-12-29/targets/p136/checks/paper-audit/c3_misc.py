import numpy as np, math, itertools, random
from fractions import Fraction as Fr
# --- (6.5),(6.6): A_iota on the circle, exact extreme bounds
print("(15/16)^8=%.5f (17/16)^8=%.5f  2*: %.4f %.4f"%((15/16)**8,(17/16)**8,2*(15/16)**8,2*(17/16)**8))
y1=np.array([-1,3,-3,1,0.]);y2=np.array([0,-1,3,-3,1.])
Q,_=np.linalg.qr(np.array([y1,y2]).T)
mn,mx,fmin,fmax=9,0,9,-9
for t in np.linspace(0,2*np.pi,20001):
    y=(Q@np.array([np.cos(t),np.sin(t)]))/16
    A=[np.prod((1+y)**abs(yy)) for yy in (y1,y2)]
    mn=min(mn,*A);mx=max(mx,*A);fmin=min(fmin,-sum(A));fmax=max(fmax,-sum(A))
print("true range of A on circle (Sigma_m=1): [%.4f,%.4f], f_e in [%.4f,%.4f]"%(mn,mx,fmin,fmax))
# --- numbers of Lemma 8.5
print("1-cos(2 sqrt20/500)=%.3e (<=2e-4), 2*1.63*2e-4=%.2e (<=1e-3)"%(1-math.cos(2*math.sqrt(20)/500),2*1.63*2e-4))
print("0.59*0.088=%.5f >= 0.042; arccos(0.9)=%.4f<0.5; sin(pi/2+.1)/(pi/2+.1)=%.4f>=.5"%(0.59*0.088,math.acos(0.9),math.sin(math.pi/2+.1)/(math.pi/2+.1)))
# --- (8.1),(8.2)
from scipy.optimize import brentq
from scipy.integrate import quad
def m(w): return (1-w*w)*(1-9*w*w)**3
def vp(q,mu,nuf):
    s=abs(math.sin(q))
    if s==0: return 0.
    return brentq(lambda w:10*w*w-mu*m(w)*(1+nuf)*s*s,0,1/6,xtol=1e-16)
for mu in (1e-2,1e-3,1e-4):
    S=lambda nuf: 2*quad(lambda q:vp(q,mu,nuf),math.pi/2,math.pi,epsabs=1e-14,epsrel=1e-13)[0]
    nu=1e-3
    print("mu=%g: [S(4)-S(-4)]/(8 nu sqrt mu)=%.5f (0.30..0.35; 1/sqrt10=%.5f)"%(mu,(S(4*nu)-S(-4*nu))/(8*nu*math.sqrt(mu)),1/math.sqrt(10)))
# --- Lemma 3.1 with exact rational arithmetic and random integer vectors (resonant and arbitrary)
def lemma31(J,Kset,K,rho0):
    d=len(J); V=[]; Ji=J[:]; rho2=rho0*rho0; steps=0
    while True:
        bad=None
        for k in Kset:
            s=sum(a*b for a,b in zip(k,Ji))
            if s!=0 and s*s<=4*K*K*rho2: bad=k;break
        if bad is None: return Ji,rho2,steps
        k2=[Fr(a) for a in bad]
        for v in V:
            c=sum(a*b for a,b in zip(k2,v))/sum(b*b for b in v); k2=[a-c*b for a,b in zip(k2,v)]
        n2=sum(a*a for a in k2); assert n2>0
        s=sum(a*b for a,b in zip(k2,Ji)); Ji=[a-s/n2*b for a,b in zip(Ji,k2)]
        V.append(k2); rho2=rho2*(1+4*Fr(K*K)/n2); steps+=1
random.seed(1); worst=0
for trial in range(300):
    d=random.randint(2,5); K=random.randint(2,4)
    Kset=[k for k in itertools.product(range(-K,K+1),repeat=d) if 0<sum(a*a for a in k)<=K*K]
    J=[Fr(random.randint(0,1000),1000)*Fr(1,random.choice([1,1,10,1000])) for _ in range(d)]
    rho0=Fr(1,10**random.randint(2,9))
    Js,r2,st=lemma31(J,Kset,K,rho0)
    assert r2>=rho0**2 and r2<=Fr(5*K*K)**d*rho0**2 and sum((a-b)**2 for a,b in zip(J,Js))<=r2 and st<=d
    assert all((s:=sum(a*b for a,b in zip(k,Js)))==0 or s*s>4*K*K*r2 for k in Kset)
    worst=max(worst,math.log(float(r2/rho0**2))/2/(d*math.log(math.sqrt(5)*K)))
print("Lemma 3.1: 300 random exact trials passed; max log-loss / (d log A) =",round(worst,3))
