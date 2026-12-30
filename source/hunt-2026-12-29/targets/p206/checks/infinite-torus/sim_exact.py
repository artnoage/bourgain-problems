"""Algebra test with exactly resonant clusters: phases with cot or tan in a lattice h Z.
Checks that the defect after one full step is O(delta^{3/2}) (so the only first order errors are detuning errors)."""
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, csr_matrix
rng = np.random.default_rng(1)
m = 10; N = 2**m; c3 = 0.3; C1 = 4.0
grid = np.linspace(-np.pi, np.pi, 200001)
cdf = (grid + np.pi) / (2 * np.pi) + 2 * c3 * np.sin(3 * grid) / 3 / (2 * np.pi)
v = np.interp(rng.random(N), cdf, grid)
h = 0.05
Psi = np.empty(N)
for i, p in enumerate(v):
    s, c = np.sin(p), np.cos(p)
    if abs(s) > abs(c):
        q = np.arctan2(1.0, h * np.round(c / s / h))      # cot = lattice
    else:
        q = np.arctan2(h * np.round(s / c / h), 1.0)      # tan = lattice
    # keep the half plane of p
    if np.cos(q - p) < 0: q += np.pi
    Psi[i] = q
u = np.exp(1j * Psi)
g = 1 + 0.1 * rng.uniform(-1, 1, N)
# enforce natural constraint
s2 = np.sin(2 * Psi)
g -= s2 * np.mean(g * s2) / np.mean(s2 * s2)
print("target range", g.min(), g.max(), "constraint", np.mean(g * s2))
cot = np.cos(Psi) / np.where(np.sin(Psi) == 0, 1e-300, np.sin(Psi)); tan = np.sin(Psi) / np.where(np.abs(np.cos(Psi)) < 1e-12, 1e-300, np.cos(Psi))
cl = []
P = np.mod(Psi + 1e-9, np.pi)
for a in range(N):
    d = np.abs(np.sin(Psi[a] + Psi))
    for b in np.where(d < 1e-9)[0]:
        if b > a: cl.append(((a, b), 'cot' if abs(np.sin(Psi[a])) > .7 else 'tan'))
npairs = len(cl); cnt = 0
while cnt < 8 * N:
    a1, a2, a3 = (rng.integers(0, N, 400000) for _ in range(3)); a4 = a1 ^ a2 ^ a3
    ok = (a1 != a2) & (a1 != a3) & (a2 != a3)
    for typ, T in (('cot', cot), ('tan', tan)):
        X = np.stack([T[a1], T[a2], T[a3], T[a4]])
        sel = np.where(ok & (np.abs(X.sum(0)) < 1e-9) & (np.abs(X).max(0) < 3))[0]
        for k in sel: cl.append(((int(a1[k]), int(a2[k]), int(a3[k]), int(a4[k])), typ)); cnt += 1
print("pairs", npairs, "4-clusters", cnt)
rows, cols, vals = [], [], []
for j, (S, typ) in enumerate(cl):
    for a in S:
        rows.append(a); cols.append(j); vals.append(1 / np.sin(Psi[a])**2 if typ == 'cot' else 1 / np.cos(Psi[a])**2)
A = coo_matrix((vals, (rows, cols)), shape=(N, len(cl))).tocsr()
one = csr_matrix(np.ones((N, 1))); nv = len(cl)
G = vstack([hstack([A, -one]), hstack([-A, -one])]).tocsr()
c = np.zeros(nv + 1); c[-1] = 1
res = linprog(c, A_ub=G, b_ub=np.concatenate([g, -g]), bounds=[(0, None)] * (nv + 1), method='highs')
lam = res.x[:-1]; use = np.where(lam > 1e-10)[0]
print("LP", res.status, "sup error", res.x[-1], "active", len(use))
site_w0 = [[] for _ in range(N)]
par = []
for jj, j in enumerate(use):
    S = np.array(cl[j][0]); best = (-1, 0)
    for tr in range(300):
        s = int(rng.integers(1, N)); val = np.min(np.abs(np.sin(Psi[S] + Psi[S ^ s])))
        if val > best[0]: best = (val, s)
        if val > .4: break
    par.append(best[1])
for delta in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8):
    e = 2 * C1 * delta * g
    f3 = np.sqrt(1 - e) * u
    waves = []
    for j in use:
        S, typ = cl[j]; k = len(S); S = np.array(S); r0 = np.sqrt(lam[j] * C1 * delta)
        if typ == 'cot':
            chi = np.array([1, -1.]) if k == 2 else np.array([1, 1, -1, -1.])
            Aa = 1j * u[S] * chi / np.sin(Psi[S]) * r0; SA = -Aa + 2 * chi * np.mean(chi * Aa)
        else:
            Aa = u[S] / np.cos(Psi[S]) * r0; SA = Aa - 2 * np.mean(Aa)
        waves.append((S, Aa, np.conj(SA)))
    site_w = [[] for _ in range(N)]
    for j, (S, Aa, As) in enumerate(waves):
        for q, a in enumerate(S): site_w[a].append((j, Aa[q], As[q]))
    harm = {}
    def add(key, a, val):
        d = harm.setdefault(key, {}); d[a] = d.get(a, 0) + val
    for a in range(N):
        L = site_w[a]
        for x in range(len(L)):
            j, A1, B1 = L[x]; add((j, j, 1), a, A1 * np.conj(B1))
            for y in range(x):
                k, A2, B2 = L[y]
                (jj, X1, Y1), (kk, X2, Y2) = sorted([(j, A1, B1), (k, A2, B2)], key=lambda z: -z[0])
                add((jj, kk, -1), a, X1 * np.conj(X2) + np.conj(Y1) * Y2)
                add((jj, kk, 1), a, X1 * np.conj(Y2) + np.conj(Y1) * X2)
    corr = []
    for (j, k, sg), R in harm.items():
        s = par[j]; D = {}
        for a, Ra in list(R.items()):
            ap = a ^ s
            M2 = np.array([[np.conj(f3[a]), -f3[a]], [-f3[ap], np.conj(f3[ap])]])
            sol = np.linalg.solve(M2, -np.array([Ra, R.get(ap, 0)])); D[a], D[ap] = sol
        corr.append((j, k, sg, D, s))
    w1 = w2 = 0
    for trial in range(20):
        tb = rng.random(len(waves)); B = np.zeros(N, complex); C = np.zeros(N, complex)
        for (S, Aa, As), t in zip(waves, tb):
            z = np.exp(2j * np.pi * t); B[S] += Aa * z + As * np.conj(z)
        for j, k, sg, D, s in corr:
            z = np.exp(2j * np.pi * (tb[j] + sg * tb[k]))
            for a, d in D.items(): C[a] += d * z + np.conj(-D[a ^ s]) * np.conj(z)
        w1 = max(w1, np.max(np.abs(np.abs(f3 + B)**2 - 1))); w2 = max(w2, np.max(np.abs(np.abs(f3 + B + C)**2 - 1)))
    print("delta %.0e: defect/delta without harmonics corr. %.3f, full step %.4f ; ratio to sqrt(delta): %.1f" % (delta, w1 / delta, w2 / delta, w2 / delta**1.5), " mean f3 vs f:", np.mean(f3).real, np.mean(f3 + B + C).real)
