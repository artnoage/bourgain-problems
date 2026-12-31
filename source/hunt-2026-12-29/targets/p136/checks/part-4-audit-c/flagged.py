"""Explains the two flagged B of out_manyB_E7.txt: lists the critical sextuples with the largest log_B(Pi/x^mu).
Evidence, not proof."""
import sys
from collections import defaultdict
from math import log
from second_derivation import sextuples
from run213 import setup, x
R = 120
SEX = sextuples(R)
for name, expr, B0, mu in (("1=B^-1+...+B^-6", x**6 - x**5 - x**4 - x**3 - x**2 - x - 1, 1.98358, 2.0),
                           ("B^-1+B^-6=1", x**6 - x**5 - 1, 1.2852, 1.8)):
    B, P, beta, f = setup(expr, B0)
    inv = pow(beta, P - 2, P)
    pw = [1]
    for _ in range(R + 1): pw.append(pw[-1]*inv % P)
    res = []
    for plus, minus in SEX:
        idx = [(q, 1) for q in plus] + [(q, -1) for q in minus]
        for L in sorted({abs(q) for q, _ in idx}):
            hat = defaultdict(int)
            for q, s in idx: hat[min(abs(q), 10**6)] += s
            inside = [(abs(q), s) for q, s in idx if abs(q) <= L]
            if sum(s*pw[j] for j, s in inside) % P == 0: continue
            # exact cancellation: evaluate in floating point after removing a vanishing head
            hd, m = 0, None
            for j in sorted(h for h in hat if h <= L and hat[h]):
                if hd == 0: m = j
                hd = (hd + hat[j]*pw[j]) % P
            X = abs(sum(s*B**(-(j)) for j, s in inside if j >= m))
            lP = -0.5*sum(min(abs(q), L) for q, _ in idx)
            lx = max(log(X)/log(B), -L)
            res.append((lP - mu*lx, m, L, plus, minus))
    res.sort(reverse=True)
    print(name, "B=%.6f mu=%.1f; number of cases with log_B(Pi/x^mu) > 5 and m>=20:" % (B, mu), sum(1 for r in res if r[0] > 5 and r[1] >= 20))
    for r in res[:12]: print("   %.2f  m=%d L=%d  +%s -%s" % r)
    big = [r for r in res if r[1] >= 60]
    print("   largest for m>=60:", big[:3])
