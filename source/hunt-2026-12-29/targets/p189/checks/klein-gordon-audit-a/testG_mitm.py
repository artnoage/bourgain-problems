# Test G: minimum over ALL integer vectors 0<|k|_1<=m (m=2h) of |sum k_i omega_i|, exactly, by "meet in the middle":
# every k with |k|_1<=2h is k1-k2 with |k1|_1,|k2|_1<=h, so the minimum is the smallest gap in the sorted list of all
# sums with |k|_1<=h.  Modes with |x_i|<=R/2 in the box |x|<=R, D=1, eps=1, V in [2+c0,B].
# Compared with a surrogate: the same number of independent frequencies, uniform on the same range.
# Evidence only, not proof.
import numpy as np, itertools, sys, time
import mpmath as mp
mp.mp.dps = 40
rng = np.random.default_rng(20261230)

def vectors(n, h):
    """all integer vectors with |k|_1<=h as list of (support tuple, value tuple), grouped by support size"""
    comps = {}
    for j in range(1, h+1):
        cs = []
        for parts in itertools.product(range(1, h+1), repeat=j):
            if sum(parts) <= h:
                for sg in itertools.product((1, -1), repeat=j):
                    cs.append([a*b for a, b in zip(parts, sg)])
        comps[j] = np.array(cs, dtype=np.int64)
    return comps

def sums(om, h, comps):
    n = len(om)
    out = [np.zeros(1, dtype=np.longdouble)]; ks = [np.zeros(1, dtype=np.int64)]
    for j in range(1, min(h, n)+1):
        supp = np.array(list(itertools.combinations(range(n), j)), dtype=np.int64)
        C = comps[j]
        S = np.zeros((len(supp), len(C)), dtype=np.longdouble)
        for a in range(j):
            S += om[supp[:, a]][:, None]*C[:, a][None, :].astype(np.longdouble)
        out.append(S.ravel()); ks.append(np.tile(C.sum(axis=1), len(supp)))
    return np.concatenate(out), np.concatenate(ks)

def freqs(V, R):
    """frequencies of the modes centred in |x|<=R/2; eigenvalues refined to ~35 digits by Newton on the Sturm recursion"""
    n = len(V); H = np.diag(np.array(V, dtype=float))+np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1)
    w, U = np.linalg.eigh(H); cen = np.argmax(np.abs(U), axis=0)-R
    res = []; Vm = [mp.mpf(float(v)) for v in V]
    for i in range(n):
        if abs(cen[i]) > R/2: continue
        # Rayleigh quotient iteration in high precision with a tridiagonal solver
        e = mp.mpf(float(w[i])); x = [mp.mpf(float(t)) for t in U[:, i]]
        for it in range(3):
            d = [v-e+mp.mpf(10)**(-38) for v in Vm]; b = x[:]
            # LU with pivoting is avoided: use the symmetric two-sided elimination (stable enough at 40 digits)
            c = [mp.mpf(1)]*(n-1)
            dd = d[:]; bb = b[:]
            for t in range(1, n):
                f = 1/dd[t-1]; dd[t] = dd[t]-f; bb[t] = bb[t]-f*bb[t-1]
            y = [mp.mpf(0)]*n; y[-1] = bb[-1]/dd[-1]
            for t in range(n-2, -1, -1): y[t] = (bb[t]-y[t+1])/dd[t]
            nr = mp.sqrt(mp.fsum(t*t for t in y)); x = [t/nr for t in y]
            e = mp.fsum(Vm[t]*x[t]**2 for t in range(n))+2*mp.fsum(x[t]*x[t+1] for t in range(n-1))
        assert abs(e-mp.mpf(float(w[i]))) < 1e-10
        r = mp.sqrt(e); hi = float(r); lo = float(r-mp.mpf(hi))
        res.append(np.longdouble(hi)+np.longdouble(lo))
    return np.array(res, dtype=np.longdouble)

def law(kind, n):
    if kind == 'unif': return 2.5+4*rng.random(n)
    if kind == 'cantor':
        d = 2*rng.integers(0, 2, size=(n, 30)); return 2.5+4*(d*3.0**(-np.arange(1, 31))).sum(axis=1)
    if kind == 'two': return np.where(rng.random(n) < .5, 2.5, 4.5)
    if kind == 'two_far': return np.where(rng.random(n) < .5, 2.5, 12.5)

R = 16
print('D=1, R=%d, n=%d; modes with |x_i|<=R/2; min over all 0<|k|_1<=m' % (R, 2*R+1))
for h, reps in ((2, 200), (3, 200), (4, 100), (5, 24)):
    m = 2*h; comps = vectors(0, h)
    for kind in ('unif', 'cantor', 'two', 'two_far'):
        mins = []; smins = []; skl = []; t0 = time.time()
        for rep in range(reps):
            om = freqs(law(kind, 2*R+1), R)
            if len(om) > 19: om = om[np.sort(rng.permutation(len(om))[:19])]
            S, ks = sums(om, h, comps); o = np.argsort(S); g = np.diff(S[o]); i = int(np.argmin(g))
            mins.append(float(g[i])); skl.append(int(abs(ks[o[i+1]]-ks[o[i]])))
            u = (np.sqrt(np.longdouble(0.5))+(np.sqrt(np.longdouble(8.5))-np.sqrt(np.longdouble(0.5)))*(rng.random(len(om)).astype(np.longdouble)+rng.random(len(om)).astype(np.longdouble)*np.longdouble(2.0)**-53))
            S, _ = sums(u, h, comps); smins.append(float(np.diff(np.sort(S)).min()))
        q = lambda a: ' '.join('%.1e' % v for v in np.quantile(a, [0, .1, .5]))
        cnt = {s: skl.count(s) for s in sorted(set(skl))}
        print('m=%2d %-8s boxes=%3d  min/10%%/median: %s | surrogate (independent): %s | |sum k_i| of the minimiser: %s  (%.0fs)' % (m, kind, reps, q(mins), q(smins), cnt, time.time()-t0)); sys.stdout.flush()
