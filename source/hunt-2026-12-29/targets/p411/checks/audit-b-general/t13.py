# flatness for a pair v1=v2=v with int v^3 = 0 but v(c+-x) != -v(x) (covered by the strengthened Theorem 3(b) only)
from fl2 import *
import time,sys
from multiprocessing import Pool
GOLD=(np.sqrt(5)-1)/2; lam=1.7
b,g=0.12,0.08; a=-2*b*g
v=Pot({1:lam,2:lam*(a-1j*b),3:-1j*lam*g})
EPS=[1e-2,1e-3,1e-4]
def job(E): return flat2(MM,MM,E,EPS)
if __name__=='__main__':
    x=np.arange(8192)/8192; V=v.real(x); print('int v=%.2e int v^3=%.2e'%(V.mean(),(V**3).mean()),' sign changes of v prime:',int(np.sum(np.diff(np.sign(np.diff(np.append(V,V[:2]))))!=0)))
    t=time.time(); MM=M2(v,GOLD,0.10,n=1000000,ns=1500,seed=5)
    # acceleration on the spectrum: slope between y=0.10 and 0.12 and L>l
    W=[(Wfun(v,GOLD,e,0.10,512,150)[0].real,Wfun(v,GOLD,e,0.12,512,150)[0].real) for e in MM.xs[::50]]
    d=np.array([w[1]-w[0] for w in W]); print('W real part difference (0 if slope 2pi): max %.2e'%np.abs(d).max(),' max L-l on spectrum: %.2e'%np.max(MM.l(MM.xs,MM.Lx)),' min L %.3f'%MM.Lx.min(),flush=True)
    grid=np.round(np.arange(-9,9.01,0.1),3)
    with Pool(8) as p:
        R=p.map(job,grid,chunksize=2)
        for k,eps in enumerate(EPS):
            o=np.argsort([-r[k][0] for r in R])[:5]
            print('eps',eps,[(float(grid[q]),)+tuple(round(float(z),4) for z in R[q][k]) for q in o],flush=True)
            q=int(np.argmin(abs(grid))); print('   E=0:',[round(float(z),4) for z in R[q][k]],flush=True)
    print('time %.0f'%(time.time()-t))
