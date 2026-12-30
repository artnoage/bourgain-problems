# flatness at energies E = sum of two gap edges (the candidates allowed by Theorem 3(a) with a small radius), golden omega
from fl2 import *
from t8_gaps import gaps
import time
from multiprocessing import Pool
lam=1.7; GOLD=(np.sqrt(5)-1)/2; EPS=[1e-2,1e-3,1e-4]
V={'cos12':Pot({1:lam,2:0.1*lam}),'gen':Pot({1:lam,2:lam*(0.10-0.12j),3:0.051j})}
def job(E): return flat2(MM,MM,E,EPS)
if __name__=='__main__':
    for name,v in V.items():
        ks,tg,l,r,L=gaps(v,GOLD,5)
        o=np.argsort(-(r-l))[:6]; A=[(int(ks[i]),float(l[i]),float(r[i])) for i in o]
        # x = right end of a gap (no spectrum in (x-r0,x)), xt = left end of a gap (no spectrum in (xt,xt+r0)); also the ends of the spectrum
        MM=M2(v,GOLD,0.10,n=1000000,ns=1500,seed=7)
        ks0,tg0,l0,r0,_=ks,tg,l,r,L
        arr=np.ascontiguousarray(v.real((0.1234+np.arange(1000000)*GOLD)%1.0))
        def Nf(e):
            e=np.ascontiguousarray(np.array([e]),dtype=float); a=np.empty(1); b=np.empty(1); lib.ids_L(arr,1000000,e,1,a,b); return a[0]
        lo,hi=-9.0,0.0
        for _ in range(45):
            mid=(lo+hi)/2
            if Nf(mid)>3e-6: hi=mid
            else: lo=mid
        smin=hi; lo,hi=0.0,9.0
        for _ in range(45):
            mid=(lo+hi)/2
            if Nf(mid)<1-3e-6: lo=mid
            else: hi=mid
        smax=lo
        R=[a[2] for a in A]+[smin]; Lf=[a[1] for a in A]+[smax]
        Es=sorted(set(round(x+y,7) for x in R for y in Lf))
        t=time.time()
        with Pool(8) as p: res=p.map(job,Es,chunksize=1)
        print(name,'gaps (k,left,right):',[(k,round(a,4),round(b,4)) for k,a,b in A],' min, max of the spectrum',round(smin,5),round(smax,5),' number of energies',len(Es))
        for k,eps in enumerate(EPS):
            q=int(np.argmax([z[k][0] for z in res])); print('  eps',eps,'max over edge sums: E=%.5f'%Es[q],[round(float(z),4) for z in res[q][k]],flush=True)
        print('  time %.0f'%(time.time()-t))
