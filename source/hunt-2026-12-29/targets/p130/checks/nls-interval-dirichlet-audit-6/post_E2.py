#!/usr/bin/env python3
"""Prediction for the runs E2 with the complete reduced model of one degree of freedom:
H_red(x,phi) = int_0^x Delta(I+kappa s) ds + 2 C I_1 sqrt(I_a I_b I_c I_d) cos phi,  I_a,I_b -> +x, I_c,I_d -> -x,
Delta from (3.19), the cubic term -(b/4) sum I_j^2 and the f2-part of degree 6 (this one also contributes to the twist)."""
import re, sys, numpy as np
from run_dyn import Delta, coupling
Q=(3,11,7,9); K=12
def predict(I1,I3,small,b,f2):
    I=np.full(K,1e-10); I[0]=I1; I[2]=I3; I[6]=I[8]=I[10]=small
    C=coupling(f2,Q)
    kap=np.zeros(K); kap[2]=kap[10]=1; kap[6]=kap[8]=-1
    lo,hi=-min(I3,small),small
    xs=np.linspace(lo,hi,41); D=np.array([Delta(I+kap*s,b,f2,Q) for s in xs]); p=np.polyfit(xs/small,D,3)   # Delta is quadratic in x
    P=np.polyint(p)
    x=np.linspace(lo+1e-12,hi-1e-12,200001); base=(np.polyval(P,x/small)-np.polyval(P,0))*small
    Pi=np.sqrt(np.maximum((I3+x)*(small+x)*(small-x)**2,0)); cp=2*abs(C)*I1*Pi
    h0=2*C*I1*np.sqrt(I3*small**3)
    ok=(base-cp<=h0+1e-20)&(h0<=base+cp+1e-20)
    i=np.argmin(abs(x)); a=i
    while a>0 and ok[a-1]: a-=1
    e=i
    while e<len(x)-1 and ok[e+1]: e+=1
    return Delta(I,b,f2,Q),(x[e]-x[a])/small
if __name__=='__main__':
    print('#  b   I_3        Delta0      observed (max-min)/I_11   predicted    dI_3 (absolute)  dI_11')
    for l in open(sys.argv[1]):
        if l.startswith('#') or not l.strip(): 
            if l.startswith('# E2'):
                print(l.strip()); f2=float(re.search(r'f2=([^,]+),',l).group(1)); I1=float(re.search(r'I_1=([^,]+),',l).group(1)); sm=float(re.search(r'I_11=([^,]+),',l).group(1))
            continue
        t=l.split(); b=float(t[0]); I3=float(t[1])
        obs=float(t[3]); d3=re.search(r'dI3 (\S+)',l).group(1); d11=re.search(r'dI11 (\S+)',l).group(1)
        D0,pr=predict(I1,I3,sm,b,f2)
        print('%3g %.4e  %+.3e   %.3f   %.3f   %s %s'%(b,I3,D0,obs,pr,d3,d11))
    if len(sys.argv)>2:
        print('# predicted exchange for a scan of I_3, b=-1 and b=+1')
        for b in (-1.0,1.0):
            for I3 in (1e-4,2e-4,5e-4,1e-3,1.5e-3,1.8e-3,2e-3,2.5e-3,3e-3,4e-3,6e-3,1e-2):
                D0,pr=predict(I1,I3,sm,b,f2); print('%3g %.2e %+.3e %.3f'%(b,I3,D0,pr))
