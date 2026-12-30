"""Check of Section 3.1 and 3.3 of NOTE-LATTICE-WITHOUT-PARAMETERS.md: (3.1), (3.2), (3.3), (3.7), (3.8) and the exponents in (3.18).
All quantities are kept as natural logarithms (mpmath, 60 digits), so that the huge/small numbers are harmless."""
import random
from mpmath import mp, mpf, log, exp, ceil, floor
mp.dps = 60
random.seed(12345)
L2 = log(mpf(2))

def lse(xs):
    m = max(xs)
    return m + log(sum(exp(x - m) for x in xs))

def run(r, kap, vs, N, wild, eps_exp):
    """eps = 10^-eps_exp. Intervals with wild variation; then the amplitude is lowered until (1.3) holds."""
    J = list(range(-N, N + 1))
    M = mpf(2) / (r - 1 - vs) / (mpf(1) / 2 - kap) * mpf('1.2')
    lbase = {}
    ratio = {}
    for j in J:
        w = max(1, abs(j))
        lbase[j] = -M * log(mpf(w)) + mpf(random.uniform(-wild, wild))
        ratio[j] = mpf(10) ** (-random.uniform(0, wild / 2)) if random.random() < 0.5 else mpf(1)
    leps = -mpf(eps_exp) * log(mpf(10))
    lA = mpf(0)
    for it in range(400):
        lxm = {j: lbase[j] + lA for j in J}
        lD = {j: lxm[j] + log(ratio[j]) for j in J}
        lxp = {j: lxm[j] + log(1 + ratio[j]) for j in J}
        lov = {j: max(-abs(i - j) * L2 + lxp[i] for i in J) for j in J}
        lun = {j: min(abs(i - j) * L2 + lD[i] for i in J) for j in J}
        lS = lse([(mpf(1) / 2 - kap) * ((r + 1) * lov[j] - (2 + vs) * lun[j]) for j in J])
        if lS <= leps:
            break
        lA -= (lS - leps) / ((r - 1 - vs) * (mpf(1) / 2 - kap)) + mpf('1e-30')
    assert lS <= leps + mpf('1e-40')
    tol = mpf('1e-40')
    le = {j: (r + 1) * lov[j] - 2 * lun[j] for j in J}
    lmu = {j: (1 - kap) / 2 * le[j] for j in J}
    lnu = {j: lmu[j] + lun[j] for j in J}
    lI = {j: kap / 4 * le[j] + lnu[j] for j in J}
    # (3.1)
    for j in J:
        assert lun[j] <= lD[j] + tol and lD[j] <= lxm[j] + tol and lxm[j] < lxp[j] and lxp[j] <= lov[j] + tol and lov[j] <= tol
        assert le[j] <= 2 * leps + tol
        assert le[j] <= vs * lun[j] + tol
    assert lse([(mpf(1) / 2 - kap) * le[j] for j in J]) <= leps + tol
    assert lse([lmu[j] for j in J]) <= leps + tol
    # (3.2) with G = 2^(r+3)
    lG = (r + 3) * L2
    worst = mpf(0)
    for h in (lov, lun, le, lmu, lnu, lI):
        for i in J:
            for j in J:
                assert h[i] - h[j] <= abs(i - j) * lG + tol
    # (3.3)
    for j in J:
        a = (r + 1) * lov[j]
        assert abs(a - (le[j] + 2 * lun[j])) < tol and abs(a - (kap * le[j] + 2 * lnu[j])) < tol
        assert abs(a - (3 * kap / 4 * le[j] + lnu[j] + lI[j])) < tol
    # (3.6), L, beta_1, n_j, tau_j
    K = int(ceil((2 / vs + 12) * 40 / kap)) - 1
    while (K + 1) * kap / 40 < 2 / vs + 12:
        K += 1
    assert (K) * kap / 40 < 2 / vs + 12
    R, D = 1, int(2 * r + 2)
    L = K * max(2 * R, D)
    s = mpf(1) / 10
    # beta_1: L beta1 <= 1, L beta1^s e^{2s} <= 1/2
    lb1 = min(-log(mpf(2)), -log(mpf(L)), (-log(2 * mpf(L)) - 2 * s) / s)
    bstar = 3
    m0 = int(floor(kap / 10 * (-leps) / L2))
    ltau, lg = {}, {}
    for j in J:
        lbj = log(mpf(random.uniform(1, bstar)))
        # smallest positive integer n with |b|Delta/(2n) <= beta1 nu
        x = exp(lbj + lD[j] - L2 - lb1 - lnu[j])
        n = max(1, int(ceil(x)))
        ltau[j] = lbj + lD[j] - L2 - log(mpf(n))
        assert -L2 + lb1 + lnu[j] <= ltau[j] + mpf('1e-25') and ltau[j] <= lb1 + lnu[j] + mpf('1e-25')       # (3.7)
        lg[j] = -m0 * L2 - ltau[j]
        assert lg[j] >= 0                                                                                    # (3.8), first
        assert lg[j] <= (kap / 10) * leps + L2 + L2 - lb1 - lnu[j] + tol                                     # (3.8), second, C = 4/beta1
        assert ltau[j] <= -m0 * L2
    for i in J:
        for j in J:
            assert lg[i] - lg[j] <= L2 + abs(i - j) * lG + mpf('1e-25')                                      # (3.8), third
    # exponents of (3.18)
    for j in J:
        assert -2 * lnu[j] + (K + 1) * kap / 40 * le[j] <= 11 * le[j] + tol
    return K, L, m0, float(lb1 / log(mpf(10))), float(max(lxp.values()) / log(mpf(10)))

cnt = 0
for r in (mpf(3) / 2, mpf(2), mpf(5) / 2, mpf(3), mpf(5)):
    for kap in (mpf(1) / 4, mpf(1) / 10, mpf(1) / 100):
        for frac in (mpf(1) / 10, mpf(1) / 2, mpf(9) / 10):
            vs = frac * (r - 1)
            for wild in (0, 3, 25):
                out = run(r, kap, vs, 12, wild, random.choice([1, 3, 10, 40]))
                cnt += 1
    print("r =", r, "ok; last (K, L, m0, log10 beta1, log10 max xi+) =", out)
print("cases:", cnt, "all assertions true")
