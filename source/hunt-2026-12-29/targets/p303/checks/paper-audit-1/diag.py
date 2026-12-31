# where along the paths does the computed f change its sign?  compare with f in 50-digit arithmetic from the same double-precision path points,
# and with the exact formula of f in the parameters of the path
import numpy as np, sys, collections, mpmath as mp
import follow as F
from flood import fJh
mp.mp.dps=50
def fmp(q):
    r0,r1,r2,d=[mp.mpf(float(v)) for v in q]; return r0**2*r1**2+r0**2*r2**2+r1**2*r2**2-2*r0*r1*r2*mp.cos(d)
rng=np.random.default_rng(int(sys.argv[2])); mode=sys.argv[3]; N=int(sys.argv[1]); n=0; st=collections.Counter(); worst=collections.defaultdict(lambda:(0,None)); first=collections.defaultdict(lambda:10**9)
while n<N:
    if mode=='edge':
        r=np.sort(rng.uniform(0,1,3)); u=rng.integers(4)
        if u==0: r[2]=r[1]+(1-r[1])*10**rng.uniform(-4,0)
        if u==1: r[0]=r[1]*r[2]/(r[1]+r[2])*(1+rng.choice([-1,1])*10**rng.uniform(-4,-.5))
        if u==2: r[0]=r[1]+r[2]-1+(1-r[2])*10**rng.uniform(-4,0)
        if u==3: r[1]=r[2]*(1-10**rng.uniform(-4,0))
        d=rng.uniform(0,np.pi) if rng.random()<.5 else 10**rng.uniform(-3,.4)
    else:
        r=np.sort(rng.uniform(0,1,3)); x=F.J2(r,0.)/(8*r.prod())
        if x<=0: continue
        dm=np.arccos(max(1-x,-1)); d=dm*(1-10**rng.uniform(-4,0))
    if not (0<r[0]<r[1]<r[2]<1 and 0<=d<=np.pi and F.J2(r,d)>1e-7): continue
    n+=1; n0=F.counts([[*r,d]])[0]
    try: P,lab=F.pathII(r,d) if n0==6 else F.pathI(r,d)
    except AssertionError as ex: st['assert '+str(ex)[:60]]+=1; continue
    P=np.array(P); f,J,h=fJh(*P.T)
    bad=np.where((np.sign(f[1:])!=np.sign(f[:-1]))&((h[1:]>0)|(h[:-1]>0)))[0]
    if len(bad)==0: continue
    # sizes of f and J^2 at the first sign change, index from the end of the path, and the sign of f there in 50 digits
    i=bad[0]; fm=[fmp(P[j]) for j in (i,i+1)]; s0=np.sign(f[0])
    st[(lab,'sign of the 50 digit f after the change is right' if (fm[1]>0)==(s0>0) else 'WRONG also with 50 digits')]+=1
    first[lab]=min(first[lab],len(P)-1-i)
    m=max(abs(f[i]),abs(f[i+1]))
    if len(P)-1-i>worst[lab][0]: worst[lab]=(len(P)-1-i,(len(P),r.tolist(),float(d),[float(x) for x in f[i-1:i+3]],[float(x) for x in h[i-1:i+3]],[float(x) for x in J[i-1:i+3]]))
for k,v in st.items(): print(k,v)
for k,v in worst.items(): print(k,'\n   ',v)
