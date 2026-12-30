#!/usr/bin/env python3
"""Second derivation of Lemma 15.1 (dual form), made constructive and tested.
Claim: every u in V_2 is u = sum_k c_k k (k in K_per) with |c| <= C (m+1)^2 |u|.
Steps: (1) switch modes with S^0_m; (2) pattern pairings with L^1,L^2,L^3,S^1-S^0, the rest vanishes since u _|_ V_1;
(3) transport of the moments (1_odd,n_j,n_j^2) from cell j to cell j+1 by vectors g_j of the window j that are
orthogonal to the 15 functions of (C3); (4) the rest is orthogonal to the 15 functions cell by cell -> (C3).
Uses only (C1)-(C6).  Floating point test for random u and for the worst u (lowest eigenvector)."""
import io, contextlib, sys
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import my_check_C as C
from my_check_lemma151 import active, modes_E, v_vec, canon

rng = np.random.default_rng(0)
modes2 = [n for n in range(88) if C.cls(n)[0] in 'rw']
pos2 = {n: i for i, n in enumerate(modes2)}
K0M = np.zeros((len(C.K0), 84))
for i, k in enumerate(C.K0):
    for n, x in k.items(): K0M[i, pos2[n]] = x
K0pinv = np.linalg.pinv(K0M.T, rcond=1e-9)          # coefficients of a window vector in terms of K0 (min norm)
print("norm of the window inverse (C3): %.3f" % np.linalg.norm(K0pinv, 2))
modes1 = [n for n in range(44) if C.cls(n)[0] in 'rw']
nine = np.array([[1. if C.cls(n)[0] == 'r' else 0. for n in modes1], [1. if C.cls(n)[0] == 'w' else 0. for n in modes1],
                 [n % 2 for n in modes1], [n for n in modes1], [n * n for n in modes1]] +
                [[p.get(n, 0) for n in modes1] for p in C.PATS.values()], float)
f_dual = np.linalg.pinv(nine, rcond=1e-12)           # columns: vectors with pairings = unit vectors
fodd, f1, f2 = f_dual[:, 2], f_dual[:, 3], f_dual[:, 4]

def run(m, us):
    E = modes_E(m); pos = {n: i for i, n in enumerate(E)}; nE = len(E)
    per, named, tent, bad = active(m)
    keys = {kt: i for i, kt in enumerate(per)}
    KM = np.zeros((len(per), nE))
    for kt, i in keys.items():
        for n, x in per[kt].items(): KM[i, pos[n]] = x
    def vec(k):
        v = np.zeros(nE)
        for n, x in k.items(): v[pos[n]] = x
        return v
    cell = [[pos[44 * j + r] for r in modes1] for j in range(m + 1)]
    pat = {q: [vec(C.shift(C.PATS[q], j)) for j in range(m + 1)] for q in C.PATS}
    # projector onto V_2
    B = [vec({n: 1 for n in E if C.cls(n) == (t, j)}) for j in range(m + 1) for t in 'rw'] + [vec({n: 1 for n in E if C.cls(n)[0] == 's'})]
    B += [vec({n: n % 2 for n in E}), vec({n: n / 44. for n in E}), vec({n: n * n / 44. ** 2 for n in E})]
    B += [vec({n: float(x) for n, x in v_vec(m, 1, [0] * (m + 1)).items()})] + [vec({n: float(x) for n, x in v_vec(m, 0, [1 if i == j else 0 for i in range(m + 1)]).items()}) for j in range(m + 1)]
    Qb, _ = np.linalg.qr(np.array(B).T)
    G = KM.T @ KM
    w, U = np.linalg.eigh(G)
    worst = U[:, 3 * m + 8]
    tests = [worst] + [rng.normal(size=nE) for _ in range(us)]
    res = []
    for u0 in tests:
        u0 = u0 - Qb @ (Qb.T @ u0); u0 = u0 - Qb @ (Qb.T @ u0); u0 /= np.linalg.norm(u0)
        u = u0.copy(); c = np.zeros(len(per))
        def sub(coef, k):
            nonlocal u
            kt = canon(k); sg = 1. if tuple(sorted(k.items())) == kt else -1.
            # per stores a representative; use its own sign
            rep = per[kt]; s = 1. if tuple(sorted(rep.items())) == tuple(sorted(k.items())) else -1.
            c[keys[kt]] += coef * s
            u = u - coef * vec(k)
        S0m, S1m = C.shift(C.S0v, m), C.shift(C.S1v, m)
        sub(u[pos[44 * m + 33]], S0m)                                   # step 1
        for j in range(m + 1): sub(u @ pat['beta'][j], C.shift(C.L1v, j))   # step 2
        for j in range(1, m + 1): sub(u @ pat['alpha'][j], C.shift(C.L2v, j - 1))
        t = 0.
        Z = [u @ pat['zeta'][j] for j in range(m + 1)]; tj = [0.] * (m + 2)
        for j in range(m, 0, -1): tj[j] = (tj[j + 1] - Z[j]) / 2
        for j in range(1, m + 1): sub(tj[j], C.shift(C.L3v, j - 1))
        Gm = u @ pat['gamma'][m]
        sub(-Gm, S1m); sub(Gm, S0m)
        left = max(abs(u @ pat[q][j]) for q in pat for j in range(m + 1))   # must vanish by u _|_ V_1
        sw = abs(u[pos[44 * m + 33]]) + abs(u[pos[44 * m + 39]])
        # step 3
        n_loc = np.array(modes1, float); odd = n_loc % 2
        wins = [np.zeros(84) for _ in range(max(m, 1))]
        oh = ph = rh = 0.
        for j in range(m):
            loc = u[cell[j]]
            oh, ph, rh = oh + loc @ odd, ph + loc @ n_loc, rh - 88 * ph + loc @ n_loc ** 2     # rh uses the old ph
            wins[j][:42] += oh * fodd + ph * f1 + rh * f2
            wins[j][42:] += -oh * fodd - ph * f1 + 88 * ph * f2 - rh * f2
        for j in range(m):
            u[cell[j]] -= wins[j][:42]; u[cell[j + 1]] -= wins[j][42:]
        mom = max(np.abs(nine @ u[cell[j]]).max() for j in range(m + 1))
        # step 4
        for j in range(m + 1):
            jj = min(j, m - 1)
            wins[jj][:42] += u[cell[j]] if j == jj else 0
            wins[jj][42:] += u[cell[j]] if j != jj else 0
        for j in range(m):
            coef = K0pinv @ wins[j]
            assert np.abs(K0M.T @ coef - wins[j]).max() < 1e-7 * (1 + np.abs(wins[j]).max())
            for i, k in enumerate(C.K0):
                kk = C.shift(k, j); kt = canon(kk)
                s = 1. if tuple(sorted(per[kt].items())) == tuple(sorted(kk.items())) else -1.
                c[keys[kt]] += coef[i] * s
        err = np.abs(KM.T @ c - u0).max()
        res.append((np.linalg.norm(c), err, left, sw, mom))
    nc = [r[0] for r in res]
    print(f"m={m:2d}: |c| worst u: {nc[0]:.3e}, 1/sqrt(gap)={w[3*m+8]**-0.5:.3e}; max|c| over random u: {max(nc[1:]):.3e}; |c|/(m+1)^2 max={max(nc)/(m+1)**2:.2f};"
          f" reconstruction error {max(r[1] for r in res):.1e}; pattern rest {max(r[2] for r in res):.1e}; switch rest {max(r[3] for r in res):.1e}; moments rest {max(r[4] for r in res):.1e}")

for m in (1, 2, 3, 5, 8, 12, 16, 20):
    run(m, 5)
