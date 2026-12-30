# N2: brute-force attack on (17),(18), the E-inequality of Lemma 4 (cases G, L) and of Lemma 9 (concave Upsilon).
import random, math
from itertools import product
random.seed(12345)
def hG(th): return lambda x: x**th
def hL(sg): return lambda x: (math.log(math.exp(2*sg)+x))**sg
tests=[('G',th,hG(th),2-2**(th/2)) for th in (0.1,0.5,1.0,1.5,1.9,1.99)]+[('L',sg,hL(sg),0.75) for sg in (1.01,1.5,2.0,3.0,6.0)]
# (17)
worst=1e9
for name,p,h,eta in tests:
    H=lambda x: h(math.sqrt(x))
    w=1e9
    for _ in range(60000):
        y=10**random.uniform(0,8); x=y*10**random.uniform(0,4)
        w=min(w,(H(x)+(1-eta)*H(y)-H(x+y))/H(y))
    # equality case x=y
    for y in [10**t for t in range(0,9)]:
        w=min(w,(H(y)+(1-eta)*H(y)-H(2*y))/H(y))
    print(name,p,'min of (17) slack / H(y) =',w)
def modes_random(q,mx):
    return sorted([random.randint(1,mx) for _ in range(q)],reverse=True)
def near_resonant(q,mx):
    # choose n_2..n_q and signs, then n_1 with n_1^2 close to minus the rest (|e| small)
    n=sorted([random.randint(1,mx) for _ in range(q-1)],reverse=True)
    eps=[random.choice((-1,1)) for _ in range(q-1)]
    S=sum(e*a*a for e,a in zip(eps,n))
    n1=int(round(math.sqrt(abs(S))))
    if n1<1: return None
    s1=-1 if S>0 else 1
    e=s1*n1*n1+S
    L=sorted([(n1,s1)]+list(zip(n,eps)),reverse=True)
    return [a for a,_ in L],e
def check(h,eta,r,b0,trials):
    w=1e9
    for _ in range(trials):
        q=random.choice((4,4,4,6,6,8,10,12))
        mx=random.choice((3,10,50,1000,10**5))
        if random.random()<0.75:
            t=near_resonant(q,mx)
            if t is None: continue
            n,e=t
        else:
            n=modes_random(q,mx); e=sum(random.choice((-1,1))*a*a for a in n)
        k=random.choice(n)
        Hb=h(math.sqrt(abs(e))) if e else 0.0
        E=r*(h(k)-sum(h(a) for a in n[1:]))+b0*(sum(h(a) for a in n)-2*h(k))
        R=-(r-2*b0)*(h(n[0])-h(k))+r*Hb-(r*eta-b0)*sum(h(a) for a in n[2:])
        w=min(w,(R-E)/(1+abs(R)+abs(E)))
    return w
for name,p,h,eta in tests:
    ws=[]
    for r in (0.01,1.0,37.0):
        for b0 in (0.0,0.25*r*eta):
            ws.append(check(h,eta,r,b0,20000))
    print('Lemma 4',name,p,'min relative slack',min(ws))
# Lemma 9 : general concave Upsilon, J_{-1} arbitrary
def pw(kinks):  # concave piecewise linear with decreasing slopes
    def U(y):
        s=0.0; last=0.0
        for x,sl in kinks:
            if y<=x: return s+sl*(y-last)
            s+=sl*(x-last); last=x
        return s
    return U
Ups=[('a sqrt',lambda y:0.7*math.sqrt(y)),('linear',lambda y:0.3*y),('log',lambda y:5*math.log(1+math.sqrt(y))),
     ('zero',lambda y:0.0),('min(y,9)',lambda y:min(y,9.0)),('pw',pw([(2,3.0),(50,1.0),(1e4,0.05),(1e300,0.0)])),('big',lambda y:40*y**0.9)]
ell=4*math.log(2)/(15*1e-3*(1/2000.))
def lem9(U,r,M,trials):
    w=1e9
    for _ in range(trials):
        q=random.choice((4,4,4,6,6,8,10,12))
        mx=random.choice((3,10,50,1000,10**5))
        if random.random()<0.75:
            t=near_resonant(q,mx)
            if t is None: continue
            n,e=t
        else:
            n=modes_random(q,mx); e=sum(random.choice((-1,1))*a*a for a in n)
        k=random.choice(n); J=10**random.uniform(0,5)
        Uh=lambda x: U(x*x)+math.log(1+x)
        S0=lambda x: ell*max(Uh(x)-Uh(J),0.0)
        h=lambda x: r*U(x*x)+M/2*math.log(x)
        E=h(k)-sum(h(a) for a in n[1:])+sum(S0(a) for a in n)-2*S0(k)
        B=M/2-ell
        R=-(M/2-2*ell)*math.log(n[0]/k)+(r*U(1)+M/2)*abs(e)+M/2*q-B*sum(math.log(a) for a in n[2:])
        w=min(w,(R-E)/(1+abs(R)+abs(E)))
    return w
for nm,U in Ups:
    print('Lemma 9',nm,min(lem9(U,r,M,15000) for r in (1e6,7.4e5,1e8) for M in (2e6,3e7)))
