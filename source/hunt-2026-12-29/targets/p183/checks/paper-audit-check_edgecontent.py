"""numbers used in the report: thresholds at the edge and the crossing 2 chi = log 2 at E=2+la"""
import numpy as np
from math import log, acosh, cosh, sqrt
from check_ids2 import stationary
from check_edge import lyap
print("L2 threshold la<=cosh(log2)-1 =", cosh(log(2))-1, "  L4 threshold la<=cosh(2/3 log 2)-1 =", cosh(2/3*log(2))-1, "  Lipschitz (Halperin) la<=cosh(2log2)-1 =", cosh(2*log(2))-1)
lo, hi = 0.08, 0.2
for _ in range(14):
    m = (lo+hi)/2; f, h = stationary(2+m, m, n=2**16, tol=1e-12)
    if 2*lyap(f, h, 2+m, m) > log(2): hi = m
    else: lo = m
print("2chi(2+la)=log2 at la ~", (lo+hi)/2)
for l in (0.05, 0.02, 0.01, 0.005, 0.002):
    row = [l]
    for E, n, p in ((2+l, 2**17, 0.5), (2.0, 2**17, 2/3), (1.0, 2**15, 2)):
        f, h = stationary(E, l, n=n, tol=1e-12)
        row += [f"E={E:g}: chi/la^{p:.2f}={lyap(f, h, E, l)/l**p:.4f} ||f||_2={np.sqrt((f*f).sum()*h):.3f}"]
    print(*row, sep="  ")
