# Proposition C, numerics: smallest |sum k_i E_i|, 0<|k|_1<=m, over ALL k (no restriction on the centres) for Bernoulli laws.
# The values f(k), |k|_1<=m/2, are sorted; the smallest gap between two of them is the minimum over 0<|k|_1<=m (m even).
# Eigenvalues are refined to 60 digits, small gaps are recomputed with 60 digits.
import numpy as np, mpmath as mp, math, itertools, sys
mp.mp.dps = 70
rng = np.random.default_rng(12)

def refine(e0, V):
    e = mp.mpf(float(e0)); V = [mp.mpf(int(v)) for v in V]
    for it in range(50):
        p0, p1 = mp.mpf(1), e-V[0]; d0, d1 = mp.mpf(0), mp.mpf(1)
        for v in V[1:]:
            p0, p1, d0, d1 = p1, (e-v)*p1-p0, d1, p1+(e-v)*d1-d0
        de = p1/d1; e -= de
        if abs(de) < mp.mpf(10)**(-62): break
    return e

def half_combos(E, hm):
    """all k with |k|_1 <= hm: values and index representation"""
    n = len(E)
    vals = [np.zeros(1)]; reps = [np.zeros((1, hm), dtype=np.int32)]
    s = np.concatenate([E, -E])                    # letters 1..2n ; letter n+i = -E_i
    # multisets of letters without containing both +i and -i
    if hm >= 1:
        r = np.zeros((2*n, hm), dtype=np.int32); r[:, 0] = np.arange(1, 2*n+1)
        vals.append(s.copy()); reps.append(r)
    if hm >= 2:
        i, j = np.triu_indices(2*n)
        ok = (j-i != n)
        i, j = i[ok], j[ok]
        r = np.zeros((len(i), hm), dtype=np.int32); r[:, 0] = i+1; r[:, 1] = j+1
        vals.append(s[i]+s[j]); reps.append(r)
    if hm >= 3:
        for a in range(2*n):
            i, j = np.triu_indices(2*n-a)
            i = i+a; j = j+a
            ok = (j-i != n) & (i-a != n) & (j-a != n)
            i, j = i[ok], j[ok]
            r = np.zeros((len(i), hm), dtype=np.int32); r[:, 0] = a+1; r[:, 1] = i+1; r[:, 2] = j+1
            vals.append(s[a]+s[i]+s[j]); reps.append(r)
    return np.concatenate(vals), np.concatenate(reps)

def kvec(rep, n):
    k = np.zeros(n, dtype=int)
    for a in rep:
        if a > 0:
            a -= 1
            k[a % n] += 1 if a < n else -1
    return k

def smallest(V, m):
    n = len(V)
    H = np.diag(np.array(V, float))+np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1)
    E = np.linalg.eigvalsh(H)
    vals, reps = half_combos(E, m//2)
    o = np.argsort(vals, kind='stable')
    g = np.diff(vals[o])
    cand = np.argsort(g)[:12]
    fine = {}
    best = None
    for c in cand:
        k = kvec(reps[o[c+1]], n)-kvec(reps[o[c]], n)
        if not k.any(): continue
        tot = mp.mpf(0)
        for i in np.nonzero(k)[0]:
            if i not in fine: fine[i] = refine(E[i], V)
            tot += int(k[i])*fine[i]
        if best is None or abs(tot) < best[0]:
            best = (abs(tot), {int(i): int(k[i]) for i in np.nonzero(k)[0]})
    return best

print('letters  n   m  samples | -log10 of the smallest combination: min median max | exact zeros (<1e-55) | median/(m log10 n)')
for letters in [(1, -1), (0, 1), (0, 3), (2, -2)]:
    for m, ns, reps in [(2, [21, 41, 81, 161, 321], 60), (4, [21, 41, 81, 161], 40), (6, [21, 41, 61], 12)]:
        for n in ns:
            L = []; zero = 0; ex = None
            for t in range(reps):
                V = rng.choice(letters, n)
                b = smallest(V, m)
                if b[0] < mp.mpf(10)**(-55):
                    zero += 1; ex = (''.join('+' if v == max(letters) else '-' for v in V), b[1])
                    continue
                L.append(float(-mp.log10(b[0])))
            L = np.array(L)
            print(letters, n, m, reps, '| %.1f %.1f %.1f' % (L.min(), np.median(L), L.max()) if len(L) else '| -', '|', zero, '| %.2f' % (np.median(L)/(m*math.log10(n))) if len(L) else '', ex if ex and n <= 41 else '')
            sys.stdout.flush()
