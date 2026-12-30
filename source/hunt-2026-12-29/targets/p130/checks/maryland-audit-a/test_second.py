"""Second derivation of Lemma 4(b): Cauchy type determinant
 D_eps(beta,phi) = prod_{i,a} cos pi(phi_a+beta_i) * det[1, Lambda_eps(phi_1+beta_i), Lambda_eps(phi_2+beta_i), Lambda_eps(phi_3+beta_i)]_{i=1..4}
 claim: D_0 = +- prod_{i<i'} sin pi(beta_i-beta_i') prod_{a<b} sin pi(phi_a-phi_b);   |D_eps| >= 1/2 of that for small eps;
 minors: |M_a| <= C |sin pi(phi_b-phi_c)|;   consequence: three points with |f| <= eta have min distance <= C rho^-3 eta^(1/2)."""
import mpmath as mp, random, itertools
import numpy as np
from test_lemma23_core import L
mp.mp.dps = 40
pi = mp.pi
random.seed(2)

def D(lam, be, ph):
    M = mp.matrix(4, 4)
    pr = mp.mpf(1)
    for i in range(4):
        M[i, 0] = 1
        for a in range(3):
            M[i, a + 1] = lam(ph[a] + be[i]); pr *= mp.cos(pi * (ph[a] + be[i]))
    return mp.det(M) * pr

def S(be, ph):
    s = mp.mpf(1)
    for i in range(4):
        for j in range(i + 1, 4): s *= mp.sin(pi * (be[i] - be[j]))
    for a in range(3):
        for b in range(a + 1, 3): s *= mp.sin(pi * (ph[a] - ph[b]))
    return s

def minor(lam, be, ph, a):
    idx = [b for b in range(3) if b != a]
    M = mp.matrix(3, 3); pr = mp.mpf(1)
    for r, i in enumerate((1, 2, 3)):
        M[r, 0] = 1
        for c, b in enumerate(idx):
            M[r, c + 1] = lam(ph[b] + be[i]); pr *= mp.cos(pi * (ph[b] + be[i]))
    return mp.det(M) * pr / mp.sin(pi * (ph[idx[0]] - ph[idx[1]]))

def sample(kind):
    be = [mp.mpf(random.random()) for _ in range(4)]; ph = [mp.mpf(random.random()) for _ in range(3)]
    if kind == 1:
        h = mp.mpf(10) ** (-random.randint(1, 6)); be = [be[0] + h * mp.mpf(random.random()) for _ in range(4)]
    if kind == 2:
        h = mp.mpf(10) ** (-random.randint(1, 6)); ph = [ph[0] + h * mp.mpf(random.random()) for _ in range(3)]
    if kind == 3:
        h = mp.mpf(10) ** (-random.randint(1, 6)); be = [be[0] + h * mp.mpf(random.random()) for _ in range(4)]
        ph = [mp.mpf(1) / 2 - be[0] + h * mp.mpf(random.uniform(-1, 1)) for _ in range(3)]
    return be, ph

for d, eps, K in [(1, '0', 8), (1, '0.05', 32), (1, '-0.05', 32), (1, '0.12', 48), (2, '0.05', 20), (2, '-0.1', 28)]:
    l = L(d, eps, K)
    lo, hi, mm = mp.inf, -mp.inf, 0
    for t in range(40 if d == 1 else 16):
        be, ph = sample(t % 4)
        r = D(l.lam, be, ph) / S(be, ph)
        lo, hi = min(lo, r), max(hi, r)
        mm = max([mm] + [abs(minor(l.lam, be, ph, a)) for a in range(3)])
    print(f"d={d} eps={eps}: D_eps/(prod sin prod sin) in [{mp.nstr(lo,10)}, {mp.nstr(hi,10)}];  max |M_a|/|sin| = {mp.nstr(mm,6)}", flush=True)
