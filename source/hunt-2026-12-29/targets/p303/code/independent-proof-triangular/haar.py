# sanity check (not part of the proof): eigenvalues of the partial sums of R for Haar random coins
import numpy as np
from rwalk import *
rng=np.random.default_rng(5)
def haar():
    Z=(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))/np.sqrt(2)
    Q,T=np.linalg.qr(Z); d=np.diag(T); return Q*(d/abs(d))
gaps=[]
for i in range(60):
    C=haar(); e1=np.linalg.eigvalsh(R_partial(C,120)[0]); e2=np.linalg.eigvalsh(R_partial(C,240)[0])
    g1=min(np.diff(e1)); g2=min(np.diff(e2)); gaps.append((g2,g1))
    if i<12: print(np.round(e2,4),'gap N=120: %.4f  N=240: %.4f'%(g1,g2))
gaps.sort(); print('five smallest gaps (N=240, N=120):',[(round(a,4),round(b,4)) for a,b in gaps[:5]])
