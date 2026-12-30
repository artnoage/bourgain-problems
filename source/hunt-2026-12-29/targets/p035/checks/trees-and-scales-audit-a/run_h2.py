import time, warnings; warnings.filterwarnings('ignore')
from chase_lp import *
t=time.time()
for (nm,p,h,gamma) in [('h=2, 3 atoms, P(L)=1/3 (NOT allowed; union of h+1 sets is everything)',np.ones(3)/3,2,1/3),
                       ('h=2, 4 atoms, P(L)=1/4 (not covered by the lemma)',np.ones(4)/4,2,1/4),
                       ('h=2, 6 atoms, P(L)=1/6 (not covered by the lemma)',np.ones(6)/6,2,1/6),
                       ('h=2, 18 atoms, P(L)=1/18 (allowed)',np.ones(18)/18,2,1/18)]:
    for n in (5,10,20,40):
        if len(p)==18 and n>20: continue
        b=max(search('path',n,p,h,0.1,gamma,40,sd)[0] for sd in range(3))
        print(nm,'path',n,'K >=',round(b,4),' time',round(time.time()-t,1),flush=True)
