import numpy as np
from walk import *
rng=np.random.default_rng(5)
from collections import Counter
cnt=Counter(); bad=0; badnonreal=0; multi=0
for t in range(300):
    C=norm1(haar(rng)); cr=crit(C)
    if any(c[1] is None for c in cr): bad+=1; continue
    W=word(cr); L=''.join(l for _,l in W); ps=parse(L)
    r=len(L); cnt[r]+=1
    if len(ps)!=1: multi+=1; print('parses',L,ps)
    else:
        c=Counter(ps[0]); 
        if c['N']!=2 or c['G']!=2: print('NG',L,ps)
    # symmetric nonreal
    nr=[c for c in cr if not c[3]]
    for c in nr:
        if min(abs(1/np.conj(c[0])-d[0]) for d in nr)>1e-6: badnonreal+=1
print(cnt,'bad',bad,'multi',multi,'badnonreal',badnonreal)
