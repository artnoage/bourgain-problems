#!/usr/bin/env python3
"""phase.txt (measured divisor of (3,11,7,9), 12 modes, f2=0.1, I_1=0.1, I_7=I_9=I_11=1e-9) against the prediction for the system with 12 modes:
exact divisor at the standing wave of mode 1 (12 modes) + second order terms with I_3 (corrK.pred)."""
import re,sys
from corrK import pred
b=None
print('#  b   I_3        measured      predicted (12 modes)   difference')
for f in sys.argv[1:]:
    for l in open(f):
        m=re.match(r'# b=(\S+) f2=(\S+) I_1=(\S+)',l)
        if m: b,f2,I1=[float(x) for x in m.groups()]; continue
        if l.startswith('#') or not l.strip(): continue
        x,D=[float(z) for z in l.split()[:2]]
        P=pred(12,I1,x,1e-9,b,f2)[0]
        print('%3g  %.2e   %+.4e   %+.4e             %+.1e'%(b,x,D,P,D-P))
