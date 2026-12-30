"""Every inequality between exponents that is used in Sections 1-5 and 8 of RESULT.md, checked for random admissible
parameters.  Everything is written as T^{e}; 'strict' inequalities (needed to absorb constants C(Gamma)) are tested with
a strict sign and the relative margin is recorded.  Exact rational arithmetic is used (fractions), so no rounding."""
import random
from fractions import Fraction as F
from math import log2, floor

random.seed(20261230)
margins = {}

def rec(name, lhs, rhs, strict=True):
    """lhs < rhs (strict) or lhs <= rhs"""
    ok = lhs < rhs if strict else lhs <= rhs
    if not ok:
        raise SystemExit("FAIL %s: %s !< %s" % (name, float(lhs), float(rhs)))
    d = (rhs - lhs) / max(abs(rhs), abs(lhs), F(1, 10**60))
    margins[name] = min(margins.get(name, d), d)

def rnd(a, b):
    return a + (b - a) * F(random.randint(1, 10**6), 10**6)

for it in range(20000):
    d0 = rnd(F(0), F(1)) if random.random() < .5 else F(1, random.randint(2, 10**4))
    delta = random.choice([d0, rnd(d0, F(2)) * F(999999, 1000000) if rnd(d0, F(2)) < 2 else d0, F(1999, 1000)])
    if not (d0 <= delta < 2):
        delta = d0
    # ---- parameters of section 3 (eps_E(kappa) in (0, kappa/8] arbitrary, may be decreased)
    fr = lambda: random.choice([F(1), rnd(F(0), F(1)), F(1, random.randint(1, 10**5))])
    k1 = d0 / 16
    kR = k1 / 2; eR = kR / 8 * fr()
    k2 = k1 / 8; e2 = k2 / 8 * fr()          # kappa'', eps''
    c3 = e2 / (17 * k2)
    kap = min(k1 / 16, e2 / 16, c3 * eR / 16)
    eC = kap / 8 * fr()
    eps2 = eC / kap
    n = 0
    while 2**n * eps2 <= 1:
        n += 1
    assert 2**(n - 1) * eps2 <= 1 < 2**n * eps2
    sC, s2, sR = [random.randint(1, 50) for _ in range(3)]
    k = sC + 2 * n * s2 + n * sR
    eb = c3 * eps2 * eR / (16 * kR)
    ep = min(eC, e2, eR) / 4
    rec("c3<1/100", c3, F(1, 100))
    rec("eps2<=1/8", eps2, F(1, 8), False)
    # everything in powers of M:  M1=M^{1/2}, tau=M^{-4}
    # ---- Lemma 3
    rec("L3: rho^{1/2}>=tau (rho>=1/M)", F(1, 2), F(4))
    rec("L3: delta/16>=kappa1", k1, delta / 16, False)
    # ---- type g: N=M1
    rec("g: eps_C-kappa*eps2=0", eC, kap * eps2, False); rec("g: eps_C-kappa*eps2=0 (b)", kap * eps2, eC, False)
    rec("g: range eps'<eps_C", ep, eC)
    # ---- type (a,nu): N=e^{u/2}, u=x log M1, x in [eps2,1]
    x = random.choice([eps2, F(1), rnd(eps2, F(1))])
    N = x / 2 * F(1, 2)             # log_M N
    rec("a: N>=M^{eps2/4}", eps2 / 4, N, False)
    rec("a: N<=M^{1/4}", N, F(1, 4), False)
    rec("a: threshold eps''/kappa''=17 c3", 17 * c3, e2 / k2, False)
    # radii: upper exponent
    rec("a: radius<=M^{-eps_b}", eb, N * (F(17, 2) * c3 - 4 * c3))
    rec("a: radius>=1/M", N / 2, F(1))
    rec("a: mass exponent", 4 * kap + 32 * c3 * k2 - 51 * c3 * k2, e2)
    rec("a: kappa1/2=4kappa''", k1 / 2, 4 * k2, False)
    rec("a: range", ep, e2)
    # ---- type (o,nu): N=e^{c3 u/2}
    No = c3 * x / 2 * F(1, 2)
    Nmin = c3 * eps2 / 4
    rec("o: N>=N_min", Nmin, No, False)
    rec("o: |x| >= N^{1/2}", F(1, 2), F(1, 2) + ep)
    # Nhat in [N^{1/2}, C N^{1+eps'}]
    y = random.choice([F(1, 2), 1 + ep, rnd(F(1, 2), 1 + ep)])
    Nh = y * No
    rec("o: 3rho<=M^{-eps_b}", eb, Nh * eR / kR)
    rec("o: 3rho>=1/M", Nh, F(1))
    rec("o: |y_j| (N^-2) << 1/Nhat", Nh, 2 * No)
    rec("o: theta(F_j)^-1 <= Nhat^{8kappa/c3}", 4 * kap / c3 * No, 8 * kap / c3 * Nh, False)
    rec("o: 8kappa/c3<=eps_R/2", 8 * kap / c3, eR / 2, False)
    rec("o: kappa1=2kappa_R", k1, 2 * kR, False)
    rec("o: Nhat^{-eps_R}<=N^{-eps'}", ep * No, eR * Nh)
    rec("o: error N^{-1+eps'}<=N^{-eps'}", ep, 1 - ep)
    # ---- Prop 5: errors tau*M, tau^{1/2} versus N^{-eps'}
    rec("P5: tau M<=tau^{1/2}", F(1) - 4, F(-2))
    rec("P5: tau^{1/2}<=N^{-eps'}", ep * F(1, 2), F(2))
    # ---- Section 5
    e4 = F(1) / (6 * k + F(3, 4))
    rec("S5: T s tau^{2k}=M", F(1, 3) - 2 * k * e4, e4 / 4, False); rec("S5: (b)", e4 / 4, F(1, 3) - 2 * k * e4, False)
    rec("S5: s<=tau", e4, F(2, 3))
    rec("S5: T s^2<=tau^{1/2}", e4 / 2, F(1, 3))
    rec("S5: 2eps'<=1/4", 2 * ep, F(1, 4))
    # ---- Section 8 (powers of T)
    e4p = F(1) / (8 * k + 8)
    e4d = e4p * min(F(1, 10), c3 * eps2 / (16 * (2 * k + 2)))
    Mp, M = e4p / 4, e4d / 4
    Nmp, Nm = Mp * c3 * eps2 / 4, M * c3 * eps2 / 4
    wp, w = Nmp / 4, Nm / 4            # varpi'=T^{-wp}, varpi=T^{-w}
    rec("8.3a", (4 * k + 1) * e4d, F(1, 2)); rec("8.3a'", (4 * k + 1) * e4p, F(1, 2))
    rec("8.3b", 10 * w, wp, False)
    rec("8.3c", (2 * k + 2) * e4d, Nmp, False)
    e6 = d0 / 400 * random.choice([F(1), rnd(F(0), F(1)), F(1, 10**4)])
    e7 = e6 * e4d / (4 * e4p); e7p = 4 * e7
    rec("eps7' identity", wp * e7p, w * e6, False); rec("eps7' identity b", w * e6, wp * e7p, False)
    rec("eps7'<=eps6", e7p, e6, False)
    # direct level: s<=tau <=> r>=M tau^{-2k-1}/T ; error T r^2 s^2=M^2 tau^{-4k}/T
    rec("L9: error<=tau^{1/2}", 2 * M + 4 * k * e4d - 1, -e4d / 2)
    rec("L9: N^{-1/2+2eps'}<varpi", w, Nm * (F(1, 2) - 2 * ep))
    # transposed level: s=M'/(T r1 tau'^{2k})
    sp = 1 - Mp - 2 * k * e4p           # s=T^{-sp}
    rec("L10: s<=T^{-1/2}", F(1, 2), sp)
    rec("L10: s<=tau'", e4p, sp)
    rec("L10: error T r1^2 s^2<=tau'^{1/2}", 1 - 2 * sp, -e4p / 2)
    rec("L10: N^{-1/2+2eps'}<=varpi'^{3/2}", F(3, 2) * wp, Nmp * (F(1, 2) - 2 * ep), False)
    rec("L10: eps7'<delta/2", e7p, delta / 2)
    rec("L11: N^{-2}<=varpi'", wp, 2 * Nmp)
    rec("L11: tau'<=varpi'^{1/4}", wp / 4, e4p)
    rec("L11: s<=varpi'^{1/4}", wp / 4, sp)
    # levels
    rmin = 1 - M - (2 * k + 1) * e4d     # M tau^{-2k-1}/T = T^{-rmin}
    rec("r_m<=N'min/T", -(rmin) + w / 2, Nmp - 1)
    rec("s#<r1 : M'/T", Mp, F(1))
    # Lemma 8 applied
    rec("8 eps6/delta<=1/50", 8 * e6 / delta, F(1, 50), False)
    rec("w d^-4<=varpi^{1-1/40}", 8 * e6 / delta, F(1, 40))
    rec("w<=c8 d^4", 8 * e6 / delta, F(1))
    # E_j
    rec("E_j radius", F(1, 12), (F(1, 2) - F(1, 40) - F(1, 8)) / 4)
    rec("E_j normal error", F(1, 8), 1 - F(1, 40))
    rec("E_j sum", d0 / 20, delta / 12 - 4 * e6)
    # E#_N : w=varpi'^{1/4}, theta=varpi'^{eps7'}
    rec("E# w d^-4<=varpi'^{1/5}", F(1, 5), F(1, 4) - 8 * e7p / delta)
    rec("E# g(L0)<=varpi r'", w, wp / 5 - w / 2)
    rec("E# radius", F(1, 12), (1 - F(1, 40) - F(1, 8)) / 4)
    # E_inf
    rec("E_inf: C2 error<=varpi'^{1/2}", F(1, 2), 1 - 8 * e7 / delta)
    rec("E_inf: varpi'^{1/2}<=varpi", w, wp / 2)
    rec("E_inf: s<=varpi", w, sp)
    rec("E_inf radius", F(1, 5), (1 - F(1, 40)) / 4)
    rec("E_inf sum", d0 / 20, delta / 5 - 4 * e6)
print("all inequalities hold for 20000 random parameter sets (exact rational arithmetic)")
for a, b in sorted(margins.items(), key=lambda t: t[1]):
    print("%-45s smallest relative margin %.3g" % (a, float(b)))
