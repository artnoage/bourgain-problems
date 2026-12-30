"""
Item (f): supremum over exponential sums (all coefficients) for small N, for comparison with test_f_opnorm.py.
"""
import numpy as np, test_f_power as t, warnings, time
warnings.filterwarnings('ignore')
t.rng=np.random.default_rng(1); t0=time.time()
for N,ps in ((2,(2.5,2.9,3.0,10/3,3.6)),(3,(2.5,2.9,3.0,10/3,3.6)),(4,(2.9,10/3)),(5,(2.9,10/3)),(6,(2.9,10/3))):
    for p in ps:
        res=[]
        for name,a in t.starts(N,3):
            if name in ('random sparse','oblique plane','hyperplane'): continue
            h,_=t.ascend(a.astype(complex),N,3,p,80); res.append('%s %.3f->%.3f'%(name,h[0],h[-1]))
        print('exponential sums n=4 N=%d p=%.3f: '%(N,p),' | '.join(res),' [%ds]'%(time.time()-t0),flush=True)
for N,ps in ((2,(3,3.5,3.8,4,4.5)),(3,(3,3.5,3.8,4,4.5)),(4,(3,3.5,3.8,4,4.5)),(6,(3,3.5,3.8,4,4.5)),(8,(3,3.5,3.8,4,4.5))):
    for p in ps:
        res=[]
        for name,a in t.starts(N,2):
            if name in ('random sparse','oblique plane','hyperplane'): continue
            h,_=t.ascend(a.astype(complex),N,2,p,80); res.append('%s %.3f->%.3f'%(name,h[0],h[-1]))
        print('exponential sums n=3 N=%d p=%.3f: '%(N,p),' | '.join(res),' [%ds]'%(time.time()-t0),flush=True)
