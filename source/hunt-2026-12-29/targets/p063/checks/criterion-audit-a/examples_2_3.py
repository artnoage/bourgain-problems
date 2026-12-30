#!/usr/bin/env python3
"""Example 2: exact rational evaluation of m_{S_k}(z,s) for alpha(y)=ay+b against the asymptotic formula of the text.
Example 3: exact cell formula for a two-level map with the divisibility and size conditions of v1 (3.1), (3.2); E=[0,1)."""
from fractions import Fraction as Fr
from math import floor
import random, sys
import numpy as np

def frac(x): return x-floor(x)
def inter(I, J): 
    a, b = max(I[0], J[0]), min(I[1], J[1]); return (a, b) if a < b else None

def m_affine(a, b, k, z, s, R):
    """|{y in [0,1]: y-z+s in [0,1], beta(y)+z in S_k, beta(y-z+s) in S_k}|, S_k={t in [-R,R]: {kt}<1/2}; beta=(a-1)y+b"""
    lo, hi = max(Fr(0), z-s), min(Fr(1), 1+z-s)
    if lo >= hi: return Fr(0)
    pts = {lo, hi}; c = k*(a-1)                     # phases k beta(y)+k z  and k beta(y)-c(z-s): break points where the phase is in (1/2)Z
    for off in (k*b+k*z, k*b-c*(z-s)):
        u, v = sorted((c*lo+off, c*hi+off)); j = floor(2*u)
        while Fr(j, 2) <= v:
            y = (Fr(j, 2)-off)/c
            if lo < y < hi: pts.add(y)
            j += 1
    pts = sorted(pts); tot = Fr(0)
    for u, v in zip(pts, pts[1:]):
        y = (u+v)/2; be = (a-1)*y+b; t1 = be+z; t2 = (a-1)*(y-z+s)+b
        if abs(t1) <= R and abs(t2) <= R and frac(k*t1) < Fr(1, 2) and frac(k*t2) < Fr(1, 2): tot += v-u
    return tot

def ex2():
    rnd = random.Random(5); print("Example 2: sup over random (z,s) of |m - formula|, and the special s_k=1/(2k(a-1))")
    for a, b in ((Fr(3), Fr(1, 3)), (Fr(-1), Fr(2)), (Fr(1, 2), Fr(-1, 7))):
        R = 1+max(abs(b), abs(a-1+b))+1
        for k in (10, 40, 160):
            e1 = e2 = 0; mn = 9
            for _ in range(60):
                z = Fr(rnd.randint(-1500, 1500), 1000); s = Fr(rnd.randint(-1000, 1000), 1000)
                x = frac(k*a*z-k*(a-1)*s); x = min(x, 1-x)
                f = max(1-abs(z-s), 0)*(Fr(1, 2)-x); e1 = max(e1, abs(m_affine(a, b, k, z, s, R)-f))
                z = Fr(rnd.randint(0, 5000), 10000); s = 1/(2*k*(a-1)); x = frac(k*a*z); x = min(x, 1-x)
                d = m_affine(a, b, k, z, Fr(0), R)-m_affine(a, b, k, z, s, R); e2 = max(e2, abs(d-(1-abs(z))*(Fr(1, 2)-2*x)))
                if x <= Fr(1, 8): mn = min(mn, d)
            print("  a=%s b=%s k=%d: error %.4f, error of the difference %.4f, min difference for |kaz|<=1/8: %.4f (text: >= 1/10 for large k, limit value 1/8)" % (a, b, k, e1, e2, mn))

def ex3():
    print("Example 3, two levels, E=[0,1): mean over z in Z_k of m(z,0); min; and max over z of the mean over s in [0,delta]")
    rng = np.random.default_rng(1)
    for kk, p2 in ((2, 257), (3, 257), (4, 257), (5, 1031)):          # kk plays the role of the index k: K=kk p, r = 4^kk p^2 q
        p1, q1 = 5, 2; r1 = 4*p1*p1*q1; q2 = r1*p1*2                   # r_1 p_1 | q_2, and p_1 q_1 | q_2
        r2 = 4**kk*p2*p2*q2; assert r2 % q2 == 0 and q2 % (r1*p1) == 0
        n = p2*q2; j = np.arange(n); h = 1/n
        v1 = ((j*p1*q1//n) % p1)**2 % p1; v2 = (j % p2)**2 % p2
        # exact residues: q2*beta = q2 v1/(r1p1) + q2 v2/(r2 p2);   r2*beta = r2 v1/(r1 p1) [integer] + v2/p2
        K = kk*p2; z0 = 1/32
        qb = (v2/(r2/q2*p2)) % 1; nu = v2/p2
        assert qb.max() <= 1/(2*K)
        B = (nu < .5)                                                 # beta(y) in S_k
        res0, res1 = [], []
        for _ in range(40):
            # random z in Z_k, given by i/q2 + x/r2 + t/r2 with small residues
            i = rng.integers(0, int(z0*q2)); x = rng.integers(0, max(1, r2//q2//(2*K))); t = rng.random()/8
            qz = (x+t)*(q2/r2); rz = t; assert qz < 1/(2*K)
            A = ((nu+rz) % 1 < .5) & (qb+qz < 1/K)
            N2 = 2*n; c = np.rint(np.fft.irfft(np.fft.rfft(A.astype(float), N2)*np.conj(np.fft.rfft(B.astype(float), N2)), N2))*h
            # c[I] = h sum_j A_j B_{j-I} (I mod 2n); m(w) is the linear interpolation of c at w = (z-s) n  (exact cell formula)
            zc = i*p2+qz*p2; I = int(np.floor(zc)); F = zc-I; val = lambda I, F: (1-F)*c[I % N2]+F*c[(I+1) % N2]
            res0.append(val(I, F))
            for dl in (1., .1, .01):                                  # exact mean over s in [0,delta], delta n an integer number of cells
                D = int(round(dl*n)); idx = np.arange(I-D, I+2); cc = c[idx % N2]
                # int_{I+F-D}^{I+F} of the interpolation: sum over unit steps of int_0^1 = mean over the shifted trapezoids
                a0 = cc[:-2]; a1 = cc[1:-1]; a2 = cc[2:]              # points I-D+t, t=0..D-1: from t+F to t+1+F
                v = ((1-F)*(a0*(1-F)/2+a1*(1+F)/2)+F*(a1*(2-F)/2+a2*F/2)).sum()/D; res1.append((dl, v))
        print("  k=%d p=%d q=%d r=%.3g: m(z,0) mean %.4f min %.4f (text: >= 3/8-|E|/32-o(1)=0.344);  max mean over s: %s (text <= 1/4+o(1))" %
              (kk, p2, q2, r2, np.mean(res0), min(res0), ", ".join("delta=%g: %.3f" % (d, max(v for e, v in res1 if e == d)) for d in (1., .1, .01))))

if __name__ == "__main__": ex2(); ex3()
