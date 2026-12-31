"""One random coin in each of the 144 components of G: eigenvalues of R (numerical evidence for (iii), independent of C_flat)."""
import numpy as np
from multiprocessing import Pool
from crit import haar, coords, Phi
from path55 import orient
from Rnum import Rnum
def job(C):
    R,t,off=Rnum(C,150,True); e=np.linalg.eigvalsh(R); h=np.linalg.eigvalsh(t[0]); return min(e[1]-e[0],e[2]-e[1]),abs(e-h).max()
if __name__=="__main__":
    rng=np.random.default_rng(21); D={}
    while len(D)<144:
        C=haar(rng); x,y=coords(C); key=((tuple(np.argsort(x)),tuple(np.argsort(y))),bool(Phi(x,y)>1),int(orient(C)))
        D.setdefault(key,[]) 
        if len(D[key])<3: D[key].append(C)
    ks=list(D); allC=[(k,C) for k in ks for C in D[k]]
    with Pool(8) as p: r=p.map(job,[C for _,C in allC],chunksize=4)
    best={}
    for (k,_),(g,er) in zip(allC,r): best[k]=max(best.get(k,(0,0)),(g,er))
    print("components:",len(best)," coins:",len(allC)); g=np.array([best[k][0] for k in ks]); er=np.array([best[k][1] for k in ks])
    print("smallest (over components) of the best minimal eigenvalue gap: %.4f; largest difference between n<=75 and n<=150 partial sums: %.1e"%(g.min(),er.max()))
    inside=np.array([k[1] for k in ks]); print("components with Phi>1:",inside.sum()," with Phi<1:",(~inside).sum())
