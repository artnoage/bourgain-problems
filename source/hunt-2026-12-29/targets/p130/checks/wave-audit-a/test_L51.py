# Lemma 5.1: (A) pointwise bound (5.4) in log2 arithmetic with the true parameters, explicit constant; (B) combinatorics of the families by enumeration
import random, itertools, math
from collections import defaultdict
random.seed(11)
L2=math.log2; e=math.e
K=1.5; s=1e-3; M=2*10**6*(K+1); cp=min(1e-3,1/(2*(K+1))); D=800/(3*cp)
assert s*(M/2-3-2*D)>=2 and s*((M-3)/2-D)>=4
l_r0=L2(2*e)+3000.0
# constant from (|p|+r)^((M-3)/2) <= C 2^r e^{|p|/8}: sup over x=|p|+r of x^{(M-3)/2} e^{-x/8} (since 2^r e^{|p|/8} >= e^{x/8})
x0=4*(M-3); lCa=(M-3)/2*L2(x0)-x0/8*L2(e)
lC=lCa+1+2*l_r0+2     # 2 eps r0^2 * 2 * 2
def lb(j,J): return D*max(0.0,L2(j)-L2(J)) if j>0 else 0
worst=-1e99
for it in range(200000):
    m0=random.choice([300,1000,10**5,1.66e7,1e8]); lJm=cp*m0/4; Jm=2.0**min(lJm,1000)
    r=random.choice([4,4,4,6,8,20,60])
    big=random.choice([1,3,10,1000,10**6,10**12,10**40])
    n=[random.randint(1,random.choice([3,30,big+1])) for _ in range(r)]
    if random.random()<.6:
        n[0]=big+random.randint(0,5); n[1]=big+random.randint(0,5)
    eps=[random.choice([-1,1]) for _ in range(r)]
    if random.random()<.5:
        # nearly compensated momentum
        t=sum(a*b for a,b in zip(eps[1:],n[1:])); 
        if t!=0: n[0]=abs(t)+random.choice([0,0,1,5]); eps[0]=-1 if t>0 else 1
    q=sorted(zip(n,eps),reverse=True); n=[a for a,b in q]; eps=[b for a,b in q]
    p=abs(sum(a*b for a,b in zip(eps,n)))
    for k in set([n[0],n[1],n[-1],n[2]]):
        # exact T/(|mu| eps-normalised) with worst I_j: I_k^-1<=2k^M, W^{1/s}<=sqrt2 (n1/k)^{M/2}, I_j=j^-M
        lT=1-3*L2(k)+(2-r)*l_r0-p/4*L2(e)+1.5*sum(map(L2,n))+1+M*L2(k)-2*lb(k,Jm)+0.5+M/2*(L2(n[0])-L2(k))-M/2*sum(map(L2,n))+r*L2(e)+sum(lb(a,Jm) for a in n)
        lA=lC*s-3*r-s*p/8*L2(e)-4*sum(map(L2,n[2:]))+2*(L2(k)-L2(n[0]))
        d=s*lT-lA
        if d>worst: worst=d
        if d>1e-6*(1+abs(lA)): print("VIOLATION",n,eps,k,d,lA)
print("(5.4): max of log2(T^s) - log2(bound) =",worst,"(must be <=0); log2 of C^s =",lC*s)
# (B)
def fam(r,N,J0):
    F=defaultdict(set)
    for n in itertools.combinations_with_replacement(range(N,0,-1),r):
        for ep in itertools.product((1,-1),repeat=r):
            p=sum(a*b for a,b in zip(ep,n)); F[(ep,n[2:],p)].add((n,ep))
    mc=0; ms=0
    for (ep,rest,p),S in F.items():
        cl=set(); n1=set(); n2=set()
        for n,ee in S:
            l=defaultdict(int)
            for a,b in zip(n,ee): l[a]+=b
            low=tuple(sorted((j,x) for j,x in l.items() if j<=J0 and x)); hi=[(j,x) for j,x in l.items() if j>J0]
            cl.add((low,sum(x for j,x in hi),sum(j*x for j,x in hi))); n1.add(n[0]); n2.add(n[1])
        assert len(n1)==len(S)==len(n2)
        mc=max(mc,len(cl)); assert len(cl)<=J0+1
        for k in range(1,N+1):
            t=sum((k/n[0])**2 for n,_ in S if k in n)
            ms=max(ms,t/(4*rest[0])); assert t<=4*rest[0]
    return len(F),mc,ms
for r,N,J0 in ((4,14,2),(4,14,4),(4,18,6),(5,10,3),(6,7,2)):
    print("r,N,J0",r,N,J0,"families, max classes per family (bound J0+1), worst sum/(4 n3):",*fam(r,N,J0))
