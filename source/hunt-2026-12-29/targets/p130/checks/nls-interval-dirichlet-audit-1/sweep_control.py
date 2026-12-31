# control: without the truncations by the later sets S_j the order of the sum of the Delta_l is not raised (l<s, vertices off the path)
import random
from sweepL import *
rng=random.Random(5); H=10**50; n=0; low=0; tot=0
def G(L):
    L=tuple(sorted(L)); return D8(L,lambda l:True) if len(L)==8 else D10(L,lambda l:True)
for t in range(40):
    r=rng.choice((8,10)); v=rng.choice((1,2,3))
    while True:
        lp=randlp(rng,r-2,v); q0=(r-2)*max(br(x) for x,_ in lp)
        g=int(GAMMA*q0*q0*rng.choice((1.5,3,9)))*rng.choice((1,-1)); lp=tuple(sorted(list(lp)+pair(lp,g)))
        lp=tuple(sorted([(x+rng.randint(-1,1),s) if abs(x)>1000 else (x,s) for x,s in lp]))
        if ks(lp)[0] in (0,2,-2) and ks(lp)[:2]!=(0,0): break
    q=r*max(br(x) for x,_ in lp); [memo[k].clear() for k in memo]
    a=order(expn(G,lp,H,1),H,q); b=order(expn(Pinf,lp,H,1),H,q); tot+=1; low+=(a==0); assert b>=1
print('control: ',tot,'wide cases; order of the untruncated sum is 0 in',low,'cases; with the truncations it is always >=1')
