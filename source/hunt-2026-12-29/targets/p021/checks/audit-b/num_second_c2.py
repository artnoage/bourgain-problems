#!/usr/bin/env python3
"""Sharper look at the rank-one term c_2 p(-u0) of the second derivation: coefficient of u^0 in b_1 R a(z^j), j>=1, against c_2 (-u0)^j."""
import contextlib, io
import numpy as np
src = open("num_second.py").read().split("\nV = lambda l, k: 1.0")[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
for a0 in (2.0, 2*np.pi-1.8):
    i0 = np.argmin(np.abs(ph-a0)); u0 = zeta[i0]; c2 = S0[i0]/O[i0]
    for j in (1, 2):
        prev = None
        for r in (0.99, 0.995, 0.9975, 0.99875):
            w = r*u0
            hz = (zeta-w)/(1-np.conj(w)*zeta); P = (1-r*r)/np.abs(1-np.conj(w)*zeta)**2
            hi = (zi-w)/(1-np.conj(w)*zi)
            x = (hz**j*s+sweep(mi*hi**j))/O
            v = (x*P).mean()
            rich = None if prev is None else 2*v-prev
            print(f"u0={u0:.3f} j={j} r={r}: coefficient {v:.6f}  Richardson {rich if rich is None else np.round(rich,6)}   predicted {c2*(-u0)**j:.6f}")
            prev = v
