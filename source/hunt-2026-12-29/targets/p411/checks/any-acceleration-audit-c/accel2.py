"""acceleration at the energies ehat(t), t=c, c+-rp0/2, that occur in the random cases of c10_test2.py; and distance of ehat(c) from the spectrum of a box of 1201 sites"""
import numpy as np
from collections import Counter
from accel_lib import L, ns
C=Counter(); rows=[]
for seed in range(1,7):
    for name,Mo,K,q,x0,c0,rp0,ec in ns['cases'](seed):
        coef=[(int(k),float(l),float(ph)) for k,l,ph in Mo.co]; om=float(Mo.om)
        ec=[float(a) for a in ec]; rp=float(rp0)
        eh=lambda s: sum(a*s**j for j,a in enumerate(ec))
        n=1201; kk=np.arange(n)-600; v=sum(2*l*np.cos(2*np.pi*m*(float(x0)+float(c0)+kk*om)+ph) for m,l,ph in coef)
        w=np.linalg.eigvalsh(np.diag(v)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1))
        acc=[(L(coef,om,eh(s),0.004)-L(coef,om,eh(s),0.002))/(2*np.pi*0.002) for s in (-rp/2,0,rp/2)]
        d=min(abs(w-ec[0])); rows.append((name,np.round(acc,2).tolist(),round(d,4)))
        C[(name.split()[0],int(round(max(acc))))]+=1
for r in rows: print(*r)
print(sorted(C.items()))
