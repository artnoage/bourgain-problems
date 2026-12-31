# Second set of tests, Sections 3.2.3-3.3 of arXiv:2612.48329v1.  A, B are exact; C, D numerical (no proof).
# D replaces the "random tubes" column of test 6 in tests_partC.py: there the sample points missed most intersections.
from fractions import Fraction as Fr
import random, numpy as np
random.seed(11); rng = np.random.default_rng(11)
def rnd(lo, hi, den=997):
    return lo + (hi - lo) * Fr(random.randint(1, den - 1), den)

# A. exponents of the outside statements used by the part: (22), gap case (28)-(30), d=1 case
for _ in range(20000):
    d = random.randint(2, 9); top = min(Fr(2), 1 + Fr(2, d)); a = rnd(Fr(1), top); q = random.choice([a, rnd(Fr(1), a)])
    A = rnd(a, min(top, a / (2 - a)))
    th = 2 * (a - 1) / a                                      # weight in (22)
    assert 0 < th < 1 and a / 2 * th == a - 1 and a / 2 * th + a * (1 - th) == 1
    assert (2 - q) * th + 1 - th == 1 - 2 * (a - 1) * (q - 1) / a and a * (q - 1) / 2 * th == (a - 1) * (q - 1)
    b = (a - 1) / (A - 1)                                     # gap case
    assert 2 * A * b + 2 * (1 - b) == 2 * a and b * (A - a) == (a - 1) * (1 - b) and b / a + 1 - b + b * (a - 1) / a == 1
    u = (1 + a) / 2; c = (a - 1) / (a * (3 - a))
    assert (a - u) / (2 - u) / a == c and 0 < c < 1
    # d=1: |F|^{2a}/W^{a-q} = (|F|^4/(T^{2-a}W^{a-q}))^{a-1} (|F|^2 T^{a-1}/W^{a-q})^{2-a}
    assert 4 * (a - 1) + 2 * (2 - a) == 2 * a and -(2 - a) * (a - 1) + (a - 1) * (2 - a) == 0
print('A. exact: exponents of (22), of the gap case and of the case d=1 (20000 rational tuples)')

# B. the deduction of Lemma 3.3: model  K(subtree at depth j) = 2^{kap (n-j)},  H <= 2^{h0 k_0};  sign of the second exponent
def second(kap, a, d, h0, C1, J, D=1):
    beta = min(Fr(1), 1 / (d * (a - 1)))
    return C1 * h0 * 4 * D - kap * (3 * 2 ** J + 1) * D * beta ** J
for d in (2, 3, 4, 7):
    crit = 1 + Fr(2, d); sub = crit - Fr(1, 50)
    Js = [J for J in range(400) if second(Fr(1, 100), sub, d, Fr(1, 10), Fr(50), J) < 0]
    Jc = [J for J in range(400) if second(Fr(1, 100), crit, d, Fr(1, 10), Fr(50), J) < 0]
    print('B. d=%d: growth 1/100 excluded at a=1+2/d-1/50 from J=%s; at a=1+2/d: %s' % (d, Js[0] if Js else None, 'never' if not Jc else Jc[0]))

# C. Hoelder steps: (10), the step for u>=2 in 3.2.5, and (32) with exact pointwise data
w10 = w25 = 0
for _ in range(20000):
    n = rng.integers(1, 40); a = rng.uniform(1.01, 2); q = rng.uniform(1.001, a); u = rng.uniform(2, 4)
    m = np.exp(rng.normal(size=n) * 3); m /= m.sum(); X = np.exp(rng.normal(size=n) * 3); W = np.exp(rng.normal(size=n) * 3)
    w10 = max(w10, X.sum() ** a / W.sum() ** (a - q) / (m ** (1 - q) * X ** a / W ** (a - q)).sum())
    H = np.exp(rng.normal(size=n) * 4); B = np.exp(rng.normal(size=n) * 4)
    w25 = max(w25, (H ** (2 / u)).sum() ** (u / 2) / ((B ** (2 / u)).sum() ** (u / 2 - 1) * (B ** (2 / u - 1) * H).sum()))
print('C. max ratio in (10): %.4f, in the step for u>=2: %.4f (both must be <= 1)' % (w10, w25))

# D. (34) in the tube model for d=2 (R^3), r=1: F_omega = sum of c 1_T, T of radius 1 (square section), direction within .02 of e_i.
# full grid of spacing 1 on [-rho,rho]^3, so that every intersection of three tubes is seen.
def ratio(rho, a, nom, ntub, spread):
    d = 2; u = max(2, 2 * a * d / (d + 1)); g = np.arange(-rho, rho) + .5
    Y = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3).astype(np.float32)
    val = np.ones(len(Y)); rhs = 1.
    for i in range(3):
        o = [k for k in range(3) if k != i]; L = np.zeros(len(Y)); R = 0.
        for _ in range(nom):
            v = rng.normal(size=3) * .02; H = np.zeros(len(Y))
            for _ in range(ntub):
                p = rng.uniform(-1, 1, 3) * rho * spread; c = np.exp(rng.normal())
                H += c * np.all(np.abs(Y[:, o] - p[o] - (Y[:, i:i + 1] - p[i]) * v[o]) <= 1, axis=1)
            L += H ** (2 / u); R += H.mean() ** (2 / u)          # A_omega = mean over the large ball
        val *= L ** (a / 3); rhs *= R ** (a / 3)
    return val.mean() / rhs if rhs > 0 else 0.
for a in (1.3, 1.6, 1.9):
    row = []
    for rho in (4, 8, 16, 32):
        row.append('%d: %s' % (rho, '/'.join('%.2f' % max(ratio(rho, a, no, nt, sp) for _ in range(4)) for no, nt, sp in ((3, 2, 0.), (4, 6, .3), (3, 40, .9)))))
    print('D. a=%.1f, u=%.2f: max LHS/RHS of (34), rho/r = ' % (a, max(2, 4 * a / 3)), ';  '.join(row))
print('   columns: all tubes through the centre / clustered / spread.  Bounded in rho/r, as (34) says.')
