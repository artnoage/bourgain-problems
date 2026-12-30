"""la=1/2, E in 1/2+Z: letters in SL_2(Z), discrete group => nu singular. Compare growth of ||f_r||_2 with the resolution, and with nearby / smaller couplings."""
import numpy as np
from check_ids2 import stationary
for l,E in ((0.5,0.5),(0.5,1.5),(0.5,2.5),(0.5,1.0),(0.45,0.5),(0.45,1.5),(0.3,0.5),(0.1,1.5),(0.02,2.02)):
    r=[]
    for n in (2**11,2**13,2**15,2**17,2**19):
        f,h=stationary(E,l,n=n,tol=1e-12); r.append(np.sqrt((f*f).sum()*h))
    print(f"la={l} E={E}: ||f||_2 at 2^11..2^19 cells:", " ".join("%.3f"%x for x in r), flush=True)
