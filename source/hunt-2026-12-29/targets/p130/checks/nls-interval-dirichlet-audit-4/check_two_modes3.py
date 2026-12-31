#!/usr/bin/env python3
"""Is the deviation 6e-7 in check_two_modes2 (A) (b=1, f2=3, eps=0.01) a truncation effect?
Vary the truncation |k| <= KM of the time harmonics of U and |k| <= K, |n-j| <= S of the linear problem."""
import check_two_modes as T, check_two_modes2_core as C
from mpmath import mpf, sqrt, nstr
eps = mpf('0.01'); a = 10**6; Q = (a, 3*a+5, a+3, 3*a+4)
kz = mpf(1)/Q[0]**2+mpf(1)/Q[1]**2-mpf(1)/Q[2]**2-mpf(1)/Q[3]**2
for (NM, KM, S, K) in ((12, 4, 12, 4), (12, 4, 12, 8), (12, 4, 24, 8), (12, 6, 24, 12), (16, 6, 24, 12)):
    T.NM, T.KM = NM, KM
    r, w1, w2, V, W, err = C.low(1, 3, sqrt(eps), sqrt(eps*mpf('0.35')), mpf(1), mpf(3))
    c2 = sum(x*x for (s, k), x in V.items() if s)/4 - sum(x*x for x in W.values())/2
    x = [T.nu(j, w1, w2, V, W, S, K) for j in Q]
    s = (x[0]+x[1]-x[2]-x[3])/kz
    print(f"NM={NM} KM={KM} S={S} K={K}: residual {nstr(err,2)}, c2 = {nstr(c2,13)}, quotient - 1 = {nstr(s/c2-1,5)}", flush=True)
