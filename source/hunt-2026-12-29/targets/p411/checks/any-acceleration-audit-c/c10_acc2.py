"""Section 10 test at energies IN the spectrum with acceleration exactly two (determined numerically): Lemma 10.2 (rank, size of eigenvalues) and Lemma 10.3 (signature)"""
import sys, random, numpy as np, mpmath as mp
import c10_test2 as c
from c10_test import Model
from accel_lib import L
job=int(sys.argv[1]); random.seed(1000+job)
only=int(sys.argv[2]) if len(sys.argv)>2 else None; nodes=int(sys.argv[3]) if len(sys.argv)>3 else 6000
gold=(mp.sqrt(5)-1)/2; sq2=mp.sqrt(2)-1
ok=True; done=0
while done<3:
    om=random.choice([gold,sq2]); r=lambda a,b: '%.6f'%random.uniform(a,b)
    co=[(2,r(1.3,2.0),0),(1,r(0.05,0.5),r(0,6.28)),(3,r(0.0,0.15),r(0,6.28))]
    M=Model(co,om); coef=[(k,float(l),float(ph)) for k,l,ph in co]
    x0,cc,rp=r(0,1),r(0,1),r(0.012,0.04)
    n=601; kk=np.arange(n)-300; v=sum(2*l*np.cos(2*np.pi*m*(float(x0)+float(cc)+kk*float(om))+ph) for m,l,ph in coef)
    w=np.linalg.eigvalsh(np.diag(v)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1))
    e0=float(random.choice(list(w[60:540])))
    acc=(L(coef,float(om),e0,0.004)-L(coef,float(om),e0,0.002))/(2*np.pi*0.002)
    if abs(acc-2)>0.03: continue
    K=random.randint(18,28); q=random.randint(K//2,K-4); deg=random.choice([1,2,3])
    ec=['%.9f'%e0,'%.6f'%random.uniform(-6,6)]
    if deg>=2: ec.append('%.6f'%random.uniform(-60,60))
    if deg>=3: ec.append('%.6f'%random.uniform(-400,400))
    if only is not None and done!=only: done+=1; continue
    ok&=c.run('acc=%.3f e0=%.4f job %d/%d'%(acc,e0,job,done),M,K,q,x0,cc,rp,ec,n=nodes); done+=1
print('ALL CONVERGED CASES AGREE:',ok)
