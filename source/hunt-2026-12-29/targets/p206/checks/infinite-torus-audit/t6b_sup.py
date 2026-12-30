"""As t6 (seed 1), but the supremum over theta is searched by coordinate ascent over INDEPENDENT phases z_j=e(k_j theta), site by site
(the independent phases contain all theta; so the value found is an estimate from the safe side of what random theta give)."""
import sys, numpy as np, time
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
    return len(js), W, C, st.f3[a]
def ascent(arg):
    n, W, C, f3, seed = arg; r = np.random.default_rng(seed); best = 0.
    touch = [[c for c in C if c[0] == i or c[1] == i] for i in range(n)]; wv = [[(x, y) for k, x, y in W if k == i] for i in range(n)]
    def val(z):
        s = f3
        for k, x, y in W: s = s + x * z[k] + y * np.conj(z[k])
        for i, j, sg, D, Ds in C:
            q = z[i] * (z[j] if sg > 0 else np.conj(z[j])); s = s + D * q + Ds * np.conj(q)
        return s
    for sign in (1, -1):
        for rs in range(3):
            z = np.exp(2j * pi * r.random(n)); s = val(z); cur = sign * (abs(s) ** 2 - 1)
            for sweep in range(12):
                old = cur
                for i in range(n):
                    old_part = 0; new = np.zeros(32, complex); zi = z[i]
                    for x, y in wv[i]: old_part += x * zi + y * np.conj(zi); new += x * GRID + y * np.conj(GRID)
                    for p, q_, sg, D, Ds in touch[i]:
                        if p == q_: q = zi * zi; Q = GRID * GRID
                        elif p == i: o = z[q_] if sg > 0 else np.conj(z[q_]); q = zi * o; Q = GRID * o
                        else: o = z[p]; q = o * (zi if sg > 0 else np.conj(zi)); Q = o * (GRID if sg > 0 else np.conj(GRID))
                        old_part += D * q + Ds * np.conj(q); new += D * Q + Ds * np.conj(Q)
                    cand = sign * (np.abs(s - old_part + new) ** 2 - 1); k = cand.argmax()
                    if cand[k] > cur + 1e-18: s = s - old_part + new[k]; z[i] = GRID[k]; cur = cand[k]
                if cur - old < 1e-4 * abs(cur): break
            best = max(best, cur)
    return best
for delta in (1e-6, 1e-7, 1e-8):
    f3, g, b = state(Psi0, delta, C1); t0 = time.time()
    if delta == 1e-6: keep, w, slack, status = solve(Psi0, g, items, costs, tol); keep0 = keep
    else: keep, w, slack, status = solve(Psi0, g, [items[k] for k in keep0], costs[keep0], tol); keep = keep0[keep]
    it = [items[k] for k in keep]; pr = [best_partner(Psi0, S)[0] for S, _ in it]
    st = Step(Psi0, f3, [(S, ty, ww) for (S, ty), ww in zip(it, w)], C1 * delta, pr); res, en, Q, n = st.summary()
    ph = random_theta(200, st.J, rng); samp = np.abs(np.abs(st.eval(ph)) ** 2 - 1).max()
    args = [local(st, a) + (a,) for a in range(N)]
    with Pool(7) as p: v = np.array(p.map(ascent, args, chunksize=16))
    print(f"delta={delta:.0e}: LP slack {slack:.1e}, random theta: sup = {samp:.3e} (ratio {samp/delta:.3f});  independent phases, coordinate ascent at all {N} sites: sup = {v.max():.3e} (ratio {v.max()/delta:.3f}), median over the sites {np.median(v)/delta:.3f};  first order bound {2*res.max()/delta:.3f}, max number of phases per site {max(x[0] for x in args)}  [{time.time()-t0:.0f} s]", flush=True)
