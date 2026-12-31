# Exact tests of Proposition D and of Fact 1 (Fractions).
import itertools, random, math
from fractions import Fraction
import sys
sys.path.insert(0,'.')
random.seed(7)
def qi(Q):
    sums={0:1}
    for b in Q:
        new={}
        for x,c in sums.items():
            for k in(-1,0,1): new[x+k*b]=new.get(x+k*b,0)+c
        sums=new
    return sums[0]==1
def q_of(T):
    best=0; fam=[()]
    for t in T:
        fam+=[Q+(t,) for Q in fam if qi(Q+(t,))]
    return max(map(len,fam))
def atom(T,p,eps):
    d={0:Fraction(1)}
    for e in eps:
        new={}
        for x,c in d.items():
            for t,pt in zip(T,p):
                new[x+e*t]=new.get(x+e*t,0)+c*pt
        d=new
    return d
n=0; worst=10**9
for it in range(120):
    T=random.sample(range(1,25),random.randint(1,5))
    T=[t*random.choice([-1,1]) for t in T]
    if random.random()<.2: T.append(0)
    T=list(dict.fromkeys(T))
    q=q_of(T)
    w8=[random.randint(1,9) for _ in T]; s=sum(w8); p=[Fraction(a,s) for a in w8]
    Pprev=None
    for w in range(1,8):
        best=Fraction(0); bal=None;
        for k in range(w+1):            # the law depends only on the number of minus signs
            d=atom(T,p,[1]*(w-k)+[-1]*k)
            m=max(d.values()); best=max(best,m)
            if 2*k==w: bal=d.get(0,Fraction(0))
        if w%2==0: assert best==bal      # even w: maximum at balanced signs and z=0
        if Pprev is not None: assert best<=Pprev
        Pprev=best
        if w%q==0:
            u=w//q
            # claim (8 e u)^{-q} (proved for u>=11); check also for the small u here
            val=float(best)**(1/q)*8*math.e*u
            worst=min(worst,val)
            assert val>=1
    n+=1
print("Prop D: sets tested",n,"; min over tests of P_uq^(1/q)*8eu =",round(worst,3),"(must be >=1)")
# Fact 1: number of subset sums <= sum_{j<=q} binom(J,j), q = longest dissociated index set (lists with repetitions)
n=0
def q_list(y):
    fam=[()]
    for t in y: fam+=[Q+(t,) for Q in fam if qi(Q+(t,))]
    return max(map(len,fam))
for it in range(400):
    J=random.randint(1,9)
    y=[random.randint(-6,6) for _ in range(J)]
    q=q_list(y)
    S={0}
    for a in y: S|={x+a for x in S}
    assert len(S)<=sum(math.comb(J,j) for j in range(q+1))
    n+=1
print("Fact 1: lists tested",n)
print("numbers: e^5.5 =",math.exp(5.5),">= 8e*11 =",88*math.e,"; 8e =",8*math.e)
