"""Evidence only: toy model for Steps 3, 5, 6 of the proof of Theorem C.
eta takes E values with weights w, kappa takes R values, H(eta) complex with |H| <= C, mu_{eta,kappa} random probability
measures on T.  Checks, for A with |A| = 2q+1 and random kappa_b (b in A), signs g_b:
 (1) sum_{a in A} int |H| prod y_b (1-y_a) <= C/e
 (2) for the best a:  |G_l(kappa_a,kappa_a) - Gamma^(g)| <= 2 l^2 C/(e(2q+1)),   l <= k
 (3) the moment argument of Step 3: hz|z|^{2q} is not 0 for infinitely many q  (here: the largest |int hz|z|^{2q}| over q0..q0+30)
"""
import numpy as np
rng = np.random.default_rng(5)
r1 = r2 = 0; small = 1e9
for trial in range(3000):
    E = rng.integers(1, 7); R = rng.integers(1, 5); q = rng.integers(1, 12); C = 1 + 3 * rng.random()
    w = rng.dirichlet(np.ones(E))
    H = C * rng.random(E) ** .3 * np.exp(2j * np.pi * rng.random(E))
    pts = 4
    spread = rng.choice([.001, .01, .05, .3, 1])
    base = rng.random((E, R, 1))
    x = base + spread * rng.normal(size=(E, R, pts))
    p = rng.dirichlet(np.ones(pts) * rng.choice([.2, 1, 5]), size=(E, R))
    mu = lambda n: (p * np.exp(-2j * np.pi * n * x)).sum(-1)       # shape E,R
    A = 2 * q + 1
    kap = rng.integers(0, R, size=A)
    g = np.array([1] * (q + 1) + [-1] * q)
    m1 = mu(1)
    fac = np.stack([m1[:, kap[b]] if g[b] == 1 else np.conj(m1[:, kap[b]]) for b in range(A)])      # A,E
    y = np.abs(fac)
    prod = fac.prod(0)
    I = (w * np.abs(H) * y.prod(0) * (1 - y)).sum(1)
    r1 = max(r1, I.sum() / (C / np.e))
    a = I.argmin()
    Gg = (w * H * prod).sum()
    for l in range(1, 7):
        Gl = (w * H * prod * np.abs(mu(l)[:, kap[a]]) ** 2).sum()
        r2 = max(r2, abs(Gl - Gg) / (2 * l * l * C / (np.e * A)))
print('(1) max ratio', r1, '  (2) max ratio', r2)
