# Section 5.1: test of (5.5), W-bound, Gamma-bound, and of the final summations in Steps 3 and 4.
import itertools, math, random
import numpy as np
random.seed(4)
s=0.1; vs=2.0**-12; e=math.e
G=sum((vs*e)**(s*m) for m in range(0,2000)); print("(vs e)^s=",(vs*e)**s," Gamma((1+z)^{1/2}) <= ",G)
def binom_half(d,m):   # coefficient of z^m in (1+z)^{d/2}
    c=1.0
    for i in range(m): c*=(d/2-i)/(i+1)
    return c
def test(N,M,K,ndeg):
    I=[random.uniform(.5,1)*(j+1)**(-M) for j in range(N)]
    kap=[(j+1)**(-K) for j in range(N)]
    m0=random.randint(1,6); g0=[max(1,2.0**-m0/k) for k in kap]
    # monomials lambda=(alpha,beta), 3<=|lambda|<=ndeg
    lam=[]
    for deg in range(3,ndeg+1):
        for c in itertools.combinations_with_replacement(range(2*N),deg):
            if random.random()<min(1,200/ math.comb(2*N+deg-1,deg)):
                a=[0]*N;b=[0]*N
                for x in c:
                    if x<N:a[x]+=1
                    else:b[x-N]+=1
                lam.append((tuple(a),tuple(b)))
    P={x:random.uniform(-1,1)*10**(-random.uniform(0,30)) for x in lam}
    F={}
    MM=5
    for (a,b),c in P.items():
        d=[x+y for x,y in zip(a,b)]; l=tuple(y-x for x,y in zip(a,b))
        base=c/vs*math.prod(I[j]**(d[j]/2) for j in range(N))
        rng=[range(0,MM) if d[j]>0 else range(1) for j in range(N)]
        for m in itertools.product(*rng):
            F[(l,m)]=F.get((l,m),0)+base*math.prod(binom_half(d[j],m[j])*vs**m[j] for j in range(N) if d[j]>0)
    def g(l):
        S=[j for j in range(N) if l[j]]
        return max(j+1 for j in S)*max(g0[j] for j in S) if S else 1
    ls={}
    for (l,m),v in F.items():
        S=[j for j in range(N) if l[j] or m[j]]
        for k in S:
            W=max((I[k]/I[j])**(s/2) for j in S)
            ls.setdefault(l,{}).setdefault(k,0); ls[l][k]+=I[k]**(-s)*W*abs(v)**s*math.exp(s*(sum(map(abs,l))+sum(m)))
    lhs=sum(g(l)*max(d.values()) for l,d in ls.items())
    rs={}
    for (a,b),c in P.items():
        d=[x+y for x,y in zip(a,b)]; l=tuple(y-x for x,y in zip(a,b)); sup=[j for j in range(N) if d[j]]
        n1=max(sup)+1; Pi=math.prod((j+1)**d[j] for j in sup); E=n1**2/Pi
        t=abs(c)*E**(M/2)
        for k in sup:
            rs.setdefault(l,{}).setdefault(k,0); rs[l][k]+=(2*math.exp(s))**sum(d)*((k+1)/n1)**(M*s/2)*t**s
    rhs=sum(g(l)*max(d.values()) for l,d in rs.items())*vs**(-s)*2**s*2**(s/2)
    return lhs/rhs
mx=0
for tr in range(60):
    N=random.choice([1,2,3]); M=random.choice([4,20,60]); K=random.choice([1.5,3])
    mx=max(mx,test(N,M,K,random.choice([3,4])))
print("(5.5): max lhs/rhs with C=vs^{-s} 2^{3s/2}:",mx)
# Step 3: exponents
from fractions import Fraction as Fr
for K in (Fr(1),Fr(3,2),Fr(10)):
    for M in (100*(K+5),100*(K+5)+7):
        x=Fr(40)/(M-3); p0=(M-3)/8
        assert Fr(1,10)*x*(M-3)/2==2 and Fr(1,10)*p0*(1-x)==(M-43)/80
        assert (M-43)/80>=K+5 and Fr(1,10)*(M-3)/2>=K+4 and M*Fr(1,10)/2>=2 and 0<x<1
print("Step 3/4 exponents ok;  2 e^s R^-s =",2*math.exp(.1)*2**-3.0)
# sum_{a>k}(k/a)^{x} <= k for x>=2
for x in (2,3,30): print("x",x,"max_k sum/k",max(sum((k/a)**x for a in range(k+1,200000))/k for k in (1,2,3,10,100)))
