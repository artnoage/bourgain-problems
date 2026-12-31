"""
Numerical test of Lemma 10 of [V] ("windows against the clock")   (evidence only, not proof)

Q = |G|^2/alpha, Z = 2 alpha |D(G/alpha)|^2 with G = h_s', h random 1-Lipschitz with values in R^nu, whose slope changes on every scale
(Section 8.1 of [V] gives these Q, Z; Lemma 10 needs only their equation).  B = Qbar - Q solves d_n B = A_N B + Z, B(n_1) = 0, N = 24,
Delta = (Z + N B)/2.   For all starting points (y, n_*+1) at once:
    LHS = sum_{j>=1} int w Win(<Z>_1 + <Delta>_1)(n_*+j),   w = law of Y started at y at the time n_*+1, killed at the rate kappa Delta.
Printed: kappa * LHS (maximum over y and over n_* = r0 mod 1).

usage: test_lemma10.py K q masses one|alt eps nu seed
"""
import sys, time
import numpy as np
from numba import njit

nu = int(sys.argv[6]); seed = int(sys.argv[7])
sys.argv[6] = '0'
import test_part2 as P
from fd import tri_periodic, step_alpha, deriv
T = P.T; R = P.R; dn = R.dn; m = P.m; NL = P.NL; G_ = P.G_
rng = np.random.default_rng(seed)
N = 24.0
t0 = time.time()


@njit
def step_B(y, Lnew, Bo, Boo, Z, N, dn, first):
    n = y.size
    lo = np.zeros(n); di = np.zeros(n); up = np.zeros(n); rhs = np.empty(n)
    c0 = (1.0 if first else 1.5) / dn
    for i in range(n):
        ip = i + 1 if i < n - 1 else 0
        im = i - 1 if i > 0 else n - 1
        hp = y[ip] - y[i] + (1.0 if i == n - 1 else 0.0)
        hm = y[i] - y[im] + (1.0 if i == 0 else 0.0)
        vol = 0.5 * (hp + hm)
        Lp = 0.5 * (Lnew[i] + Lnew[ip]); Lm = 0.5 * (Lnew[i] + Lnew[im])
        dp = (Lnew[ip] - Lnew[i]) / hp; dm = (Lnew[i] - Lnew[im]) / hm
        up[i] = -(Lp / hp - dp) / vol
        lo[i] = -(Lm / hm + dm) / vol
        di[i] = c0 + N + (Lp / hp + dp + Lm / hm - dm) / vol
        rhs[i] = ((Bo[i] / dn) if first else (4 * Bo[i] - Boo[i]) / (2 * dn)) + Z[i]
    return tri_periodic(lo, di, up, rhs)


# slopes of h: constant between neighbouring clusters, random unit vectors (nu = 1: alternating signs), random inside the bumps
y0 = R.y0
order = np.sort(T.c)
gap = np.searchsorted(order, y0)
vec = rng.normal(size=(order.size + 1, nu)); vec /= np.linalg.norm(vec, axis=1)[:, None]
if nu == 1:
    vec = ((-1.0) ** np.arange(order.size + 1))[:, None]
hp = vec[gap].copy()
for ci, bi in zip(T.c, T.b):
    inside = np.abs(y0 - ci) < 3 * bi
    w = rng.normal(size=nu); w /= np.linalg.norm(w)
    hp[inside] = np.sign(np.sin((y0[inside] - ci) / bi * 2.0 + rng.uniform(0, 6)))[:, None] * w
# periodic: remove the mean on the piece outside of all clusters
wt = 0.5 * (np.roll(np.append(np.diff(y0), y0[0] + 1 - y0[-1]), 1) + np.append(np.diff(y0), y0[0] + 1 - y0[-1]))
outer = (gap == 0) | (gap == order.size)
inner = ~outer
mean = (wt[inner, None] * hp[inner]).sum(0) / wt[outer].sum()
if np.linalg.norm(mean) > 1: raise SystemExit('mean too large')
hp[outer] = -mean

G = [None] * NL
g0 = hp.copy(); goo = g0
G[0] = g0
cur = g0
for j in range(1, NL):
    y = G_(j)[0]
    if R.idx[j].size != cur.shape[0]:
        pos = np.searchsorted(R.idx[j - 1], R.idx[j]); cur = cur[pos]; goo = goo[pos]
    new = np.stack([step_alpha(y, R.Lam[j], cur[:, q], goo[:, q], dn, j == 1) for q in range(nu)], 1)
    goo, cur = cur, new
    G[j] = new
Q = [np.sum(G[j] ** 2, 1) / R.al[j] for j in range(NL)]
Z = []
for j in range(NL):
    y, l = G_(j)[0], G_(j)[1]
    Z.append(2 * R.al[j] * sum((l * deriv(y, G[j][:, q] / R.al[j])[0]) ** 2 for q in range(nu)))
jlow = P.jlow
print(f'  nu={nu}: max |G|/alpha = {max(np.sqrt(Q[j] / R.al[j]).max() for j in range(jlow, NL)):.4f}, max Z = {max(Z[j][P.good(j)].max() for j in range(jlow, NL)):.3f}  [{time.time() - t0:.0f}s]')
# check of the equation  d_n Q = D^2 Q - 3/2 a D Q - 2 k Q - Z  (centred in time)
j1 = jlow + 3 * m
B = [None] * NL
Bo = np.zeros(G_(jlow)[0].size); Boo = Bo; B[jlow] = Bo
for j in range(jlow + 1, NL):
    y = G_(j)[0]
    if R.idx[j].size != Bo.size:
        pos = np.searchsorted(R.idx[j - 1], R.idx[j]); Bo = Bo[pos]; Boo = Boo[pos]
    Bn = step_B(y, R.Lam[j], Bo, Boo, Z[j], N, dn, j == jlow + 1)
    Boo, Bo = Bo, Bn
    B[j] = Bn
Dl = {j: 0.5 * (Z[j] + N * np.maximum(B[j], 0)) for j in range(jlow, NL)}
print(f'  max Delta = {max(Dl[j][P.good(j)].max() for j in Dl):.3f}, min B = {min(B[j].min() for j in Dl):.1e}')
r0 = int(rng.integers(m))
lev = [j for j in range(j1, NL - m) if j % m == r0]
cellZD = {j: P.cell({jj: Z[jj] + Dl[jj] for jj in range(j, j + m + 1)}, j, 1.0) for j in lev}
Lsc = 1.5 * np.log(1 / T.q)
for R0 in (2.0, 4.0):
    imp = {j: P.conv(G_(j)[4], G_(j)[5], cellZD[j], R0, 1) for j in lev}
    for kap in (1.0, 0.3, 0.1, 0.03, 0.01):
        pre = {}; post = {}
        P.solve(None, None, lambda j: kap * Dl[j], NL - 1, lev[0], imp, pre, post)
        mx = np.array([(R.n[j], (post[j] * P.good(j)).max()) for j in lev])
        prof = [mx[np.argmin(np.abs(mx[:, 0] - (R.n[-1] - q * Lsc))), 1] for q in range(1, int((R.n[-1] - mx[0, 0]) / Lsc) + 1)]
        i = int(np.argmax(mx[:, 1]))
        print(f'  R_0={R0:g} kappa={kap:<5g} max kappa*LHS = {kap * mx[i, 1]:7.3f}  (LHS = {mx[i, 1]:8.2f} at n_*+1 = {mx[i, 0]:.1f}); LHS after 1,2,.. scales: ' + ' '.join(f'{v:.2f}' for v in prof))
        sys.stdout.flush()
print(f'  [{time.time() - t0:.0f}s]')
