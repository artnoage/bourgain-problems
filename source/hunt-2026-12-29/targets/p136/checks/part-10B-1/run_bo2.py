import os
os.environ['OMP_NUM_THREADS']='1'
import bo,sys,numpy as np
bo.N=96; bo.x=2*np.pi*np.arange(96)/96; bo.k=np.arange(49); bo.KM=31; bo.mask=(bo.k<=31)&(bo.k>0)
def data(m,seed,target,dec=1.1):
    rng=np.random.default_rng(seed); out=[]
    for _ in range(m):
        c=np.zeros(bo.N//2+1,complex); n=np.arange(1,9)
        c[1:9]=(rng.normal(size=8)+1j*rng.normal(size=8))*np.exp(-dec*n)*n**0.5
        lo,hi=0.,40.
        for _ in range(60):
            mid=(lo+hi)/2
            if bo.actions(mid*c)[0,0]>target: lo=mid
            else: hi=mid
        out.append(lo*c)
    return np.array(out)
eps=float(sys.argv[1]); target=float(sys.argv[2]); dt=float(sys.argv[3]); T=float(sys.argv[4]); m=48
uh=data(m,11,target)
ts,dI,I0,de,Hm=bo.run(uh,eps,T,dt,250)
n=np.arange(1,13)
w=np.sum(n*np.abs(dI[:,:,1:13]),axis=-1)
H0=np.max(np.sqrt(np.sum(bo.k**6*np.abs(uh)**2,axis=-1)*2))
print('lambda_0(0)=%.2f eps=%.4f T=%g dt=%g  sum n|dI_n|: max over data,t: %.4f ; median over data of max over t: %.4f ; energy error %.1e ; max H3 %.1f (initial %.1f)'%(target,eps,T,dt,w.max(),np.median(w.max(axis=0)),de,Hm,H0),flush=True)
