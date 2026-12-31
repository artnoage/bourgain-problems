"""Toy, brute force: the recombination step in the proof of Prop. 3.3 (all paths of a free group on two letters, coded words),
and admissibility.  u=2, m = a0 b1 a1 b2 a2 with lengths 1,2,1,2,1 (v=9), n=11.  y is coded by its first letter.
Functions: random functions of the letters in a random range (i,i']."""
import random, itertools
random.seed(7)
S=[0,1,2,3]                      # letter i, inverse i^1
ok=lambda a,b: b!=(a^1)
u,v,n=2,9,11
I=[(3,5),(6,8)]                  # b1 = letters 4,5 ; b2 = letters 7,8
sets=[set(range(-3,u+1)),set(range(4,6)),set(range(7,9)),set(range(v+1,n+1))]
def words(k):
    W=[(a,) for a in S]
    for _ in range(k-1): W=[w+(b,) for w in W for b in S if ok(w[-1],b)]
    return W
W=words(n)
# thin out (random subset of the tree is NOT allowed: keep all words) -- 4*3^10=236196 words, y: 3 choices each
def compatible(r): return sum(bool(set(range(r[0]+1,r[1]+1))&s) for s in sets)<=1
def randfun(r):
    tab={}
    def f(y,w):
        key=(y if r[0]<0 else None, tuple(w[j-1] for j in range(max(r[0]+1,1),r[1]+1)))
        if key not in tab: tab[key]=random.random()<0.6
        return tab[key]
    return f
def test(ranges,trials=2):
    bad=0; tot=0
    for _ in range(trials):
        fs=[randfun(r) for r in ranges]
        Q=[(y,w) for w in W for y in S if y!=w[0] and all(f(y,w) for f in fs)]
        Qs=set(Q)
        byA={}
        for y,w in Q:
            A=(w[2],w[5],w[8]); c=byA.setdefault(A,[set(),set(),set(),set()])
            c[0].add((y,w[:2])); c[1].add(w[3:5]); c[2].add(w[6:8]); c[3].add(w[9:])
        for A,(P,B1,B2,Rr) in byA.items():
            L=[len(P),len(B1),len(B2),len(Rr)]
            for (y,l) in P:
                for b1 in B1:
                    for b2 in B2:
                        for r in Rr:
                            w=l+(A[0],)+b1+(A[1],)+b2+(A[2],)+r; tot+=1
                            if (y,w) not in Qs: bad+=1
    return bad,tot
allr=[(i,j) for i in range(-2,n) for j in range(max(i+1,1),min(i+4,n)+1)]
comp=[r for r in allr if compatible(r)]; non=[r for r in allr if not compatible(r)]
print('compatible ranges',len(comp),' not compatible',len(non))
for t in range(6):
    R=random.sample(comp,4); print('compatible    ',R,'-> wrong recombinations / all:',test(R,1))
for t in range(3):
    R=[random.choice(non)]+random.sample(comp,2); print('NOT compatible',R,'->',test(R,1))
