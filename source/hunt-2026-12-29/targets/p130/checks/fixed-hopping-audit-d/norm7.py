import numpy as np, time
from drv import *
N=80; n=161; X=np.arange(-N,N+1); prof=np.exp(-0.1*np.abs(X)); A=np.array([3e-2,1e-2,3e-3,1e-3,3e-4,1e-4,3e-5,1e-5])
out=[]
from multiprocessing import Pool
def one(seed):
    rng=np.random.default_rng(1000+seed); V=rng.uniform(0,4,n); z=np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n)); u0=np.sqrt(prof)*z
    R=run(V,np.ones(n),A,np.repeat(u0[:,None],8,1),0.25,1e7,40)
    q=R['qT']; H=lambda q,a: np.sum(V[:,None]*np.abs(q)**2,0)+2*np.sum((q[1:].conj()*q[:-1]).real,0)+0.5*a*np.sum(np.abs(q)**4,0)
    q0=np.repeat(u0[:,None],8,1)
    return np.sum(np.abs(q)**2,0)/np.sum(np.abs(u0)**2)-1,(H(q,A)-H(q0,A))/H(q0,A)
if __name__=='__main__':
    t=time.time()
    with Pool(4) as P: r=P.map(one,range(4))
    for a in r: print('norm drift t=1e7',np.abs(a[0]).max(),'energy drift',np.abs(a[1]))
    print(time.time()-t)
