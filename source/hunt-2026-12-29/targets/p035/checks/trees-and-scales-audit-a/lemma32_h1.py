"""Direct test of Lemma 3.2 for h=1 with the constants of the text.
h=1: U_A(p,x) = -(sigma^2-eps*dist(p,I_A)^2)^(1/2), I_A = x A_A^{(1)} (an interval), sigma^2 = Var(x).
Claim: the minimiser p of K_1 sum_A U_A(p) + |p-p'| on Pi(x) lies in x A_A^{(2)} for all A with P(A)<=gamma_0=1/4.
All interval end points are computed exactly (fractional knapsack) in rational arithmetic; the minimiser by bisection on the derivative with 60 digits.
"""
from fractions import Fraction as Fr
import itertools, random, mpmath as mp
mp.mp.dps=60
random.seed(3)
def knap(x,P,lo,hi):
    """max of E[a x] over lo<=a<=hi, E a=1 (exact)"""
    n=len(x); val=sum(P[i]*lo[i]*x[i] for i in range(n)); rest=1-sum(P[i]*lo[i] for i in range(n))
    assert rest>=0
    for i in sorted(range(n),key=lambda i:-x[i]):
        c=min(rest,P[i]*(hi[i]-lo[i])); val+=c*x[i]; rest-=c
    assert rest==0
    return val
def interval(x,P,lo,hi):
    return -knap([-t for t in x],P,lo,hi), knap(x,P,lo,hi)
EPS=Fr(1,72)
worst=None; cnt=0; near=[]
for trial in range(400):
    n=random.choice([4,5,6,8])
    w=[random.choice([1,1,1,2,3,5]) for _ in range(n)]
    P=[Fr(a,sum(w)) for a in w]
    tau=random.choice([Fr(1),Fr(1,2),Fr(1,10),Fr(1,50)])
    mode=random.random()
    if mode<.4: x=[Fr(random.randint(-20,20)) for _ in range(n)]
    elif mode<.7: x=[Fr(random.choice([-1,1])*random.randint(1,9)*10**random.randint(0,6)) for _ in range(n)]
    else: x=[Fr(int(i==0)*random.randint(1,5)*100+random.randint(0,3)) for i in range(n)]
    mean=sum(p*t for p,t in zip(P,x)); var=sum(p*(t-mean)**2 for p,t in zip(P,x))
    if var==0: continue
    fam=[A for r in range(n+1) for A in itertools.combinations(range(n),r) if sum(P[i] for i in A)<=Fr(1,4)]
    pmin=min(P)
    # h=1: varsigma=tau/(2 zmax), zmax^2=1/pmin ; K1=12/(eps varsigma^2)
    K1=Fr(12)*72*4/(tau**2*pmin)
    def bounds(A,lev):
        t=tau*lev/2
        lo=[-t]*n; hi=[2+t]*n
        for i in A: hi[i]=t
        return lo,hi
    I1=[interval(x,P,*bounds(A,1)) for A in fam]; I2=[interval(x,P,*bounds(A,2)) for A in fam]
    lo,hi=interval(x,P,[Fr(-3)]*n,[Fr(3)]*n)
    pp=lo+(hi-lo)*Fr(random.randint(0,1000),1000)
    # derivative of F(p)=-K1 sum sqrt(var-eps d_A(p)^2)+|p-p'|, monotone in p
    v=mp.mpf(var.numerator)/var.denominator
    J=[(mp.mpf(a.numerator)/a.denominator,mp.mpf(b.numerator)/b.denominator) for a,b in I1]
    k1=mp.mpf(K1.numerator)/K1.denominator; e=mp.mpf(1)/72; ppm=mp.mpf(pp.numerator)/pp.denominator
    def dF(p,side):
        s=mp.mpf(0)
        for a,b in J:
            if p<a: d=p-a
            elif p>b: d=p-b
            else: continue
            s+=k1*e*d/mp.sqrt(v-e*d*d)
        s+= 1 if (p>ppm or (p==ppm and side>0)) else -1
        return s
    a,b=mp.mpf(lo.numerator)/lo.denominator,mp.mpf(hi.numerator)/hi.denominator
    if dF(ppm,-1)<=0<=dF(ppm,1): p=ppm
    else:
        for _ in range(190):
            m=(a+b)/2
            if dF(m,1)>0: b=m
            else: a=m
        p=(a+b)/2
    # check
    sig=mp.sqrt(v)
    marg=min(min(p-mp.mpf(l.numerator)/l.denominator, mp.mpf(r.numerator)/r.denominator-p) for l,r in I2)/sig
    cnt+=1; near.append(marg)
print('trials',cnt,' min over trials of (signed distance of p to the boundary of the I_A^(2))/sigma =',mp.nstr(min(near),8),'(must be >=0)')
