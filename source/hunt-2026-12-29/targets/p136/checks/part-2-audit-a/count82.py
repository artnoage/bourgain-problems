# Lemma 8.1(ii): counting claims, by exact enumeration, and the size of the sums in (8.2).
import itertools, math, sys, random
from collections import defaultdict
X=int(sys.argv[1])
bysig=defaultdict(list)
for a in range(-X,X+1):
    for b in range(a,X+1):
        for c in range(b,X+1):
            bysig[(a+b+c,a*a+b*b+c*c)].append((a,b,c))
sext=[]
for k,l in bysig.items():
    for A,B in itertools.combinations(l,2):
        if set(A)&set(B): 
            assert False,"common index"
        sext.append((A,B))
print("X",X,"kappa up to sign:",len(sext))
# (1) fix four signed indices -> number of ordered pairs (p,q) for the other two (with given signs)
def ordered(A,B):
    idx=[(q,+1) for q in A]+[(q,-1) for q in B]
    return idx
D=defaultdict(set)
for A,B in sext:
    for A1,B1 in ((A,B),(B,A)):
        idx=ordered(A1,B1)
        for i,j in itertools.combinations(range(6),2):
            rest=tuple(sorted(idx[k] for k in range(6) if k not in(i,j)))
            p,q=idx[i],idx[j]
            if p[1]==q[1]:
                D[(rest,p[1],q[1])].add((p[0],q[0])); D[(rest,p[1],q[1])].add((q[0],p[0]))
            elif p[1]==1: D[(rest,1,-1)].add((p[0],q[0]))
            else: D[(rest,1,-1)].add((q[0],p[0]))
mx_eq=max(len(s) for k,s in D.items() if k[1]==k[2]); mx_op=max(len(s) for k,s in D.items() if k[1]!=k[2])
print("max number of ordered pairs: equal signs",mx_eq," opposite signs",mx_op)
