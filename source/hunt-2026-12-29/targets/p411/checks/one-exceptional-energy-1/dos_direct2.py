"""The two energies of dos_direct.py with small velocities (close to a large gap), with smaller windows (Auditor 1). Not a proof."""
from dos_direct import *
P1=Pot("AMO 6cos(2pi x)",[(1,6.0,0)]); P2=Pot("non-even: 5cos(2pi x)+0.75 sin(4pi x)",[(1,5.0,0),(2,0,0.75)])
for P,e,D in ((P1,1.3183094281,1.63110),(P2,-4.8130790418,0.49463)):
    ds=[3e-4,1e-4,3e-5,1e-5]; q=ids_diff(P,e,ds,100000000,[0.137,0.703])
    print(P.name,"e=%+.10f sum 1/|a| = %.5f | "%(e,D)+" ".join("d=%g: %.5f"%(d,qq/(2*d)) for d,qq in zip(ds,q)),flush=True)
