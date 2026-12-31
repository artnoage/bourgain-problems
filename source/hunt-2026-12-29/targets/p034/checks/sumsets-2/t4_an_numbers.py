# The numbers in the last paragraph of Section 1, n<=8 (exact integers).
import math, itertools
from math import comb
phi5=((1+5**.5)/2)**5
def count_by_dp(n):
    # number of x in Z^{n+1} with sum x_i=0 and sum |x_i| <= 2n, by direct dynamic programming on (sum of positive part, sum of negative part)
    d={(0,0):1}
    for i in range(n+1):
        new={}
        for (a,b),c in d.items():
            for x in range(-(n-b),n-a+1):
                k=(a+max(x,0),b+max(-x,0)); new[k]=new.get(k,0)+c
        d=new
    return sum(c for (a,b),c in d.items() if a==b), sum(c for (a,b),c in d.items() if a==b==n), d
def sumset(n):
    T0=set(); z=[0]*(n+1); T0.add(tuple(z))
    for i in range(n+1):
        for j in range(n+1):
            if i!=j: v=z[:]; v[i]+=1; v[j]-=1; T0.add(tuple(v))
    L={tuple(z)}
    for _ in range(n): L={tuple(a+b for a,b in zip(x,t)) for x in L for t in T0}
    return L
def shell_by_positive(n):
    # number of x with sum|x_j|=2n and exactly i positive coordinates, by enumeration
    cnt=[0]*(n+2)
    for x in sumset(n):
        if sum(map(abs,x))==2*n: cnt[sum(1 for a in x if a>0)]+=1
    return cnt
print("n, |nT_0| (dp), |nT_0| (sumset), Apery sum_k C(n,k)^2 C(n+k,k), n-th root, i, single term, its n-th root, (11.0902...)")
for n in range(1,9):
    tot,shell,_=count_by_dp(n)
    ap=sum(comb(n,k)**2*comb(n+k,k) for k in range(n+1))
    ss=len(sumset(n)) if n<=6 else None
    assert tot==ap and (ss is None or ss==tot)
    i=math.floor((3-5**.5)/2*n)
    term=comb(n+1,i)*comb(n-1,i-1)*comb(2*n-i,n) if i>=1 else None
    if n<=5:
        c=shell_by_positive(n)
        for j in range(1,n+1): assert c[j]==comb(n+1,j)*comb(n-1,j-1)*comb(2*n-j,n)
    assert sum(comb(n+1,j)*comb(n-1,j-1)*comb(2*n-j,n) for j in range(1,n+1))==shell
    print(n,tot,ss,ap,round(tot**(1/n),4),i,term,None if term is None else round(term**(1/n),4))
print("phi^5 =",phi5,"  (11+5 sqrt5)/2 =",(11+5*5**.5)/2)
for n in (50,200,1000,10000,100000):
    i=math.floor((3-5**.5)/2*n)
    lt=sum(math.lgamma(a+1)-math.lgamma(b+1)-math.lgamma(a-b+1) for a,b in ((n+1,i),(n-1,i-1),(2*n-i,n)))
    # the best i
    print(n,"n-th root of the term:",math.exp(lt/n))
h=lambda x:-x*math.log(x)-(1-x)*math.log(1-x)
f=lambda x:2*h(x)+(2-x)*math.log(2-x)-(1-x)*math.log(1-x)
x0=(3-5**.5)/2
print("exponent at (3-sqrt5)/2:",f(x0)," 5 log phi =",5*math.log((1+5**.5)/2)," max over a grid:",max(f(k/100000) for k in range(1,100000)))
