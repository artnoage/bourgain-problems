# Exact tests of (0.1), (0.2), the inclusion gamma+[B]_r in [(B,gamma)]_{r+1}, W(V)=W(B) under signs,
# and of the combinatorial part of the deduction of Theorem A (random classes and signs).
# Groups: products of cyclic groups and Z (as tuples), families WITH repetitions, 0, b and -b.
import random, itertools
from fractions import Fraction as Fr
from math import factorial
random.seed(12345)

class Grp:
    def __init__(self, mods): self.mods=mods   # 0 = Z
    def add(self,a,b): return tuple(((x+y)%m if m else x+y) for x,y,m in zip(a,b,self.mods))
    def neg(self,a): return tuple(((-x)%m if m else -x) for x,m in zip(a,self.mods))
    def zero(self): return tuple(0 for _ in self.mods)
    def rand(self): return tuple(random.randrange(m) if m else random.randint(-6,6) for m in self.mods)

def coeffs(G,B,rho):
    f={G.zero():Fr(1)}
    for b in B:
        h={}
        nb=G.neg(b)
        for c,v in f.items():
            h[c]=h.get(c,0)+v
            for q in (b,nb):
                d=G.add(c,q); h[d]=h.get(d,0)+v*rho/2
        f=h
    return f

def brute(G,B,rho):
    f={}
    for n in itertools.product((-1,0,1),repeat=len(B)):
        c=G.zero()
        for ni,b in zip(n,B):
            if ni==1: c=G.add(c,b)
            if ni==-1: c=G.add(c,G.neg(b))
        f[c]=f.get(c,0)+(rho/2)**sum(map(abs,n))
    return f

def words(G,B,r):
    S={}
    for n in itertools.product((-1,0,1),repeat=len(B)):
        l=sum(map(abs,n))
        if 1<=l<=r:
            c=G.zero()
            for ni,b in zip(n,B):
                if ni==1: c=G.add(c,b)
                if ni==-1: c=G.add(c,G.neg(b))
            S.setdefault(c,[]).append(n)
    return S

groups=[Grp((7,)),Grp((2,2,2,2)),Grp((12,)),Grp((0,)),Grp((3,0)),Grp((2,0)),Grp((4,5))]
cnt=0; worst02=Fr(0)
for trial in range(700):
    G=random.choice(groups); k=random.randint(1,6)
    B=[G.rand() for _ in range(k)]
    if random.random()<.5 and k>1: B[-1]=B[0]           # repetition
    if random.random()<.3 and k>2: B[-2]=G.neg(B[0])    # b and -b
    if random.random()<.3: B[random.randrange(k)]=G.zero()
    rho=Fr(random.randint(1,8),8)
    f=coeffs(G,B,rho); g=brute(G,B,rho)
    assert f==g
    W=f[G.zero()]
    assert W>=1 and max(f.values())<=W                   # (0.1)
    # relation <-> W=1
    hasrel=any(1 for n in words(G,B,k).get(G.zero(),[]))
    assert (W==1)==(not hasrel)
    gam=G.rand()
    W2=coeffs(G,B+[gam],rho)[G.zero()]
    assert W2==W+rho/2*(f.get(gam,0)+f.get(G.neg(gam),0))
    assert W2<=(1+rho)*W                                 # (0.2)
    worst02=max(worst02,W2/((1+rho)*W))
    r=random.randint(1,k)
    A=set(G.add(gam,c) for c in words(G,B,r)); A2=set(words(G,B+[gam],r+1))
    assert A<=A2
    s=[random.choice((1,-1)) for _ in B]
    V=[b if e==1 else G.neg(b) for b,e in zip(B,s)]
    assert coeffs(G,V,rho)==f                            # all coefficients agree, W(V)=W(B)
    cnt+=1
print("Section 0: ",cnt,"random families, all identities and inequalities exact. max W(B,g)/((1+rho)W(B)) =",float(worst02))

# Deduction of Theorem A: for given B, r, the average over (kappa,s) of the number of good g with |n^g|=j is j!/(2j)^j * number
tot=0
for trial in range(60):
    G=random.choice(groups); k=random.randint(2,4)
    B=[G.rand() for _ in range(k)]
    r=random.randint(1,k)
    Ws=words(G,B,r)
    Lam=[c for c in Ws if random.random()<.7]
    ng={c:random.choice(Ws[c]) for c in Lam}
    for j in range(1,r+1):
        gs=[c for c in Lam if sum(map(abs,ng[c]))==j]
        if not gs: continue
        total=0; best=0; m=0
        for kap in itertools.product(range(j),repeat=k):
            for s in itertools.product((1,-1),repeat=k):
                m+=1
                good=[]
                for c in gs:
                    supp=[i for i in range(k) if ng[c][i]]
                    if len(set(kap[i] for i in supp))==j and all(ng[c][i]==s[i] for i in supp): good.append((c,frozenset(supp)))
                # distinct supports, transversal, gamma_e=g
                assert len(set(e for _,e in good))==len(good)
                for c,e in good:
                    x=G.zero()
                    for i in e: x=G.add(x,B[i] if s[i]==1 else G.neg(B[i]))
                    assert x==c and sorted(kap[i] for i in e)==list(range(j))
                total+=len(good); best=max(best,len(good))
        assert Fr(total,m)==Fr(factorial(j),(2*j)**j)*len(gs)
        assert best>=Fr(factorial(j),(2*j)**j)*len(gs)
        tot+=1
print("Deduction of Theorem A: ",tot,"cases (exact averages j!/(2j)^j, distinct transversals, gamma_e=g)")
