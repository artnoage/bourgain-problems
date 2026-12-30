# same search as adversary.py for small disorder
import numpy as np
from multiprocessing import Pool
from adversary import job
if __name__=='__main__':
    for (W,l) in [(0.2,[1,1,-1,-1]),(0.2,[2,-1,-1])]:
        with Pool(8) as pool: out=pool.map(job,[(s,W,l,0.5) for s in range(48)])
        R=np.array([o[0] for o in out]); mx=R.max(0); ks=np.array([0.3,0.1,0.03,0.01,0.003,0.001])
        print('W=%g l=%s: sup found of p(kappa):'%(W,l),', '.join('%.0e: %.2e'%(k,p) for k,p in zip(ks,mx)),' p/kappa^(1/5):',', '.join('%.1e'%(p/k**.2) for k,p in zip(ks,mx)),flush=True)
        j=R[:,-1].argmax(); print('   best past at kappa=1e-3:',np.round(out[j][1],3))
