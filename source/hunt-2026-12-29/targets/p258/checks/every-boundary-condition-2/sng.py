# Proposition 3.8, last step (evidence only): proportion S_n/G of the intervals B_i which are occupied and good, for random windows of mu^2 near 10^12.
import numpy as np
from math import isqrt
rng=np.random.default_rng(3)
def primes(n):
    s=np.ones(n+1,bool); s[:2]=False
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
P=primes(1100000)
for n in (4000,10**4,10**5,10**6,4*10**6):
    cal=[p for p in P if p*p>n and p*p<=4*n]; H=len(cal); G=H//8; b=n//G; R=200 if n<=10**5 else 20
    occ=0; good=0; both=0; minfrac=1
    for r in range(R):
        x=int(rng.integers(0,10**12)); etao=np.ones(n+2,bool)       # sites 1..n ; eta without chosen primes
        pos={}; 
        for p in P:
            q=int(p)*int(p)
            if q>x+n: break
            xi=(-x)%q; xi=q if xi==0 else xi                      # representative in 1..p^2
            if p in ():pass
            if q>n and q<=4*n: pos[int(p)]=xi; continue
            if xi<=n: etao[xi::q]=False
        beta={}
        for p in sorted(pos):
            X=pos[p]
            if X<=G*b: beta.setdefault((X-1)//b,[]).append(p)
            elif X<=n: etao[X]=False
        for i,l in beta.items():
            for p in l[1:]: etao[pos[p]]=False                    # not chosen: its zero is in eta^0
        xi2=(-x)%4
        # good triples j-1,j,j+1 in B_i, j=xi2+1 mod 4
        j=np.arange(1,n+1); isg=np.zeros(n+2,bool); jj=j[(j%4==(xi2+1)%4)&(j>1)&(j<n)]; isg[jj]=etao[jj]&etao[jj+1]&~etao[jj-1]
        for i in range(G):
            lo=i*b+1; hi=(i+1)*b; g=isg[lo+1:hi].sum(); minfrac=min(minfrac,g/b)
            o=i in beta; gd=g>=b/50; occ+=o; good+=gd; both+=o and gd
    print("n=%8d H=%4d G=%3d b=%7d  occupied %.3f (bound 0.63)  good %.3f (bound 0.54)  both %.3f (bound 0.17)  smallest density of good triples %.4f (needed 0.02)"%(n,H,G,b,occ/R/G,good/R/G,both/R/G,minfrac))
