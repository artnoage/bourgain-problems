# Lemma 7, exact brute force: largest proportion of subsets S for which sum_i b_i prod_{k in S} theta_ik = 0 (all b != 0),
# compared with the random walk bound of the "Idea of the proof", and the quantitative version for nearly equal rows.
import itertools, math, random
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
rnd = random.Random(3)

def u(n, q):
    """u_n(d): walk on {0..q}, absorbed at 0 and q, not at 0 after n steps"""
    x = [Fr(0)]+[Fr(1)]*q
    for _ in range(n):
        x = [Fr(0)]+[(x[d-1]+x[d+1])/2 for d in range(1, q)]+[Fr(1)]
    return x

def prim(v):
    g = 0
    for a in v: g = math.gcd(g, a)
    if g == 0: return None
    s = next(a for a in v if a)
    g = g if s > 0 else -g
    return tuple(a//g for a in v)

def det3(a, b, c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])

def normal(vs, q):
    """a normal vector of the span of q-1 integer vectors in Z^q (generalised cross product)"""
    if q == 2:
        (x, y), = vs
        return prim((-y, x))
    if q == 3:
        a, b = vs
        return prim((a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]))
    if q == 4:
        a, b, c = vs
        out = []
        for i in range(4):
            idx = [j for j in range(4) if j != i]
            out.append((-1)**i*det3([a[j] for j in idx], [b[j] for j in idx], [c[j] for j in idx]))
        return prim(tuple(out))

def max_zero(cols, q):
    dirs = Counter()
    for S in itertools.product([0, 1], repeat=len(cols)):
        v = [1]*q
        for s, c in zip(S, cols):
            if s: v = [a*b for a, b in zip(v, c)]
        dirs[prim(v)] += 1
    D = list(dirs)
    best = 0
    cand = set()
    if len(D) < q-1:
        return Fr(1)
    combs = itertools.combinations(D, q-1)
    for vs in combs:
        nrm = normal(vs, q)
        if nrm is None or nrm in cand: continue
        cand.add(nrm)
        c = sum(m for d, m in dirs.items() if sum(a*b for a, b in zip(nrm, d)) == 0)
        best = max(best, c)
    return Fr(best, 2**len(cols))

def rand_cols(q, n, alphabet):
    cols = []
    for _ in range(n):
        while True:
            c = [rnd.choice(alphabet) for _ in range(q)]
            if len(set(c)) == q: break
        cols.append(c)
    return cols

print('q, number of groups n (n0=1), largest proportion of zeros found, random walk bound u_n(q-1), limit (q-1)/q')
for q, ns, tries in [(2, [1, 2, 3, 4, 6, 8], 300), (3, [2, 3, 4, 5, 6], 60), (4, [3, 4, 5], 12)]:
    for n in ns:
        best = Fr(0)
        for alphabet in ([1, 2, 4, 8], [1, 2, 3, 4], [1, 2, 3, 4, 6]):
            for _ in range(tries):
                cols = rand_cols(q, n, alphabet)
                if rnd.random() < .5:     # repeat columns / inverse columns to create coincidences
                    base = cols[0]
                    cols = [base if rnd.random() < .5 else [max(base)*min(base)//x if (max(base)*min(base)) % x == 0 else x for x in base] for _ in range(n)]
                    if any(len(set(c)) < q for c in cols): continue
                z = max_zero(cols, q)
                best = max(best, z)
        bound = u(n, q)[q-1]
        print(q, n, best, '=%.4f' % float(best), 'bound', bound, '=%.4f' % float(bound), 'limit %.4f' % ((q-1)/q), 'OK' if best <= bound else 'VIOLATION')

# signs allowed (theta may be negative, outside the hypotheses): the bound (q-1)/q is attained by characters
print('with signs (not covered by the lemma, theta>0 there):')
for q, cols in [(2, [[1, -1]]*6), (4, [[1, -1, 2, -2], [1, 1, -1, -1]]*2)]:
    pass
cols = [[1, -1]]*6
print(' q=2, rows 1 and (-1)^k:', max_zero(cols, 2), '(limit 1/2)')

# quantitative: nearly equal rows theta_ik = 1 + eps * x_ik
print('nearly equal rows: smallest quantile (proportion 1/(4q)) of |<b,v_S>| over many adversarial b')
rng = np.random.default_rng(5)
for q in [2, 3, 4]:
    for eps in [1e-1, 1e-2, 1e-3]:
        n = 12
        best = 1e9
        for t in range(30):
            x = np.array([rng.permutation(q) for _ in range(n)], dtype=float)      # x_k,i distinct in every column
            th = 1+eps*x
            S = ((np.arange(2**n)[:, None] >> np.arange(n)) & 1).astype(bool)
            logs = np.log(th)
            v = np.exp(S.astype(float)@logs)            # 2^n x q
            for t2 in range(60):
                idx = rng.choice(2**n, q-1, replace=False)
                _, s, vt = np.linalg.svd(v[idx])
                b = vt[-1]
                val = np.sort(np.abs(v@b))
                # P(|.| >= val[j]) = (2^n - j)/2^n ; largest delta with probability >= 1/(4q)
                j = int(math.floor(2**n*(1-1/(4*q))))
                best = min(best, val[j])
        print('q', q, 'eps', eps, 'smallest quantile', best, ' log(quantile)/log(eps) = %.2f' % (math.log(best)/math.log(eps)))
