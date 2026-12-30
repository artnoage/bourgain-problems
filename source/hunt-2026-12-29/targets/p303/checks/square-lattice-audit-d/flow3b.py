"""the five starts of flow3.py that stopped with a non-real pair at distance 1e-10 from the circle: what happens there?  auditor's code"""
from flow4 import *
for seed in (12,1,7,9,10):
    rng=np.random.default_rng(4000+seed)
    while True:
        C=norm1(haar(rng)); cr=crit(C)
        if any(c[1] is None for c in cr) or sum(c[3] for c in cr)!=14: continue
        d=info(C)
        if d is not None and d['clo']<1e-6: break
    J=[]; o=[]
    for rnd in range(6):
        r=follow(C,J); o.append('J=%s %s(%s) nonreal %.1e'%(J,r['end'],r.get('cross'),r.get('nonreal',9))); C=r['C']
        if r['end'].startswith('WALL'): J=sorted(J+[int(r['end'][-1])]); continue
        if r['end']=='CROSS': continue
        break
    print(seed,' -> '.join(o)); sys.stdout.flush()
