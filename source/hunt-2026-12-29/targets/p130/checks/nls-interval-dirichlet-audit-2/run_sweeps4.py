# lambda' with a second large scale H: here the ordering by q matters
import sys,random
sys.path.insert(0,'.')
import sweeps
from sweeps import *
from run_sweeps_util import show
sweeps.DEG=(6,8)
random.seed(int(sys.argv[1])); want=int(sys.argv[2]); V=3; n=0
def clear():
    for f in (P,Delta,ad): f.cache_clear()
stat={}
while n<want:
    low=[(random.randint(-V,V),random.choice((1,-1))) for _ in range(5)]
    H=10**6+random.randint(0,1000)
    A=(H,random.choice((1,-1)))
    # one more large letter H2=+-H+small, chosen such that lambda' is non-diagonal and admissible
    low.append((random.randint(-V,V),random.choice((1,-1))))
    B=(random.choice((1,-1))*H+random.randint(-9,9),random.choice((1,-1)))
    lp=tuple(sorted(low+[A,B]))
    c1=-sum(x for m,x in lp); p1=-sum(x*m for m,x in lp)
    if c1 not in (0,2,-2) or (c1==0 and p1==0): continue
    lp=tuple(lp); n+=1
    sweeps.ORDERING=True; clear()
    l=lam(lp,10**22); js=sorted({step(lb) for la,cc,ma,lb,mb in splits(l) if step(lb) is not None}); st=step(l)
    print("--- letters",lp,"step of lambda:",st,"steps of possible vertices:",js)
    g=laurent(lambda h:sum(Delta(1,j,lam(lp,h)) for j in js if j<st),10**20)
    print("   contributions of the steps l<s (removed at step s): c_0=%.4g"%float(g[0]))
    show("   two scales",lp,1,H=10**20)
    show("   two scales",lp,2,H=10**20)
    sweeps.ORDERING=False; clear()
    show("   WITHOUT ordering (all of P removed in one step)",lp,1,H=10**20)
