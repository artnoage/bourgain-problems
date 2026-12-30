"""Step A of the second proof of the two-variable lemma on random and near-extremal environments."""
import glob
import numpy as np
from t3_twovar import make_S, complete, xi_vec, reduced
rng = np.random.default_rng(5)
mx = {'d (if E1 not empty) < 6': 0, '|E1|/(2.2 (eps/eps_b) d) <= 1': 0, 'int_E1 n / ((eps/eps_b) int n)': 0, '1/|(|t1-z1|/d) range on J*| in [0.66,1.35]: max': 0, 'min': 9}
cases = 0


def run(S, eps, eb, t2):
    global cases
    B0, c, b, a, v0 = reduced(S)
    B22 = t2 + B0[1, 1]
    B12 = B0[0, 1]
    V1 = v0 + b[0, 1] ** 2 / B22
    if abs(V1) < eb or abs(B22) < 1e-13:
        return
    z1 = -B0[0, 0] + B12 ** 2 / B22
    beta = b[0, 0] - b[0, 1] * B12 / B22
    z0 = z1 - beta ** 2 / V1
    d = abs(z1 - z0)
    if d < 1e-12 or abs(z0.real) > 1 + d:
        return
    # window around z0 of the right size and global grid
    loc = np.clip(z0.real + np.linspace(-1.5, 1.5, 6001) * (eps / eb) * 2 * d, -1, 1)
    n_ = lambda t1: sum(abs(a[u] + (b[u, 0] * (B22 * c[0] - B12 * c[1]) + b[u, 1] * ((t1 + B0[0, 0]) * c[1] - B12 * c[0])) / ((t1 + B0[0, 0]) * B22 - B12 ** 2)) ** 2 for u in range(4))
    V = V1 * (loc - z0) / (loc - z1)
    G11 = 1 / (loc - z1)
    E1 = (abs(V) < eps) & (abs(G11) >= 0.2)
    if not E1.any():
        return
    cases += 1
    st = np.gradient(loc)
    meas = np.sum(st[E1])
    I1 = np.sum(n_(loc)[E1] * st[E1])
    # exact global integral by a graded grid around Re z1
    gr = np.unique(np.clip(np.concatenate([np.linspace(-1, 1, 4001), z1.real + abs(z1.imag) * np.sinh(np.linspace(-14, 14, 4001)), z1.real + d * np.sinh(np.linspace(-10, 10, 4001))]), -1, 1))
    f = n_(gr)
    I = np.sum((f[1:] + f[:-1]) / 2 * np.diff(gr))
    te = loc[E1][0]
    J = np.clip(te + np.linspace(-d / 4, d / 4, 101), -1, 1)
    q = abs(J - z1) / d
    mx['d (if E1 not empty) < 6'] = max(mx['d (if E1 not empty) < 6'], d)
    mx['|E1|/(2.2 (eps/eps_b) d) <= 1'] = max(mx['|E1|/(2.2 (eps/eps_b) d) <= 1'], meas / (2.2 * eps / eb * d))
    mx['int_E1 n / ((eps/eps_b) int n)'] = max(mx['int_E1 n / ((eps/eps_b) int n)'], I1 / (eps / eb * I))
    mx['1/|(|t1-z1|/d) range on J*| in [0.66,1.35]: max'] = max(mx['1/|(|t1-z1|/d) range on J*| in [0.66,1.35]: max'], q.max())
    mx['min'] = min(mx['min'], q.min())


files = glob.glob('hom_*.npy') + glob.glob('branch_*.npy')
for f in files:
    S = np.load(f)
    for eps in (1e-2, 1e-3, 1e-4):
        for t2 in rng.uniform(-1, 1, 60):
            run(S, eps, max(11 * eps, eps ** .5), t2)
for _ in range(6000):
    M = 6 + rng.integers(1, 4)
    S = make_S(complete(xi_vec(M, rng.uniform(-1, 1)), rng))
    for eps in (1e-2, 1e-4):
        run(S, eps, max(11 * eps, eps ** .5), rng.uniform(-1, 1))
print(cases, 'lines with a non-empty resonant set;', len(files), 'near-extremal matrices')
for k, v in mx.items():
    print(f'{k:55s} {v:.4f}')
