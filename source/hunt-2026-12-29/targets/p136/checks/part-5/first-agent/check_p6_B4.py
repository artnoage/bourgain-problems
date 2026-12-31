#!/usr/bin/env python3
"""First agent, proof of Proposition 26.2: (1) the solution space of (31.3) on a finite box, exact rank modulo a prime (upper bound for the dimension);
(2) a second obstruction (not used in the text): the coefficient of M_kappa |z_l|^2, kappa = (26.6), in Z_8 for three rational G (exact, by brackets)."""
from fractions import Fraction as Fr
from itertools import product
import random
P = 2**31-1
def rank_mod(rows, ncol):
    rows = [r[:] for r in rows]; rk = 0; piv = {}
    for r in rows:
        r = {i: x % P for i, x in r.items() if x % P}
        while r:
            i = min(r)
            if i not in piv:
                inv = pow(r[i], P-2, P); piv[i] = {j: x*inv % P for j, x in r.items()}; rk += 1; break
            c = r[i]
            for j, x in piv[i].items():
                y = (r.get(j, 0)-c*x) % P
                if y: r[j] = y
                else: r.pop(j, None)
    return rk
class D(dict):
    def __getitem__(self, k): return dict.__getitem__(self, k) if k in self else 0
for d, N in ((2, 2), (2, 3), (3, 1)):
    pts = list(product(range(-N, N+1), repeat=d)); idx = {x: i for i, x in enumerate(pts)}
    vec = [x for x in product(range(-2*N, 2*N+1), repeat=d) if any(x)]
    add = lambda x, y, s=1: tuple(a+s*b for a, b in zip(x, y))
    indep = lambda p, q: any(p[i]*q[j]-p[j]*q[i] for i in range(d) for j in range(i))
    rows = set()
    for b in pts:
        for q in vec:
            if add(b, q) not in idx or add(b, q, -1) not in idx: continue
            for p in vec:
                c = add(b, p)
                if c not in idx or add(c, q) not in idx or add(c, q, -1) not in idx or not indep(p, q): continue
                r = {}
                for x, s in ((add(b, q), 1), (b, -2), (add(b, q, -1), 1), (add(c, q), -1), (c, 2), (add(c, q, -1), -1)):
                    r[idx[x]] = r.get(idx[x], 0)+s
                r = tuple(sorted((i, x) for i, x in r.items() if x))
                if r: rows.add(r)
    rows = [{i: x for i, x in r} for r in rows]
    class L(list): pass
    rk = 0; piv = {}
    for r0 in rows:
        r = {i: x % P for i, x in r0.items()}
        while r:
            i = min(r)
            if i not in piv:
                inv = pow(r[i], P-2, P); piv[i] = {j: x*inv % P for j, x in r.items()}; rk += 1; break
            c = r[i]
            for j, x in piv[i].items():
                y = (r.get(j, 0)-c*x) % P
                if y: r[j] = y
                else: r.pop(j, None)
    print(f"d={d}, box [-{N},{N}]^{d}: {len(pts)} unknowns, {len(rows)} equations, dimension of the solution space <= {len(pts)-rk};",
          f"polynomials of degree <= 2: {1+d+d*(d+1)//2}")
from check_p5_order8 import make
n6 = ((3, 1), (-1, 2), (-2, -3)); m6 = ((2, -1), (1, 3), (-3, -2))
bad = 0; tot = 0
for G in ((Fr(17, 10), Fr(13, 31), Fr(23, 9)), (Fr(5, 7), Fr(-11, 37), Fr(19, 13)), (Fr(29, 11), Fr(41, 43), Fr(7, 5))):
    tree, A6, H2, om = make(G)
    vals = []
    for l in ((0, 0), (1, 0), (0, 1), (1, 1), (5, 4), (-7, 9)):
        c = 24*24*H2(tuple(sorted(n6+(l,))), tuple(sorted(m6+(l,)))); vals.append(float(c)); tot += 1; bad += (c == 0)
    print("G =", tuple(map(str, G)), " h_1-coefficient of kappa:", A6(tuple(sorted(n6)), tuple(sorted(m6))), " coefficients of M_kappa|z_l|^2:", ["%.5g" % v for v in vals], flush=True)
print("cases:", tot, " zero:", bad)
