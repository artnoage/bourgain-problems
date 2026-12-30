#!/usr/bin/env python3
"""
Referee's independent NON-rigorous check: Gragg-Bulirsch-Stoer extrapolation (modified midpoint rule, no Taylor steps) with
100 decimal digits for  R'' = -R'/r + (1+m^2/r^2) R - R^3,  M' = R^2 r,  P' = R^4 r.
Start at r0 = 1/2, 5/8 with the power series of v (200 terms); a wrong series would give different results for the two r0.
Compared: R(r1), R'(r1), int_0^r1 R^2 r dr (alpha = midpoint) with the printed values of the two programs; Pohozaev identity
int R^2 r = (1/2) int R^4 r; behaviour for alpha_-, alpha_+ beyond r1 and the values at the printed r_-, r_+.
Usage: numeric_gbs.py m
"""
import json
import re
import sys
import time
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 100
KMAX = 26
SEQ = [2*(k+1) for k in range(KMAX)]


def F2m(q):
    return mp.mpf(q.numerator)/q.denominator


def rhs(m, r, y):
    R, S = y[0], y[1]
    q = R*R
    return [S, -S/r+(1+m*m/(r*r))*R-q*R, q*r, q*q*r]


def gbs(m, r, y, H):
    """one extrapolated step"""
    T = []
    f0 = rhs(m, r, y)
    for k, n in enumerate(SEQ):
        h = H/n
        a = y
        b = [u+h*v for u, v in zip(y, f0)]
        for i in range(1, n):
            f = rhs(m, r+i*h, b)
            a, b = b, [u+2*h*v for u, v in zip(a, f)]
        f = rhs(m, r+H, b)
        # Gragg smoothing
        row = [[(u+v+h*w)/2 for u, v, w in zip(a, b, f)]]
        for l in range(k):
            q = (mp.mpf(n)/SEQ[k-l-1])**2-1
            row.append([x+(x-z)/q for x, z in zip(row[l], T[l])])
        T = row
    err = max(abs(u-v) for u, v in zip(T[-1], T[-2]))
    return T[-1], err


def series(m, al, r0, n=200):
    a, b, c, x = [mp.mpf(al)], [], [], r0**2
    for i in range(n):
        b.append(mp.fdot(a[:i+1], a[i::-1]))
        c.append(mp.fdot(a[:i+1], b[i::-1]))
        a.append((a[i]-(c[i-m] if i >= m else 0))/(4*(i+1)*(i+1+m)))
    b.append(mp.fdot(a, a[::-1]))
    R = r0**m*sum(c*x**i for i, c in enumerate(a))
    S = r0**(m-1)*sum((2*i+m)*c*x**i for i, c in enumerate(a))
    d = [mp.fdot(b[:i+1], b[i::-1]) for i in range(n+1)]
    M = r0**(2*m+2)*sum(c*x**i/(2*i+2*m+2) for i, c in enumerate(b))
    Q = r0**(4*m+2)*sum(c*x**i/(2*i+4*m+2) for i, c in enumerate(d))
    return [R, S, M, Q]


def path(m, al, r0, stops, watch=None):
    """values at the stops (Fractions)"""
    r, y, out, emax = Fr(r0), series(m, al, F2m(r0)), {}, mp.mpf(0)
    for s in stops:
        while r < s:
            H = Fr(1, 32) if r < 4 else Fr(1, 16) if r < 10 else Fr(1, 2)
            H = min(H, s-r)
            y, e = gbs(m, F2m(r), y, F2m(H))
            r += H
            emax = max(emax, e)
            if watch:
                watch(r, y)
        out[s] = y
    return out, emax


if __name__ == "__main__":
    m = int(sys.argv[1])
    t = time.process_time()
    st = json.load(open("copies/certificate_vortex.json"))["states"][m]
    n, r1 = int(st["n"]), Fr(st["r1"])
    txt = open("copies/out_vortex_arb.txt").read().split("m = ")[m+1]
    num = r"\[(-?[0-9.e-]+) \+/- ([0-9.e-]+)\]"
    pR = re.search(r"R\(\d+\) in "+num, txt).groups()
    pS = re.search(r"R'\(\d+\) in "+num, txt).groups()
    pB = re.search(r"R'\(r_-\) in "+num+r" > 0 at r_- = ([0-9/]+)", txt).groups()
    pC = re.search(r"R\(r_\+\) in "+num+r" < 0 at r_\+ = ([0-9/]+)", txt).groups()
    pM = re.search(r"R\^2 r dr in "+num, txt).groups()
    one = mp.mpf(10)**50
    res = []
    for r0 in (Fr(1, 2), Fr(5, 8)):
        out, e = path(m, (mp.mpf(n)+mp.mpf(1)/2)/one, r0, [r1])
        y = out[r1]
        res.append(y)
    y = res[0]
    print(f"m = {m}, alpha = midpoint, r1 = {r1}; two starts r0 = 1/2, 5/8 differ by",
          mp.nstr(max(abs(a-b) for a, b in zip(*res)), 3), "; largest GBS error estimate", mp.nstr(e, 3))
    print("   R(r1)  =", mp.nstr(y[0], 16), " program 1:", pR, " inside:", abs(y[0]-mp.mpf(pR[0])) <= mp.mpf(pR[1]))
    print("   R'(r1) =", mp.nstr(y[1], 16), " program 1:", pS, " inside:", abs(y[1]-mp.mpf(pS[0])) <= mp.mpf(pS[1]))
    ma = 2*mp.pi*y[2]
    print("   2 pi int_0^r1 R^2 r dr =", mp.nstr(ma, 30), " program 1 (with tail):", pM, " inside:", abs(ma-mp.mpf(pM[0])) <= mp.mpf(pM[1]))
    U = y[0]
    ka = mp.sqrt(1-U*U)
    print("   tail bound 2 pi U^2 (r1/2k + 1/4k^2) =", mp.nstr(2*mp.pi*U*U*(mp.mpf(int(r1))/(2*ka)+1/(4*ka*ka)), 5),
          " Pohozaev defect int R^2 r - (1/2) int R^4 r on (0,r1):", mp.nstr(y[2]-y[3]/2, 5))
    # alpha_-, alpha_+ beyond r1
    rm, rp = Fr(pB[2]), Fr(pC[2])
    log = {"R": [], "S": []}
    out, e = path(m, mp.mpf(n)/one, Fr(1, 2), [rm], lambda r, y: log["R"].append((r, y[0], y[1])) if r > r1 else None)
    z = out[rm]
    print(f"   alpha_-: at r_- = {rm}: R = {mp.nstr(z[0], 8)}, R' = {mp.nstr(z[1], 12)}; program 1: {pB[:2]}, inside: {abs(z[1]-mp.mpf(pB[0])) <= mp.mpf(pB[1])};",
          "R > 0 at all grid points:", all(v[1] > 0 for v in log["R"]), "; first grid point with R' > 0:", next((float(v[0]) for v in log["R"] if v[2] > 0), None))
    log2 = []
    out, e = path(m, mp.mpf(n+1)/one, Fr(1, 2), [rp], lambda r, y: log2.append((r, y[0], y[1])) if r > r1 else None)
    z = out[rp]
    print(f"   alpha_+: at r_+ = {rp}: R = {mp.nstr(z[0], 12)}, R' = {mp.nstr(z[1], 8)}; program 1: {pC[:2]}, inside: {abs(z[0]-mp.mpf(pC[0])) <= mp.mpf(pC[1])};",
          "R' < 0 at all grid points:", all(v[2] < 0 for v in log2), "; first grid point with R < 0:", next((float(v[0]) for v in log2 if v[1] < 0), None))
    print(f"   ({time.process_time()-t:.1f} s)", flush=True)
