# exact test of step (3)(i),(ii) in the second derivation (Section 5 of the report):
# T subgroup of Z^l (l = 1, 2), lam(T) = smallest sup-norm bound for l linearly independent vectors of T (infinity if rank < l),
# D' = density of a coset y+T in the box [0,N')^l, c_l = (1+2l)^l.
#   (i)  lam(T) <= N'/K  ==>  |D' - 1/[Z^l:T]| <= c_l/K        (ii)  lam(T) > N'  ==>  D' <= 1/N'
from fractions import Fraction as Fr
import random, itertools
rng=random.Random(11)
def inT(T,p):               # T given by generator matrix rows (a,b),(0,d) in Hermite form; d = 0 or a = 0 allowed
    (a,b),(z,d)=T; x,y=p
    if a==0:
        if x!=0: return False
        k=0
    else:
        if x%a: return False
        k=x//a
    y-=k*b
    return y==0 if d==0 else y%d==0
def lam2(T,maxn):
    for n in range(1,maxn+1):
        vs=[(x,y) for x in range(-n,n+1) for y in range(-n,n+1) if (x or y) and inT(T,(x,y))]
        for u in vs:
            for v in vs:
                if u[0]*v[1]-u[1]*v[0]: return n
    return None              # > maxn
bad=0; cnt_i=cnt_ii=0; worst=Fr(0)
for _ in range(500):
    a=rng.randint(0,9); d=rng.randint(0,9); b=rng.randint(-6,6)
    if a==0: b=0
    T=((a,b),(0,d)); index=a*d if a and d else None
    y=(rng.randint(0,20),rng.randint(0,20)); N1=rng.choice([6,8,12,16,24,30]); K=rng.choice([2,3,4,6])
    L=lam2(T,N1) if N1<=16 else lam2(T,N1//K+1)
    D=Fr(sum(1 for p in itertools.product(range(N1),repeat=2) if inT(T,(p[0]-y[0],p[1]-y[1]))),N1**2)
    if L is not None and L*K<=N1:
        cnt_i+=1; e=abs(D-Fr(1,index))*K; worst=max(worst,e)
        if e>25: bad+=1
    if N1<=16 and L is None:
        cnt_ii+=1
        if D>Fr(1,N1): bad+=1
print("l=2: cases (i)",cnt_i," cases (ii)",cnt_ii," violations",bad," largest K|D'-1/index| =",float(worst),"(bound 25)")
bad=0; worst=Fr(0); n1=n2=0
for a in range(0,40):
    for N1 in range(2,60):
        for K in (2,3,5):
            for y in range(0,max(a,1)):
                D=Fr(sum(1 for p in range(N1) if (p==y if a==0 else (p-y)%a==0)),N1)
                if a and a*K<=N1: n1+=1; e=abs(D-Fr(1,a))*K; worst=max(worst,e); bad+= e>3
                if a==0 or a>N1: n2+=1; bad+= D>Fr(1,N1)
print("l=1: cases (i)",n1," cases (ii)",n2," violations",bad," largest K|D'-1/index| =",float(worst),"(bound 3)")
