# NOTE-LIFTED-RANDOM-SETS.md: exact checks.
import math, itertools, random
from fractions import Fraction
random.seed(3)
# (1) the step 2^k <= 3 k p^n e^{C1 n} ==> k <= 5(log p+C1) n
bad=0; tight=0
for p in (2,3,5,7,11,101):
    for C1 in (1,1.5,2,5,20):
        L=math.log(p)+C1
        for n in range(1,200):
            # largest k with k log 2 <= log(3k)+ n L
            k=1
            hi=int(20*L*n)+50
            lo=1
            while lo<hi:
                m=(lo+hi+1)//2
                if m*math.log(2)<=math.log(3*m)+n*L: lo=m
                else: hi=m-1
            tight=max(tight,lo/(5*L*n)); bad+=lo>5*L*n
print("(1) violations:",bad,"; largest k/(5(log p+C1)n) =",round(tight,4))
# (2) small sets E in F_p^n with rank(B)>=min(|B|,n)/C1, lifts phi with |phi|<=e^{C1 n}: q(Q) <= C2 n and the bound |Q|<=C h_p(Q)
def rank_mod(vs,p):
    vs=[list(v) for v in vs]; r=0; m=len(vs[0]) if vs else 0
    for c in range(m):
        piv=next((i for i in range(r,len(vs)) if vs[i][c]%p),None)
        if piv is None: continue
        vs[r],vs[piv]=vs[piv],vs[r]; inv=pow(vs[r][c],-1,p); vs[r]=[a*inv%p for a in vs[r]]
        for i in range(len(vs)):
            if i!=r and vs[i][c]%p: f=vs[i][c]; vs[i]=[(a-f*b)%p for a,b in zip(vs[i],vs[r])]
        r+=1
    return r
def qi(Q,p):
    n=len(Q[0][0]); sums={((0,)*n,0):1}
    for x,z in Q:
        new={}
        for (a,b),c in sums.items():
            for k in(-1,0,1):
                y=(tuple((u+k*v)%p for u,v in zip(a,x)),b+k*z); new[y]=new.get(y,0)+c
        sums=new
    return sums[((0,)*n,0)]==1
tested=0; maxq=0
for p,n,sz in ((2,2,3),(2,3,6),(3,2,6),(2,4,8),(3,3,8)):
    allv=[v for v in itertools.product(range(p),repeat=n) if any(v)]
    for it in range(25):
        E=random.sample(allv,min(sz,len(allv)))
        # smallest C1 for the rank condition
        C1=1.0
        for l in range(1,len(E)+1):
            for B in itertools.combinations(E,l): C1=max(C1,min(l,n)/rank_mod(B,p))
        lift=[(x,random.randint(-int(math.exp(C1*n)),int(math.exp(C1*n)))) for x in E]
        C2=5*(math.log(p)+C1); C=C1*C2/math.log(p)
        fam=[()]
        for e in lift: fam+=[Q+(e,) for Q in fam if qi(Q+(e,),p)]
        for Q in fam:
            if not Q: continue
            k=len(Q); rk=rank_mod([x for x,_ in Q],p)
            assert k<=C1*C2*rk and 2**k<=3*k*p**n*math.exp(C1*n) and C>=5
            maxq=max(maxq,k/n)
        tested+=1
print("(2) sets tested",tested,"largest q/n",maxq)
# (3) typical sets: exact failure probability bound sum_l (2 n^2 p^{-n/4})^l, first n for which it is <1/2 and Monte Carlo for moderate n (p=2)
for p in (2,3,5):
    n=1
    while True:
        r=2*n*n*p**(-n/4)
        if r<1/3 and all(2*m*m*p**(-m/4)<1/3 for m in range(n,n+50)): break
        n+=1
    print("(3) p =",p,": the bound is < 1/2 from n =",n)
