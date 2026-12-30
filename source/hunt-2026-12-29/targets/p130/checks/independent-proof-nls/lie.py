# exact test: (1/l!) ad_F^l U = sum over configurations (n(c)/l!) term(c), l=1,2,3
from fractions import Fraction as Fr
import random, itertools, math
from algebra import C,add,mul,br,rnd,J,const
random.seed(11)
def slots(m):  # canonical ordering: q1..qJ, qt1..qtJ
    r=[]
    for i,k in enumerate(m): r+= [i]*k
    return r
conj=lambda i: i+J if i<J else i-J
sgn=lambda i: 1 if i<J else -1
def trees(l):  # plane rooted trees with l+1 vertices as nested lists
    if l==0: return [[]]
    out=[]
    for k in range(l):      # first child subtree has k+1 vertices
        for t in trees(k):
            for rest in trees(l-1-k):
                out.append([t]+rest)
    return out
def size(t): return 1+sum(size(c) for c in t)
def hook(t,root=True):
    h=1
    for c in t: h*=size(c)*hook(c,False)
    return h
def configs(U,F,l):
    R={}
    total=math.factorial(l)
    for t in trees(l):
        n=Fr(total,hook(t))      # number of admissible numberings
        def expand(tree,P,entry):   # yields (coef, list of free slots, sign factor) for subtree whose vertex carries a monomial of P
            res=[]
            for m,x in P.items():
                s=slots(m)
                ents=[None] if entry is None else [i for i in range(len(s)) if s[i]==entry]
                for e in ents:
                    free=[i for i in range(len(s)) if i!=e]
                    for S in itertools.combinations(free,len(tree)):
                        # children attached to the slots S in increasing order
                        parts=[(x,[s[i] for i in free if i not in S])]
                        for c,i in zip(tree,S):
                            sub=expand(c,F,conj(s[i]))
                            parts=[(y*z*C(0,-sgn(s[i])),f+g) for (y,f) in parts for (z,g) in sub]
                            if not parts: break
                        res+=parts
            return res
        for y,f in expand(t,U,None):
            m=[0]*(2*J)
            for i in f: m[i]+=1
            k=tuple(m); R[k]=R.get(k,C())+y*(n/total)
    return {m:x for m,x in R.items() if not x.z()}
U=rnd(2,3); F=add(rnd(1,2),rnd(2,2))
G=U
for l in (1,2,3):
    G=br(G,F); D={m:x*Fr(1,math.factorial(l)) for m,x in G.items()}
    E=configs(U,F,l)
    diff=add(D,E,-1)
    print('l=',l,'terms',len(D),'difference',len(diff))
