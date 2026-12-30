"""As t6b (seed 1, independent phases, coordinate ascent at all sites), but the defect of f^+ is split into
  first order part   L = 2 Re(conj(u) B)                (theory: O(delta Q), needs res = O(delta); here res is limited by the tolerance 1e-4)
  energy mismatch    M = |f3|^2 + sum_j(|A_j|^2+|A_j^#|^2) - 1
  remainder          T = |f^+|^2 - 1 - L - M            (theory: O(C_1 delta Q + Q^3), so O(delta^{3/2}) for a fixed orbit)
and the supremum of |T| and of | |f^+|^2-1 | over independent phases is estimated for several delta."""
import sys, os, numpy as np, time, pickle
from multiprocessing import Pool
sys.argv = ['x', '1']
src = open('t6_onestep_generic.py').read().split("C1 = 2.\n")[0]
exec(src)
C1 = 2.; tol = 1e-4
items, costs = find_items(Psi0, tol)
GRID = np.exp(2j * pi * np.arange(32) / 32)
def local(st, a):
    js = sorted(set([t[0] for t in st.act[a]]) | set(t[0] for t in st.corr[a]) | set(t[1] for t in st.corr[a])); loc = {j: i for i, j in enumerate(js)}
    W = [(loc[j], x, y) for j, x, y in st.act[a]]; C = [(loc[j], loc[jp], sg, D, Ds) for j, jp, sg, D, Ds in st.corr[a]]
    return len(js), W, C, st.f3[a], st.u[a]
def ascent(arg):
    n, W, C, f3, u, sub, seed = arg; r = np.random.default_rng(seed); best = 0.
    en = sum(abs(x) ** 2 + abs(y) ** 2 for _, x, y in W); M = abs(f3) ** 2 + en - 1
    touch = [[c for c in C if c[0] == i or c[1] == i] for i in range(n)]; wv = [[(x, y) for k, x, y in W if k == i] for i in range(n)]
    def parts(z):
        B = 0j; E = 0j
        for k, x, y in W: B += x * z[k] + y * np.conj(z[k])
        for i, j, sg, D, Ds in C:
            q = z[i] * (z[j] if sg > 0 else np.conj(z[j])); E += D * q + Ds * np.conj(q)
        return B, E
    def fun(B, E):
        v = 2 * np.real(np.conj(f3) * (B + E)) + np.abs(B + E) ** 2          # |f^+|^2 - |f3|^2
        if sub: return v - 2 * np.real(np.conj(u) * B) - en                    # T
        return v + abs(f3) ** 2 - 1
    for sign in (1, -1):
        for rs in range(3):
            z = np.exp(2j * pi * r.random(n)); B, E = parts(z); cur = sign * fun(B, E)
            for sweep in range(12):
                old = cur
                for i in range(n):
                    zi = z[i]; oB = 0j; nB = np.zeros(32, complex); oE = 0j; nE = np.zeros(32, complex)
                    for x, y in wv[i]: oB += x * zi + y * np.conj(zi); nB += x * GRID + y * np.conj(GRID)
                    for p, q_, sg, D, Ds in touch[i]:
                        if p == q_: q = zi * zi; Q = GRID * GRID
                        elif p == i: o = z[q_] if sg > 0 else np.conj(z[q_]); q = zi * o; Q = GRID * o
                        else: o = z[p]; q = o * (zi if sg > 0 else np.conj(zi)); Q = o * (GRID if sg > 0 else np.conj(GRID))
                        oE += D * q + Ds * np.conj(q); nE += D * Q + Ds * np.conj(Q)
                    cand = sign * fun(B - oB + nB, E - oE + nE); k = cand.argmax()
                    if cand[k] > cur + 1e-19: B, E = B - oB + nB[k], E - oE + nE[k]; z[i] = GRID[k]; cur = cand[k]
                if cur - old < 1e-4 * abs(cur): break
            best = max(best, cur)
    return best
prev = None
for delta in (1e-6, 1e-7, 1e-8, 1e-9):
    f3, g, b = state(Psi0, delta, C1); t0 = time.time()
    if prev is None: keep, w, slack, status = solve(Psi0, g, items, costs, tol); keep0 = keep
    else: keep, w, slack, status = solve(Psi0, g, [items[k] for k in keep0], costs[keep0], tol); keep = keep0[keep]
    prev = 1
    it = [items[k] for k in keep]; pr = [best_partner(Psi0, S)[0] for S, _ in it]
    st = Step(Psi0, f3, [(S, ty, ww) for (S, ty), ww in zip(it, w)], C1 * delta, pr); res, en, Q, n = st.summary()
    M = np.abs(np.abs(f3) ** 2 + en - 1).max()
    with Pool(7) as p:
        full = np.array(p.map(ascent, [local(st, a) + (False, a) for a in range(N)], chunksize=16))
        rem = np.array(p.map(ascent, [local(st, a) + (True, a) for a in range(N)], chunksize=16))
    print(f"delta={delta:.0e}: Q={Q.max():.2e} Q^3/delta={Q.max()**3/delta:.3f} | first order <= {2*res.max()/delta:.3f} delta | energy mismatch {M/delta:.1e} delta | "
          f"sup|T| = {rem.max()/delta:.4f} delta = {rem.max()/delta**1.5:.0f} delta^1.5 (median over sites {np.median(rem)/delta:.4f}) | sup||f+|^2-1| = {full.max()/delta:.3f} delta  [{time.time()-t0:.0f} s]", flush=True)
