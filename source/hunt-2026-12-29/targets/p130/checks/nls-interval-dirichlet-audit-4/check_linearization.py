#!/usr/bin/env python3
"""Direct test of the lower bound in Lemma 6.5 (one low mode, infinitesimal high modes).
Exact standing wave u = exp(-i w t) phi(x), phi = sqrt2 sum p_j sin jx (j odd), -phi'' + f(phi^2) phi = w phi,
f(y) = b y + f2 y^2, mass I_1 = sum p_j^2 prescribed.  Linearization: nu^2 = eigenvalues of L_- L_+ in the odd sector.
For a quadruple kappa the number kappa.nu is compared with -(b^2/8) I_1^2 sum kappa_j G_1(j^2)
and with the lower bound (b^2/25) A^2 kappa.z  (here A = I_1/0.45 is the worst case allowed by I_1 >= 0.45 A).
50 digits.  Not interval arithmetic: numerical evidence only."""
from mpmath import mp, mpf, matrix, lu_solve, sqrt
import sys
mp.dps = 50

def standing(m, b, f2, J=25):
    p = {j: mpf(0) for j in range(1, J+1, 2)}
    p[1] = sqrt(m)
    for it in range(200):
        rho = {}
        for i, x in p.items():
            for j, y in p.items():
                t = x*y
                rho[abs(i-j)] = rho.get(abs(i-j), mpf(0)) + t
                rho[i+j] = rho.get(i+j, mpf(0)) - t
        rho = {k: v for k, v in rho.items() if k <= 2*J}
        # f(rho) and 2 rho f'(rho) as cosine series V0 + sum V_k cos kx
        r2 = {}
        for i, x in rho.items():
            for j, y in rho.items():
                t = x*y/2
                r2[abs(i-j)] = r2.get(abs(i-j), mpf(0)) + t
                r2[i+j] = r2.get(i+j, mpf(0)) + t
        V = {}
        for k in set(rho) | set(r2):
            V[k] = b*rho.get(k, mpf(0)) + f2*r2.get(k, mpf(0))
        Up = {}
        for k in set(rho) | set(r2):
            Up[k] = 2*(b*rho.get(k, mpf(0)) + 2*f2*r2.get(k, mpf(0)))
        g = {j: mpf(0) for j in p}
        for j in g:
            s = mpf(0)
            for i, x in p.items():
                s += x*(V.get(0, mpf(0)) if i == j else V.get(abs(i-j), mpf(0))/2) - x*V.get(i+j, mpf(0))/2
            g[j] = s
        w = 1 + g[1]/p[1]
        new = {j: (p[1] if j == 1 else -g[j]/(mpf(j)**2 - w)) for j in p}
        nm = sum(x*x for j, x in new.items() if j != 1)
        new[1] = sqrt(m - nm)
        err = max(abs(new[j]-p[j]) for j in p)
        p = new
        if err < mpf(10)**(-46): break
    return p, w, V, Up

def mat(V, w, modes):
    n = len(modes); A = matrix(n, n)
    for x, i in enumerate(modes):
        for y, j in enumerate(modes):
            v = (V.get(0, mpf(0)) if i == j else V.get(abs(i-j), mpf(0))/2) - V.get(i+j, mpf(0))/2
            A[x, y] = v + ((mpf(i)**2 - w) if i == j else 0)
    return A

def freqs(m, b, f2, wanted):
    p, w, V, Up = standing(m, b, f2)
    res = {}
    for par in (0, 1):
        js = sorted(j for j in wanted if j % 2 == par)
        if not js: continue
        # window around every wanted mode (coupling j -> j +- 2k has size A^k)
        for j in js:
            lo = max(1 if par else 2, j-36); hi = j+36
            modes = [i for i in range(lo, hi+1) if i % 2 == par]
            Lm = mat(V, w, modes)
            VV = {k: V.get(k, mpf(0)) + Up.get(k, mpf(0)) for k in set(V) | set(Up)}
            Lp = mat(VV, w, modes)
            B = Lm*Lp
            n = len(modes)
            x = matrix(n, 1); x[modes.index(j)] = 1
            lam = B[modes.index(j), modes.index(j)]
            for it in range(12):
                C = B.copy()
                for k in range(n): C[k, k] -= lam
                try: y = lu_solve(C, x)
                except ZeroDivisionError: break
                k0 = modes.index(j)
                dl = x[k0]/y[k0]
                x = y/y[k0]
                lam += dl
                if abs(dl) < mpf(10)**(-42)*abs(lam): break
            res[j] = sqrt(lam)
    return res

def G1(j): return 1/mpf(j-1)**2 + 1/mpf(j+1)**2

quads = [(2, 9, 6, 7), (2, 11, 5, 10), (3, 14, 6, 13), (4, 33, 9, 32), (7, 23, 17, 17), (5, 20, 8, 19),
         (10, 35, 13, 34), (20, 65, 23, 64), (40, 125, 43, 124), (12, 220, 60, 212)]
assert all(Q[0]**2+Q[1]**2 == Q[2]**2+Q[3]**2 for Q in quads)
# one with b >> a:  a^2+b^2=c^2+d^2, a=6,c=11: 85 = 1*85 -> b=43,d=42 ; a=10,c=21: 341=1*341 -> 171,170
quads += [(6, 43, 11, 42), (10, 171, 21, 170)]
print(" b   f2   I1     quadruple            kappa.z       kappa.nu        /(I1^2 kz b^2)   (3.19)/(I1^2 kz b^2)  ratio   bound ok")
allok = True
for (b, f2) in ((1, 0), (1, 3), (-1, 2)):
    for I1 in (mpf('0.01'), mpf('0.0001')):
        for (a, B, c, d) in quads:
            assert a*a+B*B == c*c+d*d
            nu = freqs(I1, mpf(b), mpf(f2), {a, B, c, d})
            kz = 1/mpf(a)**2+1/mpf(B)**2-1/mpf(c)**2-1/mpf(d)**2
            S = nu[a]+nu[B]-nu[c]-nu[d]
            lead = -mpf(b)**2/8*I1**2*(G1(a)+G1(B)-G1(c)-G1(d))
            Aw = I1/mpf('0.45')
            good = abs(S) >= mpf(b)**2/25*Aw**2*kz
            allok &= good
            print(f"{b:2d} {f2:3d} {float(I1):7.4f}  ({a},{B};{c},{d})".ljust(36), mp.nstr(kz, 6).rjust(12), mp.nstr(S, 8).rjust(16),
                  mp.nstr(S/(I1**2*kz), 8).rjust(16), mp.nstr(lead/(I1**2*kz), 8).rjust(16), mp.nstr(S/lead, 7).rjust(12), good, flush=True)
print("lower bound (b^2/25) A^2 kappa.z satisfied in all cases:", allok)
