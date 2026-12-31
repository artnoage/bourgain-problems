#!/usr/bin/env python3
"""Prediction for E2 with two corrections of the second order theory:
(i) the divisor at the exact standing wave of the mode 1 (terms of order I_1^3 and higher, see standing2.py, coupling3.py),
(ii) the initial value of the mode 3 in normal form coordinates: q_3 - p_3, p_3 = forced component of the standing wave (first order (b/16)|q_1|^2 q_1)."""
import re,sys,numpy as np
from standing2 import solve
import post_E2 as P
from run_dyn import Delta as D0
Q=(3,11,7,9)
def pred(I1,I3,small,b,f2,corr=(1,1)):
    w,p=solve(I1,b,f2,True); ex=w[2]+w[10]-w[6]-w[8]
    I=np.full(12,1e-10); I[0]=I1; s=(ex-D0(I,b,f2,Q))*corr[0]
    J3=(np.sqrt(I3)-p[2]*np.sign(p[0])*corr[1])**2
    old=P.Delta; P.Delta=lambda I,b,f2,Q:D0(I,b,f2,Q)+s
    try: r=P.predict(I1,J3,small,b,f2)
    finally: P.Delta=old
    return r+(J3,)
if __name__=='__main__':
    for l in open(sys.argv[1]):
        if l.startswith('# E2'):
            print(l.strip()); f2=float(re.search(r'f2=([^,]+),',l).group(1)); I1=float(re.search(r'I_1=([^,]+),',l).group(1)); sm=float(re.search(r'I_11=([^,]+),',l).group(1))
            print('#  b  I_3        observed | second order theory: Delta_0, exchange | with (i),(ii): I_3 (normal form), Delta_0, exchange')
        if l.startswith('#') or not re.match(r'\s*-?1 ',l): continue
        t=l.split(); b=float(t[0]); I3=float(t[1]); D2,p2=P.predict(I1,I3,sm,b,f2); D,p,J=pred(I1,I3,sm,b,f2)
        print('%3g %.3e   %s | %+.3e  %.3f | %.3e  %+.3e  %.3f'%(b,I3,t[3],D2,p2,J,D,p))
