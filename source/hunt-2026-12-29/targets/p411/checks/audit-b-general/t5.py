from fl2 import *
import time,sys
from multiprocessing import Pool
lam=1.7
def pot(name):
    if name=='amo': return Pot({1:lam})
    if name=='amo175': return Pot({1:1.75})
    if name=='amo220': return Pot({1:2.2})
    if name=='cos12': return Pot({1:lam,2:0.1*lam})
    if name=='gen': return Pot({1:lam,2:lam*(0.10-0.12j),3:0.051j})
    if name=='-gen': return Pot({1:-lam,2:-lam*(0.10-0.12j),3:-0.051j})
    if name=='-cos12': return Pot({1:-lam,2:-0.1*lam})
pairs=[('amo','amo'),('cos12','cos12'),('gen','-gen'),('gen','gen'),('amo','amo175'),('amo','amo220'),('cos12','-cos12'),('cos12','gen')]
EPS=[1e-2,1e-3,1e-4]
def job(a):
    i,j,E=a; return flat2(MM[i],MM[j],E,EPS)
if __name__=='__main__':
    names=sorted(set(sum(map(list,pairs),[])))
    t=time.time()
    MM={n:M2(pot(n),GOLD,0.10 if 'amo' not in n else 0.15,n=1000000,ns=1500,seed=3+k) for k,n in enumerate(names)}
    print('models',time.time()-t,flush=True)
    grid=np.round(np.arange(-9,9.01,0.1),3)
    with Pool(8) as p:
        for i,j in pairs:
            R=p.map(job,[(i,j,E) for E in grid],chunksize=2)
            np.save('fl5_%s_%s.npy'%(i,j),np.array([[[float(z) for z in b] for b in r] for r in R]))
            for k,eps in enumerate(EPS):
                o=np.argsort([-r[k][0] for r in R])[:5]
                print(i,j,'eps',eps,[(float(grid[q]),)+tuple(round(float(z),4) for z in R[q][k]) for q in o],flush=True)
            print('  time %.0f'%(time.time()-t),flush=True)
