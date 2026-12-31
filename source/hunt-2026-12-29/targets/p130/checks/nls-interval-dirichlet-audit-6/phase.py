#!/usr/bin/env python3
"""Measured frequencies for E2: divisor of (3,11,7,9) with I_1=0.1 and given I_3, when I_7=I_9=I_11 are tiny (1e-9).
The state is printed at the times 2 pi w, where the linear flow is the identity; omega_j-j^2 = - slope of arg q_j.
usage: phase.py b f2 I1 T I3 I3 ..."""
import subprocess,sys,numpy as np
from run_dyn import Delta
Q=(3,11,7,9); K=12
def freqs(b,f2,I,T,every=1,dt=0.005):
    args=['./dynq',str(K),repr(b),repr(f2),repr(T),repr(dt),str(every)]
    for x in I: args+=[repr(float(x)),'0.0']
    out=subprocess.run(args,capture_output=True,text=True).stdout.splitlines()
    D=np.array([[float(z) for z in l.split()[1:]] for l in out if l.startswith('Q')])
    t=D[:,0]; q=D[:,1::2]+1j*D[:,2::2]
    # Hann-weighted regression of the unwrapped phases
    w=np.hanning(len(t)+2)[1:-1]; res=[]
    for j in range(K):
        ph=np.unwrap(np.angle(q[:,j])); tm=(w*t).sum()/w.sum(); pm=(w*ph).sum()/w.sum()
        res.append(-(w*(t-tm)*(ph-pm)).sum()/(w*(t-tm)**2).sum())
    return np.array(res),q,t
if __name__=='__main__':
    b,f2,I1,T=map(float,sys.argv[1:5])
    print('# b=%g f2=%g I_1=%g T=%g; I_7=I_9=I_11=1e-9, other modes 1e-14'%(b,f2,I1,T))
    print('#  I_3        measured divisor    second order theory   difference')
    for x in sys.argv[5:]:
        I=np.full(K,1e-14); I[0]=I1; I[2]=float(x); I[6]=I[8]=I[10]=1e-9
        w,q,t=freqs(b,f2,I,T); D=w[2]+w[10]-w[6]-w[8]; D2=Delta(I,b,f2,Q)
        print('%.4e   %+.4e        %+.4e        %+.2e'%(float(x),D,D2,D-D2),flush=True)
