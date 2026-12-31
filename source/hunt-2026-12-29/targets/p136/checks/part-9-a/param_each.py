"""Threshold (in y, l = 10^y) of every single condition of param_check.py, for four values of kappa."""
from param_check import *
grid = [mpf(i)/4 for i in range(4, 200)]
for kap in ("1e-30", "1e-6", "0.1", "0.99"):
    last = {}
    for x in grid:
        c, m, r, ml = conditions(mpf(10)**x, kap)
        for k, v in c.items():
            last.setdefault(k, None)
            if not v: last[k] = x
    print("kappa =", kap)
    for k, v in last.items(): print(f"   {k:45s} last failure at y = {mp.nstr(v, 5) if v is not None else 'none (from y = 1)'}")
