"""Brute force checks.
(1) Step 3 of Lemma 4.1: for m-free sets in small groups and random exponents alpha_x, beta_x with |alpha_x - beta_x| = 1:
    N(chi) = number of families (h_tau) with chi + sum s(tau) h_tau = 0 equals the sum over the decompositions into blocks of the exact counts;
    every exact count is <= d^i * max_u r_Sigma(u); every x has an active block; 2i + l <= a_0.
(2) (4.2) of Lemma 4.2: exact value of max_n |J| for small k, times sqrt(k).
(3) Lemma 2.2(b): int min(|S|,|S|^2) for free sets of several types, d = 1..8: minimum over random phases.
(4) Lemma 4.3 (ii)-(iv) for k = 2, 3: coefficients of sigma and the mean over t.
"""
import itertools, math, collections
import numpy as np
rng = np.random.default_rng(5)

def add(a, b, q): return tuple((x + y) % m for x, y, m in zip(a, b, q))
def mul(c, a, q): return tuple((c * x) % m for x, m in zip(a, q))

def set_partitions(lst):
    if not lst: yield []; return
    first = lst[0]
    for k in range(len(lst)):
        for rest in itertools.combinations(lst[1:], k):
            block = [first] + list(rest); rem = [x for x in lst[1:] if x not in rest]
            for p in set_partitions(rem): yield [block] + p

def types(H, q):          # order of the elements of H (all equal for a free set)
    h = H[0]; o = 1; v = h
    while any(v): v = add(v, h, q); o += 1
    return o

def test_step3(q, Hs, alphas, betas, m_inf):
    """q: moduli, Hs: list of free sets; elements of order > m_inf count as type infinity"""
    slots = []
    for x, (a, b) in enumerate(zip(alphas, betas)): slots += [(x, 1)] * a + [(x, -1)] * b
    a0 = len(slots); d = len(Hs[0]); zero = tuple([0] * len(q))
    N = collections.Counter({zero: 1})
    for x, s in slots:
        M = collections.Counter()
        for v, c in N.items():
            for h in Hs[x]: M[add(v, mul(s, h, q), q)] += c
        N = M
    typ = []
    for H in Hs:
        o = types(H, q); typ.append(o if o <= m_inf else None)
    div = lambda t, c: (c == 0) if t is None else (c % t == 0)
    # partitions refine the classes of equal x
    total = collections.Counter(); ok = True; worst = 0
    byx = [[i for i, (x, s) in enumerate(slots) if x == xx] for xx in range(len(Hs))]
    for parts in itertools.product(*[list(set_partitions(b)) for b in byx]):
        blocks = [(x, b) for x, p in enumerate(parts) for b in p]
        coef = [sum(slots[t][1] for t in b) for x, b in blocks]
        inert = [div(typ[x], c) for (x, b), c in zip(blocks, coef)]
        i = sum(inert); l = sum(len(b) for (x, b), z in zip(blocks, inert) if not z)
        act = {x for (x, b), z in zip(blocks, inert) if not z}
        if act != set(range(len(Hs))) or 2 * i + l > a0 or any(len(b) < 2 for (x, b), z in zip(blocks, inert) if z): ok = False
        # exact count of families with exactly this decomposition, and r_Sigma for the active blocks
        def count(bl, cf):
            res = collections.Counter({(zero, tuple(() for _ in Hs)): 1})
            for (x, b), c in zip(bl, cf):
                new = collections.Counter()
                for (v, used), n in res.items():
                    for hi, h in enumerate(Hs[x]):
                        if hi in used[x]: continue
                        u2 = list(used); u2[x] = tuple(sorted(used[x] + (hi,)))
                        new[(add(v, mul(c, h, q), q), tuple(u2))] += n
                res = new
            out = collections.Counter()
            for (v, used), n in res.items(): out[v] += n
            return out
        full = count(blocks, coef)
        ab = [b for b, z in zip(blocks, inert) if not z]; ac = [c for c, z in zip(coef, inert) if not z]
        r = max(count(ab, ac).values(), default=0)   # empty if more blocks than elements
        if full and max(full.values()) > d ** i * r: ok = False
        for v, n in full.items(): total[v] += n
    if total != N: ok = False
    return ok, max(N.values()), a0, d

print('(1) Step 3 of Lemma 4.1')
def basis(q, n, i): v = [0] * n; v[i] = 1; return tuple(v)
allok = True; cnt = 0
for q0, minf in ((2, 9), (3, 9), (4, 9), (5, 9), (101, 9)):
    for d in (2, 3):
        n = 2 * d; q = (q0,) * n
        A = [basis(q0, n, i) for i in range(d)]; B = [basis(q0, n, d + i) for i in range(d)]
        C = [add(a, b, q) for a, b in zip(A, B)]
        A2 = [add(a, basis(q0, n, n - 1), q) for a in A]
        for Hs in ([A], [A, B], [A, A2], [A, B, C], [A, A]):
            for trial in range(3):
                al, be = [], []
                for _ in Hs:
                    j = int(rng.integers(0, 2)) if len(Hs) < 3 else 0
                    s = int(rng.integers(0, 2)); al.append(j + s); be.append(j + 1 - s)
                if len(Hs) == 3: al[0], be[0] = 2, 1
                ok, mx, a0, dd = test_step3(q, Hs, al, be, minf); cnt += 1; allok &= ok
print('   cases', cnt, 'all identities and inequalities hold:', allok)

print('(2) max_n |J| sqrt(k) in (4.2)')
pats = {'(1,0)': [(1, 0)], '(2,1)': [(2, 1)], '(1,0)(0,1)': [(1, 0), (0, 1)], '(1,0)(1,0)': [(1, 0), (1, 0)], '(2,1)(0,1)': [(2, 1), (0, 1)],
        '(1,0)(0,1)(1,0)': [(1, 0), (0, 1), (1, 0)], '(2,1)(1,0)(0,1)': [(2, 1), (1, 0), (0, 1)], '(1,0)(1,0)(0,1)(0,1)': [(1, 0), (1, 0), (0, 1), (0, 1)]}
for name, pat in pats.items():
    line = []
    for k in (4, 5, 6, 7, 8, 9, 10):
        slots = []
        a0 = sum(a + b for a, b in pat)
        if k ** a0 > 1100000: continue
        best = 0
        for xs in itertools.islice(itertools.combinations(range(1, k + 1), len(pat)), 0, 6):
            slots = [(x, s) for x, (a, b) in zip(xs, pat) for s in [1] * a + [-1] * b]
            ys = np.array(list(itertools.product(range(1, k + 1), repeat=a0)))
            ph = sum(s * x * ys[:, t] for t, (x, s) in enumerate(slots)) % k
            key = np.zeros((len(ys), k), int)
            for t, (x, s) in enumerate(slots): np.add.at(key, (np.arange(len(ys)), ys[:, t] - 1), s)
            code = (key + a0) @ (np.array([(2 * a0 + 1) ** j for j in range(k)], dtype=object) if (2 * a0 + 1) ** k > 2 ** 62 else np.array([(2 * a0 + 1) ** j for j in range(k)]))
            u, inv = np.unique(code.astype(str) if code.dtype == object else code, return_inverse=True)
            val = np.exp(2j * np.pi * ph / k)
            z = np.bincount(inv, val.real) + 1j * np.bincount(inv, val.imag)
            best = max(best, np.abs(z).max() * k ** (-a0 / 2))
        line.append(f"k={k}: {best * math.sqrt(k):.3f}")
    print('  ', name, ' '.join(line))

print('(3) min over random phases of int min(|S|,|S|^2), free sets of type q')
def psi(u): return u / np.maximum(1.0, np.abs(u))
for q0 in (2, 3, 4, 5, 8):
    row = []
    for d in range(1, 9):
        if q0 ** d > 70000: break
        best = 9
        for tr in range(40):
            eps = np.exp(2j * np.pi * rng.random(d)) if tr else np.ones(d)
            S = np.zeros((1,) * d, complex)
            for i in range(d):
                sh = [1] * d; sh[i] = q0
                S = S + eps[i] * np.exp(2j * np.pi * np.arange(q0) / q0).reshape(sh)
            a = np.abs(S) / math.sqrt(d); best = min(best, np.minimum(a, a * a).mean())
        row.append(f"{best:.3f}")
    print('   q =', q0, 'd = 1..:', ' '.join(row))

print('(4) Lemma 4.3 for k = 2, 3')
for k, g in ((2, 48), (3, 14)):
    pts = np.exp(2j * np.pi * (np.arange(g) + 0.0) / g)
    eps = np.exp(2j * np.pi * np.outer(np.arange(1, k + 1), np.arange(1, k + 1)) / k)
    grids = np.meshgrid(*[pts] * k, indexing='ij')
    S = [sum(eps[x, y] * grids[y] for y in range(k)) / math.sqrt(k) for x in range(k)]
    f = [psi(s) for s in S]
    B = 0
    coef = {}
    for a in itertools.product((-1, 0, 1), repeat=k):
        F = np.ones((g,) * k, complex)
        for x in range(k):
            if a[x] == 1: F = F * f[x]
            if a[x] == -1: F = F * np.conj(f[x])
        c = np.fft.fftn(F) / F.size       # coefficient at b: int conj(u^b) F
        w = 2.0 ** (-sum(map(abs, a)))
        for b in itertools.product((-1, 0, 1), repeat=k):
            coef[a + b] = w * c[tuple(b)]
        if any(a): B = max(B, w * np.abs(c).max())
    mx = max(abs(v) for n, v in coef.items() if any(n))
    # direct check of a few coefficients of sigma by integrating z over 5th roots of unity (exact for the degrees that occur)
    z5 = np.exp(2j * np.pi * np.arange(5) / 5); err = 0
    for n in list(coef)[::max(1, len(coef) // 40)]:
        tot = 0
        Fz = np.ones((g,) * k, complex)
        for x in range(k):
            Fz = Fz * sum(np.conj(z ** n[x]) * (1 + (z * f[x]).real) for z in z5) / 5
        for y in range(k): Fz = Fz * np.conj(grids[y] ** n[k + y])
        err = max(err, abs(Fz.mean() - coef[n]))
    lhs = sum(eps[x, y] * np.conj(1) * coef[tuple(-1 if i == x else 0 for i in range(k)) + tuple(-1 if j == y else 0 for j in range(k))] for x in range(k) for y in range(k)) / 4
    rhs = math.sqrt(k) / 8 * sum(np.minimum(np.abs(s), np.abs(s) ** 2).mean() for s in S)
    print(f"   k={k}: max over n != 0 of |int conj(w^n) dsigma| = {mx:.4f} <= B = {B:.4f}; direct check error {err:.1e}; mean over t of int p^t N^t: {lhs.real:.5f}+{lhs.imag:.1e}i vs sqrt(k)/8 sum = {rhs:.5f} >= k^1.5/32 = {k ** 1.5 / 32:.5f}")
