# kernel of the model problem with frozen phases + small gadget (anchors), importance sampling of resonant configurations
import numpy as np
from modes import mode   # runs the checks of modes.py too
from scipy.optimize import brentq
rng=np.random.default_rng(5)
def run(K,A,nper=600):
    th=rng.uniform(0,np.pi,K); th[:4]=rng.uniform(-A/2,A/2,4); th[4:8]=np.pi/2+rng.uniform(-A/2,A/2,len(th[4:8]))
    tau=lambda n: np.tanh(rng.standard_normal(n))
    kinds=[('cot1',1,1),('tan',1,1)]+[('cot2',r,t) for r in range(1,(K-1)//2+1) for t in (1,-1)]
    rows=[]
    for kind,r,t in kinds:
        got=0; tries=0
        while got<nper and tries<200000:
            tries+=1
            x=tau(K); j=rng.integers(0,4) if kind!='tan' else rng.integers(4,min(8,K))
            def kap(s):
                y=x.copy(); y[j]=s; return mode(kind,th+A*y,r,t)[2]
            # the solving phase moves in (theta-A,theta+A) on one side of the singularity
            c0=(0-th[j])/A if kind!='tan' else (np.pi/2-th[j])/A
            lo,hi=(c0+1e-7,1) if rng.random()<.5 else (-1,c0-1e-7)
            a,b=kap(lo),kap(hi)
            if a*b>=0: continue
            s=brentq(kap,lo,hi,xtol=1e-15); y=x.copy(); y[j]=s; psi=th+A*y
            E=np.abs(mode(kind,psi,r,t)[0])**2
            if abs(kap(s))>1e-5*np.sqrt(E.max()): continue
            f=np.stack([np.sin(2*psi),np.cos(2*psi),np.ones(K),y**3,y**2*np.sin(7*y)],1)
            rows.append((E[:,None]*f).reshape(-1)/E.max()); got+=1
    M=np.array(rows); M=M/np.linalg.norm(M,axis=1,keepdims=True)
    c=np.linalg.norm(M,axis=0); U,s,Vt=np.linalg.svd(M/c); v=(Vt[-1]/c).reshape(K,-1); v/=np.abs(v).max()
    print('K',K,'A',A,M.shape,'smallest s.v. (columns normalised)',s[-4:]); print('null vector max deviation from sin2psi', np.abs(v/v[0,0]-np.array([1,0,0,0,0])).max())
run(7,.5); run(7,.2); run(11,.3); run(13,.2)
