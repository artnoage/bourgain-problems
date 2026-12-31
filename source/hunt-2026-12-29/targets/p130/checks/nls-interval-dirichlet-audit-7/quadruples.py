#!/usr/bin/env python3
"""All quadruples a^2+b^2=c^2+d^2, 1<=a<c<=d<b<=B: exact test of Lemma 3.11(a) and (3.20), and the sizes used in Lemma 6.5.
Exact rational arithmetic for b<=B1, floating point (with a safety margin) for b<=B2."""
from fractions import Fraction as F
from collections import defaultdict
import sys, math
B1 = int(sys.argv[1]) if len(sys.argv) > 1 else 110
B2 = int(sys.argv[2]) if len(sys.argv) > 2 else 2000

def quads(B):
    S = defaultdict(list)
    for x in range(1, B+1):
        for y in range(x, B+1):
            S[x*x+y*y].append((x, y))
    for v in S.values():
        if len(v) > 1:
            for i in range(len(v)):
                for j in range(i+1, len(v)):
                    (a, b), (c, d) = v[i], v[j]
                    if a > c: a, b, c, d = c, d, a, b
                    yield a, b, c, d

n = 0
mn = dict(z=None, z4=None, G=None, ca=None, bd=None)
def upd(k, val, q):
    if mn[k] is None or val < mn[k][0]: mn[k] = (val, q)
for a, b, c, d in quads(B1):
    n += 1
    assert a < c <= d < b
    z = F(1, a*a)+F(1, b*b)-F(1, c*c)-F(1, d*d)
    assert z == F((a*a+b*b)*(c*c-a*a)*(d*d-a*a), (a*b*c*d)**2)
    upd('z', z*a**4, (a, b, c, d))
    z4 = F(1, a**4)+F(1, b**4)-F(1, c**4)-F(1, d**4)
    assert 0 < z4 <= F(3, a*a)*z
    upd('ca', F(c-a), (a, b, c, d)); upd('bd', F(d, b), (a, b, c, d))
    for l in range(1, a):
        G = lambda j: F(2*(j*j+l*l), (j*j-l*l)**2)
        t = G(a)+G(b)-G(c)-G(d)
        assert t >= 2*z
        upd('G', t/(2*z), (a, b, c, d, l))
    # momentum never vanishes in degree 4
    for e2 in (1, -1):
        for e3 in (1, -1):
            for e4 in (1, -1): assert a+e2*b+e3*c+e4*d != 0
print(f"exact, b<={B1}: {n} quadruples; all assertions of Lemma 3.11(a), (3.20) and 'no momentum conservation in degree 4' hold")
for k, t in (('z', 'min a^4 kappa.z (text: >= 1/2)'), ('ca', 'min c-a'), ('bd', 'min d/b (b < sqrt2 d)'), ('G', 'min of sum kappa_j G_l(j^2) / (2 kappa.z) over l<a (text: >= 1)')):
    print(f"  {t}: {float(mn[k][0]):.6f} at {mn[k][1]}")

# larger range in floating point
n = 0; m1 = (9e9, None); m3 = (9e9, None); mz = {}
for a, b, c, d in quads(B2):
    n += 1
    z = (a*a+b*b)*(c*c-a*a)*(d*d-a*a)/(a*b*c*d)**2
    if z*a**4 < m1[0]: m1 = (z*a**4, (a, b, c, d))
    if c-a < m3[0]: m3 = (c-a, (a, b, c, d))
    if a >= 2:
        r = z*a**3
        if r < mz.get('r', (9e9,))[0]: mz['r'] = (r, (a, b, c, d))
print(f"\nfloating point, b<={B2}: {n} quadruples; min a^4 kappa.z = {m1[0]:.5f} at {m1[1]}; min(c-a) = {m3[0]} at {m3[1]}; min over a>=2 of a^3 kappa.z = {mz['r'][0]:.5f} at {mz['r'][1]}")
print("family b=3a+5, c=a+3, d=3a+4: a^3 kappa.z =", [round((a*a+(3*a+5)**2)*((a+3)**2-a*a)*((3*a+4)**2-a*a)/(a*(3*a+5)*(a+3)*(3*a+4))**2*a**3, 4) for a in (1, 10, 100, 10**4)], "-> 480/81 =", round(480/81, 4))

# relative size of the generating function of |q_1|^2 q_a q_b q_c^* q_d^* with the divisor A^2 kappa.z/25, M large: log2 of the relative change of the actions, sum over quadruples
print("\nsum over quadruples of a^4 ((a/(bcd))^{M'/2}+(b/(acd))^{M'/2}+(c/(abd))^{M'/2}+(d/(abc))^{M'/2}) for M'=20 (rapidly convergent):")
for a0 in (1, 2, 3, 5, 10, 20):
    s = 0.0
    for a, b, c, d in quads(300):
        if a >= a0:
            p = a*b*c*d
            s += a**4*sum((x*x/p)**10 for x in (a, b, c, d))
    print(f"   a>={a0}: {s:.3e}")
