"""
Exact test of the algebra of Lemma 9 / (5.5)-(5.7) of p130 v1.
Polynomials in z_j, zbar_j (3 sites, quartic + quintic real coupling, random rational coefficients, random rational v),
exact Gaussian-rational arithmetic.  Bracket: d/dt G o phi_F^t = ad_F G = {G,F}, i z' = dF/dzbar.
P is replaced by t P (t formal).  F^(p), Z^(p), Y^(p) are defined by the recursion (5.6), (5.7) and it is checked that
  sum_{n<=K} ad_F^n (N + tP)/n!  = N + sum_{p<=K} t^p Z^(p) + (orders > K)
and that every term of order p has range <= p*L1 (here: number of links) and degree 2+2p.. etc.
"""
import itertools, random
from fractions import Fraction as Fr
from collections import defaultdict
from math import factorial
random.seed(5)

n = 4   # sites
K = 3

class C:  # gaussian rational
    __slots__=("a","b")
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): return C(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return C(s.a-o.a,s.b-o.b)
    def __mul__(s,o): return C(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    def scale(s,r): return C(s.a*r,s.b*r)
    def zero(s): return s.a==0 and s.b==0
    def conj(s): return C(s.a,-s.b)
    def inv(s):
        d=s.a*s.a+s.b*s.b; return C(s.a/d,-s.b/d)
    def __repr__(s): return f"({s.a}+{s.b}i)"

# monomial = (a tuple, b tuple)
def add(A,B,r=Fr(1)):
    R=dict(A)
    for k,c in B.items():
        c=c.scale(r)
        if k in R:
            s=R[k]+c
            if s.zero(): del R[k]
            else: R[k]=s
        elif not c.zero(): R[k]=c
    return R

def bracket(G,F):   # {G,F} = ad_F G = -i sum_j (d_z G d_zb F - d_zb G d_z F)
    R=defaultdict(lambda: C(0))
    for (a,b),g in G.items():
        for (c,d),f in F.items():
            gf=g*f
            for j in range(n):
                w=a[j]*d[j]-b[j]*c[j]
                if w:
                    aa=list(x+y for x,y in zip(a,c)); bb=list(x+y for x,y in zip(b,d))
                    aa[j]-=1; bb[j]-=1
                    k=(tuple(aa),tuple(bb))
                    R[k]=R[k]+gf*C(0,-w)
    return {k:c for k,c in R.items() if not c.zero()}

v=[Fr(random.randint(100,900),1009) for _ in range(n)]
def e(j): t=[0]*n; t[j]=1; return tuple(t)
N={ (e(j),e(j)):C(v[j]) for j in range(n)}

# real nearest neighbour coupling, quartic, not gauge invariant
P={}
def addreal(a,b,c):
    global P
    P=add(P,{(a,b):c}); P=add(P,{(b,a):c.conj()})
for x in range(n-1):
    for _ in range(3):
        while True:
            q=[0]*n; r=[0]*n
            for _ in range(4):
                s=random.choice([x,x+1])
                if random.random()<.5: q[s]+=1
                else: r[s]+=1
            if q!=r: break
        addreal(tuple(q),tuple(r),C(Fr(random.randint(-9,9),10),Fr(random.randint(-9,9),10)))
    addreal(tuple(2*y for y in e(x)),tuple(2*y for y in e(x)),C(Fr(1,7)))
    q=[0]*n; q[x]=1; q[x+1]=1
    addreal(tuple(q),tuple(q),C(Fr(1,5)))

def split(Y):
    Z={k:c for k,c in Y.items() if k[0]==k[1]}
    Yn={k:c for k,c in Y.items() if k[0]!=k[1]}
    return Z,Yn
def solve(Yn):
    F={}
    for (a,b),c in Yn.items():
        d=sum((a[j]-b[j])*v[j] for j in range(n))
        assert d!=0
        # ad_F N = i (a-b).v F  must equal -Y
        F[(a,b)]=(c*C(-1))*C(0,d).inv()
    return F

def compositions(p,nn):
    if nn==0:
        if p==0: yield ()
        return
    for f in range(1,p-nn+2):
        for rest in compositions(p-f,nn-1): yield (f,)+rest

Y={};Z={};F={}
for p in range(1,K+1):
    Yp={}
    for nn in range(2,p+1):
        for ps in compositions(p,nn):
            G=N
            for q in reversed(ps): G=bracket(G,F[q])
            Yp=add(Yp,G,Fr(1,factorial(nn)))
    for nn in range(0,p):
        for ps in compositions(p-1,nn):
            G=P
            for q in reversed(ps): G=bracket(G,F[q])
            Yp=add(Yp,G,Fr(1,factorial(nn)))
    Z[p],Yn=split(Yp)
    Y[p]=Yp; F[p]=solve(Yn)
    # check (5.7)
    chk=add(bracket(N,F[p]),add(Z[p],Yp,Fr(-1)),Fr(-1))
    assert not chk, "5.7 fails"
    ran=max(max(j for j in range(n) if a[j]+b[j])-min(j for j in range(n) if a[j]+b[j]) for a,b in Yp)
    print("p",p,"terms Y",len(Yp),"Z",len(Z[p]),"max range",ran,"degrees",sorted({sum(a)+sum(b) for a,b in Yp}))
    # reality
    for (a,b),c in F[p].items():
        cc=F[p][(b,a)].conj(); assert cc.a==c.a and cc.b==c.b

# full Taylor sum, graded in t
tot=defaultdict(dict)   # order -> poly
cur={0:N,1:P}
tot[0]=dict(N); tot[1]=dict(P)
for nn in range(1,K+1):
    new=defaultdict(dict)
    for o,G in cur.items():
        for q in range(1,K+1):
            if o+q<=K+1:       # orders beyond K+1 are not needed for the check
                new[o+q]=add(new[o+q],bracket(G,F[q]))
    cur=new
    for o,G in cur.items(): tot[o]=add(tot[o],G,Fr(1,factorial(nn)))
for p in range(1,K+1):
    d=add(tot[p],Z[p],Fr(-1))
    print("order",p,"equals Z^(p):",not d)
print("order K+1 remainder has",len(tot[K+1]),"terms (not zero, as expected)")
