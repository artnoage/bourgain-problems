import sys,random
sys.path.insert(0,'.')
import sweeps
from sweeps import *
from run_sweeps_util import show
sweeps.DEG=(6,8)
random.seed(int(sys.argv[1])); n=0
want=int(sys.argv[2]); V=int(sys.argv[3]); L=int(sys.argv[4])
while n<want:
    # lambda' with L letters, low modes <=V, containing pairs with k_n != 0
    k=(L-2)//2
    base=[(random.randint(-V,V),random.choice((1,-1))) for _ in range(4)]
    extra=[]
    for _ in range((L-4)//2):
        m=random.choice(base)[0]; extra+= [(m,1),(m,-1)]
    lp=tuple(sorted(base+extra))
    c1=-sum(x for m,x in lp); p1=-sum(x*m for m,x in lp)
    if c1 not in (0,2,-2) or (c1==0 and p1==0) or max(abs(m) for m,_ in lp)!=V: continue
    n+=1
    for s in (1,2,3): show("random",lp,s)
