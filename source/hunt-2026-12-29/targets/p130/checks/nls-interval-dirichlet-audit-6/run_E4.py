#!/usr/bin/env python3
"""E4: as E3, but with 14 modes (the virtual mode 13 is present; the resonance zone moves to the place given by the full system)."""
import numpy as np
from run_dyn import run,Delta,coupling
Q=(3,11,7,9); K=14; I1=0.1; small=1e-4; f2=0.1; T=100000.0
print('# E2: quadruple',Q,'modes 1..%d, I_1=%g, I_7=I_9=I_11=%g, other modes 1e-10, f2=%g, C=%.4f; T=%g'%(K,I1,small,f2,coupling(f2,Q),T))
for b,I3 in ((-1.0,8.0e-4),(-1.0,1.2e-3),(-1.0,4.5e-4),(1.0,8.0e-4)):
    I=np.full(K,1e-10); I[0]=I1; I[2]=I3; I[6]=I[8]=I[10]=small
    t,W,E,raw=run(K,b,f2,T,I,np.zeros(K),every=2)
    v=lambda j:W[:,j-1].max()-W[:,j-1].min()
    print('%3g %.4e  %+.3e   %.3f %.3f %.3f | dI3 %.2e dI11 %.2e   %s'%(b,I3,Delta(I,b,f2,Q),v(11)/small,v(7)/small,v(9)/small,v(3),v(11),E),flush=True)
