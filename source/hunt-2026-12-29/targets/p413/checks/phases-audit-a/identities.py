# High precision check of the identities used in 25.2, 25.3, 25.5
from mpmath import mp, mpf, mpc, cos, sin, pi, sqrt, floor, matrix, rand, nint
import random
mp.dps=40
random.seed(5)
def R(a,b): return mpf(a)+(mpf(b)-mpf(a))*rand()
def dT(x): return abs(x-nint(x))
worst={}
def rec(name,val): worst[name]=max(worst.get(name,mpf(0)),abs(val))
for trial in range(400):
    om=R(0,1); phi=R(0,1); lam=R(5,100); p=random.randint(-6,6); q=random.randint(-3,3)
    ts=(mpf(1)/2-phi-p*om+q)/2                 # 2 t_* + phi + p om = 1/2 + q
    eta=phi-mpf(1)/2
    s=mpc(R(-1,1),R(-1,1)); t=mpc(R(-1,1),R(-1,1))
    n1=random.randint(-9,9); n2=random.randint(-9,9); j=n1-n2
    V=cos(2*pi*(t+n1*om))+cos(2*pi*(phi+t+n2*om))
    rec('(25.2)',V-2*cos(pi*(phi-j*om))*cos(2*pi*t+pi*(phi+(n1+n2)*om)))
    # amplitude bound
    rec('(25.2) amp>=4||eta-j om||',max(mpf(0),4*dT(eta-j*om)-abs(2*cos(pi*(phi-j*om)))))
    # (25.8): h2(s) R = - R h1(-s), check on delta functions / potentials
    rec('(25.8)',cos(2*pi*(phi+ts+s/2+n1*om))+cos(2*pi*(ts-s/2+(p-n1)*om)))
    # 2x_a(s) = (2a-p) om - eta + s mod 1 (real s)
    sr=s.real; a=random.randint(-9,9); b=random.randint(-9,9)
    x=lambda a,s: ts+s/2+a*om
    rec('2x_a',dT(2*x(a,sr)-((2*a-p)*om-eta+sr)))
    rec('x_a+x_b',dT(x(a,sr)+x(b,s.imag)-((a+b-p)*om-eta+(sr+s.imag)/2)))
    # sign varsigma_0 and (25.16)
    sg=-(-1)**q
    rec('(25.16)',cos(2*pi*(ts+s/2)+pi*(phi+(n1+n2)*om))-sg*sin(pi*((n1+n2-p)*om+s)))
    # (3.11) with t=s/2: h(x+s/2)-h(x-s/2)=u(s) h'(x)
    rec('(3.11)',cos(2*pi*(ts+s/2+n1*om))-cos(2*pi*(ts-s/2+n1*om))-sin(pi*s)/pi*(-2*pi*sin(2*pi*(ts+n1*om))))
    # difference of values of the potential of h1(0) at n1,n2
    if n1!=n2:
        rec('diff h1(0)',abs(cos(2*pi*(ts+n1*om))-cos(2*pi*(ts+n2*om)))-2*abs(sin(pi*(n1-n2)*om))*abs(sin(pi*((n1+n2-p)*om-eta))))
    # | ||x||-||x'|| | >= min(||x-x'||,||x+x'||)
    y1=R(-3,3); y2=R(-3,3)
    rec('norm ineq',max(mpf(0),min(dT(y1-y2),dT(y1+y2))-abs(dT(y1)-dT(y2))))
for k,v in worst.items(): print('%-30s %s'%(k,mp.nstr(v,5)))
# weights
import math
bad=0
for trial in range(200000):
    w=10**random.uniform(-8,0)
    i=math.floor(-math.log2(w)); 
    c=[i0 for i0 in range(0,40) if 0.5*w<2.0**-i0<=w]
    if len(c)!=1: bad+=1
print('beta(E) not unique:',bad)
bad=0
for trial in range(200000):
    a=10**random.uniform(-8,0.3); d=random.choice([1,-1])*10**random.uniform(-8,0.7)
    w=min(1,max(abs(d),a)); b2=1/(w*4**random.uniform(-1,1)); b2=max(1,b2)
    if not (w/4<=1/b2*(1+1e-12) and 1/b2<=4*w*(1+1e-12)): continue
    mn=0 if abs(d)<=a else b2*(abs(d)-a)       # min over t of |b2(a cos+d)|
    if not(mn>=1/8-1e-12 or b2*a>=1/8-1e-12): bad+=1
    if b2*max(a,abs(d))>4*max(2,10): bad+=1
print('(25.4) violated:',bad)
