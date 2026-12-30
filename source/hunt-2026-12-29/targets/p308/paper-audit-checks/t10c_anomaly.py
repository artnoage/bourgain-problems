"""t10_final.py printed a ratio 1.328 > 1 for inequality (1).  Same random numbers again; the points with ratio > 0.97 are recomputed with 60 digits
from the raw 64x64 matrix (all inputs are exact binary numbers)."""
import numpy as np
import mpmath as mp
mp.mp.dps = 60
src = open('t7_square.py').read().split('ratioC, ratio3 = [], []')[0]
src = src.replace('return E, nu0, k, Xi, a, b, c', 'return E, nu0, k, Xi, a, b, c, v, P')
ns = {}
exec(src, ns)
env, A = ns['env'], ns['A']
x, xp, xpp, x3, y1, y2 = (ns[s] for s in ('x', 'xp', 'xpp', 'x3', 'y1', 'y2'))
rng = np.random.default_rng(10)


def exact(v, E, P, t1, t2):
    M = mp.matrix(64, 64)
    for i in range(64):
        for l in range(64):
            if A[i, l]:
                M[i, l] = mp.mpf(1)
        M[i, i] = mp.mpf(float(v[i])) - mp.mpf(float(E))
    M[y1, y1] += mp.mpf(float(t1))
    M[y2, y2] += mp.mpf(float(t2))
    for p in [x, xp, xpp, x3] + list(P):
        M[int(p), int(p)] -= mp.mpc(0, 1)
    e = mp.matrix(64, 1)
    e[x] = 1
    s = mp.lu_solve(M, e)
    return float(abs(s[y1] + s[y2] - 1) / (2 * mp.sqrt(abs(s[x])))), float(abs(s[x])), complex(s[y1] + s[y2])


bad = []
tot = 0
for trial in range(1500):
    size = 10 ** rng.uniform(2.5, 7)
    E, nu0, k, Xi, a, b, c, v, P = env(size)
    Bst = Xi + np.outer(k, k) / nu0
    q12 = -1 / nu0
    B12 = Bst[0, 1]
    m = 6000
    w = 10 ** rng.uniform(-9, 0, size=(m, 2)) * rng.choice([-1, 1], (m, 2))
    T = np.clip(-np.diag(Xi).real + w, -1, 1)
    t2 = T[: m // 2, 1]
    B22 = t2 + Bst[1, 1]
    z1 = -(Bst[0, 0] - B12 ** 2 / B22)
    b1 = b[0, 0] - b[0, 1] * B12 / B22
    q1 = q12 + b[0, 1] ** 2 / B22
    z0 = z1 - b1 ** 2 / q1
    T[: m // 2, 0] = np.clip(z0.real + 10 ** rng.uniform(-9, -2, m // 2) * rng.choice([-1, 1], m // 2), -1, 1)
    t1, t2 = T.T
    B11, B22 = t1 + Bst[0, 0], t2 + Bst[1, 1]
    det = B11 * B22 - B12 ** 2
    G11, G22, G12 = B22 / det, B11 / det, -B12 / det
    e1, e2 = b[0, 0] * G11 + b[0, 1] * G12, b[0, 0] * G12 + b[0, 1] * G22
    q = q12 + b[0, 0] * e1 + b[0, 1] * e2
    r = abs(e1 + e2 - 1) / (2 * abs(q) ** .5)
    tot += r.size
    for i in np.flatnonzero(r > .97):
        bad.append((float(r[i]), v, E, P, t1[i], t2[i], float(abs(q[i])), float(abs(det[i])), size))
print('points:', tot, ' with double precision ratio > 0.97:', len(bad), ' > 1:', sum(w[0] > 1 for w in bad))
bad.sort(key=lambda w: -w[0])
sel = bad[:25] + bad[25::max(1, len(bad) // 40)]
mx = 0
print('ratio (double)  |q| (double)  |det B|   max potential | ratio (60 digits)  |q| (60 digits)')
for i, w in enumerate(sel):
    ex = exact(*w[1:6])
    mx = max(mx, ex[0])
    if i < 25:
        print(f'{w[0]:10.4f}      {w[6]:.3e}     {w[7]:.2e}   {w[8]:.1e}       | {ex[0]:.6f}          {ex[1]:.3e}')
print('recomputed:', len(sel), ' largest ratio with 60 digits:', mx)
