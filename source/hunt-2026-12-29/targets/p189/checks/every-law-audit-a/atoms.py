# largest atom of the law of the direction of A_I(0) v for V in {0,1}: group PSL2(Z) = Z2*Z3, exact integers
from collections import defaultdict
from math import gcd, log
def norm(p,q):
    g=gcd(p,q); p//=g; q//=g
    if q<0 or (q==0 and p<0): p,q=-p,-q
    return p,q
for (e,vals,start) in ((0,(0,1),(1,0)),(1,(0,1),(1,0)),(0,(0,2),(1,0)),(0,(-1,1),(1,0)),(1,(0,2),(1,0))):
    D={start:1}; out=[]
    for n in range(1,41):
        E=defaultdict(int)
        for (p,q),c in D.items():
            for v in vals:
                E[norm((e-v)*p-q,p)]+=c
        D=E
        if len(D)>3_000_000: break
        m=max(D.values())/2**n
        if n%4==0: out.append((n,round(m,5),round(m**(1/n),4),len(D)))
    print("e=%d V in %s"%(e,vals),out)
