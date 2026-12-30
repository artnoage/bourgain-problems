import random, sys
import mpmath as mp
import c10_test2 as c
from c10_test import Model
# regenerate the random cases of a seed, run only those that contain a non-converged half box, with many more nodes
def cases(seed, N=8):
    random.seed(seed)
    gold=(mp.sqrt(5)-1)/2; sq2=mp.sqrt(2)-1
    out=[]
    for i in range(N):
        kind=random.choice(['acc2','acc2b','acc3','amo'])
        om=random.choice([gold,sq2])
        r=lambda a,b: '%.6f'%random.uniform(a,b)
        if kind=='amo': M=Model([(1,r(1.3,2.2),0)],om)
        elif kind=='acc2': M=Model([(2,r(1.3,2.0),0),(1,r(0.1,0.6),r(0,6.28))],om)
        elif kind=='acc2b': M=Model([(1,r(0.8,1.3),0),(2,r(1.0,1.6),r(0,6.28))],om)
        else: M=Model([(3,r(1.3,1.9),0),(1,r(0.1,0.7),r(0,6.28))],om)
        K=random.randint(18,30); q=random.randint(K//2,K-4)
        deg=random.choice([1,2,3]); e0=random.uniform(-3,3)
        ec=['%.6f'%e0]+['%.6f'%random.uniform(-6,6)]+['%.6f'%random.uniform(-60,60)]*(deg>=2)+['%.6f'%random.uniform(-400,400)]*(deg>=3)
        out.append(('%s seed %d/%d'%(kind,seed,i),M,K,q,r(0,1),r(0,1),r(0.012,0.04),ec))
    return out
seed=int(sys.argv[1]); idx=[int(a) for a in sys.argv[2].split(',')]; n=int(sys.argv[3])
cs=cases(seed)
for i in idx:
    print(c.run(*cs[i],n=n)); sys.stdout.flush()
