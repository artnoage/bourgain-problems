# brute force tests of (4.2) (exact) and (5.10)
import random, itertools
from fractions import Fraction as F
from collections import Counter
random.seed(3)
br=lambda n:max(1,abs(n))
def d(i,j): return 1 if i==j else max(br(i),br(j))
bad=0;tot=0
subs=[(),(1,),(2,),(1,2)]
for t in range(60000):
    modes=random.sample(range(-9,10),6); u={j:F(random.randint(1,50),50*random.randint(1,40)) for j in modes}
    up=max(u.values())*random.choice([1,2]); um=min(u.values())/random.choice([1,3])
    i=random.randint(-30,30); j=random.choice([i,random.randint(-30,30)])
    def uu(A): return min([u[x] for x in A]) if A else up
    def om(A,e):
        if e==(): return uu(A)
        if e==(1,): return F(1,br(i))
        if e==(2,): return F(1,br(j))
        return 1/(um*d(i,j))
    def omf(e): return um if e==() else om((),e)
    A=set(random.sample(modes,random.randint(0,4))); B=set(random.sample(modes,random.randint(0,4)))
    for e in subs:
        for f in subs:
            if set(e)&set(f): continue
            ef=tuple(sorted(e+f)); l=om(A,e)*om(B,f); tot+=1
            for h in A&B:
                if l>u[h]*om(A|B,ef): bad+=1
            if l>up*om(A|B,ef): bad+=1
            if omf(e)*omf(f)>um*omf(ef): bad+=1
print("(4.2): tested",tot,"violations",bad)
def V2(lam):
    c=Counter(lam)
    sp=sorted([n for n in set(n for n,s in lam) if c[(n,1)]==1 and c[(n,-1)]==1],key=lambda n:-br(n))
    if not sp: return F(1)
    ex=set(sp[:2]); v=max([1]+[br(n) for n,s in lam if n not in ex]); return max(F(1),F(br(sp[0]),v))
bad=0;tot=0
for t in range(400000):
    B=random.choice([2,5,30,1000])
    lam=[]
    for _ in range(random.randint(0,3)):
        n=random.randint(-B,B)
        if random.random()<.5: lam+=[(n,1),(n,-1)]
        else: lam+=[(n,random.choice([1,-1])),(random.randint(-B,B),random.choice([1,-1]))]
    i=random.randint(-B,B); j=random.choice([-i,random.randint(-B,B),random.choice([n for n,s in lam]+[1])])
    pr=1
    for n,s in lam: pr*=br(n)
    ip=[(i,1),(i,-1)]; jp=[(j,1),(j,-1)]; tot+=1
    if F(br(i))/V2(lam+ip)>pr: bad+=1
    if i!=j and F(d(i,j))/V2(lam+ip+jp)>pr: bad+=1
print("(5.10): tested",tot,"violations",bad)
