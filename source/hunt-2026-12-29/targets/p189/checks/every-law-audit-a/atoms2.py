# Lemma 4, exact atoms: P(e in sigma(H_Lambda)), Bernoulli p=1/2, exact integers: e in sigma iff the line of A_Lambda(e)e_1 is [e_2]
from collections import defaultdict
from math import gcd
def norm(p,q):
    g=gcd(p,q); p//=g; q//=g
    if q<0 or (q==0 and p<0): p,q=-p,-q
    return p,q
for e,vals in ((0,(0,1)),(1,(0,1)),(0,(-1,1)),(1,(-1,1)),(0,(0,2)),(1,(0,2))):
    D={(1,0):1}; out=[]
    for n in range(1,41):
        E=defaultdict(int)
        for (p,q),c in D.items():
            for v in vals: E[norm((e-v)*p-q,p)]+=c
        D=E
        if len(D)>2_500_000: break
        if n in (1,2,3,4,5,8,10,11,14,15,16,17,20,22,23,24,28,29,30,32,35,36,38,39,40): out.append((n,round(D.get((0,1),0)/2**n,5)))
    print("e=%d V in %s P(e in sigma):"%(e,vals),out,flush=True)
