"""Exact check of all exponent inequalities of Sections 4 and 5 (and those of 6-8 that use the constants of 4.1).
Each inequality has the form  lhs > rhs  with both sides polynomial in the free parameters
 e=eps' in (0,1/400], d0=delta_0 in (0,1], d=delta in [d0,3/2], e5B, epsA, eps5A>=400e, kB>=1, kA>=1, b1<=min(e5B/4,om)/2,
 kap<=1/(100(kA+kB+2)), 1/K <= 1e-3 e d0 b1 min(e5B,om)/(kB+2).
We test on a large grid of extreme and random parameter values with exact rational arithmetic; for a power of rho the larger
exponent is the smaller number."""
from fractions import Fraction as F
import random, itertools
random.seed(1)
bad = {}
margin = {}
def chk(name, lhs, rhs, scale=None):
    """require lhs > rhs"""
    if not lhs > rhs: bad.setdefault(name, []).append((lhs, rhs))
    m = (lhs-rhs)/(abs(rhs) if rhs else 1)
    margin[name] = min(margin.get(name, m), m)

def run(e, d0, d, e5B, kA, kB, fb, fk, fN):
    eh, c3, c5 = e/100, e/8, e/32
    e2 = 6*eh+c3+2*c5; c4 = c3-2*c5
    k1 = d0/1080
    w1 = e*d0/2000; om = eh*w1/40
    # b1: some value (1-e)(4/5)^(q-1) <= half min(e5B/4, om); fb in (4/5,1] models rounding
    b1 = F(1, 2)*min(e5B/4, om)*fb
    kap = F(1, 100*(kA+kB+2))*fk
    invN0 = F(1, 1000)*e*d0*kap*b1*min(e5B, om)/(kB+2)*fN
    invK = invN0/kap
    # ---- 4.1
    chk('4.1 eps2<e/2', e/2, e2)
    chk('4.1 om<=k1 eh/256', k1*eh/256, om)
    # ---- Lemma 15 (N1), exponents of w
    chk('N1 list: d/30 > d0/40', d/30, d0/40)
    chk('N1 list: d0/40 > 2w1', d0/40, 2*w1)
    chk('N1 measure: 3/5 w1 > w1/2', F(3, 5)*w1, w1/2)
    # (N2)
    chk('N2 list: e d0/12 > 2 w1', e*d0/12, 2*w1)
    chk('N2 r^-2: b1 e/16 > 2/K', b1*e/16, 2*invK)
    chk('N2 1-e/4-e/16 > 1-e/2', 1-e/4-e/16, 1-e/2)
    chk('N2 eps exponent = 3e/16', -e/16-e/4+e/2+F(1, 10**12), 3*e/16)
    chk('N2 measure', (3*e/16)*(d0/3)-2*w1, e*d0/24)
    # ---- 5.1
    chk('L17 4/5', F(4, 5), F(1, 2)); chk('L17 1-e', 1-e, F(1, 2))
    chk('(5.2) L', eh*d0/3, 4*om)
    chk('(5.2) N: 20om-b1>4om', eh*w1/2-b1, 4*om)
    # ---- Step 1
    chk('S1 (a) eps2 > 4eh+c3+c5', e2, 4*eh+c3+c5)
    chk('S1 (b) c3-c5 > c4', c3-c5, c4)
    chk('S1 (b) 1-4eh > c3', 1-4*eh, c3)
    chk('S1 final near', c5*d0/2-4*om, w1/5)
    chk('S1 final far', w1/4-4*om, w1/5)
    # ---- Step 2
    chk('K list', (F(1, 2)-e2)*d0/3, w1)
    chk('S list', c4*d0/4, w1)
    chk('O1', (F(1, 4)-2*invK)*d0/3-d*invK-w1-4*om, w1/5)
    chk('O2', c4*d0/6-d*invK-w1-4*om, w1/5)
    # ---- Step 3
    chk('G_m neigh', e2, 4*eh); chk('G_m mass', w1/2, 2*om)
    chk('S3 1/2-2/K>1/4', F(1, 2)-2*invK, F(1, 4)); chk('S3 1/2-2/K>c4/2', F(1, 2)-2*invK, c4/2)
    chk('S3 1-eps2>1/2', 1-e2, F(1, 2))
    # ---- used in Section 6
    eg = min(e5B, om)/4
    chk('6.5 eg+b1<e5B', e5B, eg+b1)
    chk('6.6 eg<=om', om, eg)
    chk('6.6 w^{w1}<=rho^{w1/2}', (1-e)*w1, w1/2)
    chk('6.6 eps2<e', e, e2)
    chk('6.6 (5.5): 1-2eh,1-3eh > 1-4eh', 1-3*eh, 1-4*eh)
    chk('6.7 6om<w1/10', w1/10, 6*om)
    chk('6.1 lengths alpha', 1, (12*kB+7)*kap); chk('6.1 lengths beta', 1, (24*kB+3)*kap)
    # ---- used in Section 7
    chk('7 K\'e>=1 in case 1', 2*b1*e/invK, 1)   # K' e >= 2 b1 K e
    chk('7 s<=MM^{-1/3}', (1-e)*(1-e/4)/2, F(1, 3))
    chk('7.1 lengths', 1, 2*(12*kA+7)*kap)
    chk('7 list lemma3: e d0/12>2 w1', e*d0/12, 2*w1)
    # Case 1: 2 b1 K < K
    chk('case1 2b1K<=K', 1, 2*b1)
    # product form: N0-2K >= 2K+2
    chk('product form', 1, 4*kap+2*invN0)
    # 8.4: T^{-1+4kap} <= r
    chk('8.4 1-4kap > 1/N0', 1-4*kap, invN0)
    chk('8.4 T r^{2N0-K}<=r', 1-kap, invN0)

ext_e = [F(1, 400), F(1, 10**3), F(1, 10**6)]
ext_d0 = [F(1), F(1, 2), F(1, 10**4)]
for e, d0 in itertools.product(ext_e, ext_d0):
    for d in (d0, F(3, 2)):
        for e5B in (F(99, 100), F(1, 10**3), F(1, 10**12)):
            for kA, kB in ((1, 1), (1, 10**6), (10**6, 1)):
                for fb in (F(1), F(4, 5)):
                    for fk in (F(1), F(1, 7)):
                        run(e, d0, d, e5B, kA, kB, fb, fk, F(1))
for _ in range(20000):
    e = F(1, random.randint(400, 10**random.randint(3, 9))); d0 = F(random.randint(1, 1000), 1000)
    d = d0+(F(3, 2)-d0)*F(random.randint(0, 1000), 1000)
    run(e, d0, d, F(1, random.randint(2, 10**random.randint(1, 12))), random.randint(1, 1000), random.randint(1, 1000),
        F(random.randint(801, 1000), 1000), F(random.randint(1, 1000), 1000), F(random.randint(1, 1000), 1000))
print('violations:', {k: v[:2] for k, v in bad.items()})
for k, v in margin.items(): print(f'{k:36s} min relative margin {float(v):.3g}')
