#!/usr/bin/env python3
"""NOT a proof.  The corners of my_corner_test.py for m = 6,...,14 with longer arcs, to see where r = max|y_j| settles."""
from my_corner_test import corner
w = 1e-2
for m, ii, LL in ((6, (17, 32), (300, 1000)), (8, (92, 128), (1000, 2000)), (10, (30, 512), (1000, 2000)), (12, (1908, 2048), (1000, 2000)), (14, (4081, 8192), (2000, 4000))):
    for i in ii:
        for Lf in LL:
            R = corner(m, i, w, float(Lf), h0=1.0)
            print(f"m={m:2d} i={i:5d} |dv|={R['jump']:.2e} L={R['L']:.0f} r={R['r']:.4f} (j={R['jr']}) r/(|dv|/w^.5)^.5={R['r']/(R['jump']*w**-.5)**.5:.3f} "
                  f"gain={-R['S']:.4e} min={R['pos']} it={R['it']} res={R['g']:.0e}", flush=True)
print("finished", flush=True)
