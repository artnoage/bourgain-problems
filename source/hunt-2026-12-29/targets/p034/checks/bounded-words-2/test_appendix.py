"""Appendix of the report: elementary parts of the example Lam = union of E_k (exact integer arithmetic, small blocks).

E_k = {b + b' + h(b,b') : {b,b'} an edge of a k-regular bipartite graph on 2 n_k very lacunary letters}, 0 <= h <= N_k.
Tested: size of e - e' (largest letter in exactly one of e, e'), sums sum c_i delta_i pairwise different, forests are
quasi-independent, |E| <= f(E)^2, and the number of exceptional elements for r = 2.
"""
import itertools, math, random
random.seed(11)


def build(params):
    letters, block, E, top, S = [], [], [], 1, 0
    for k, m, n in params:
        N = (3 ** m - 1) // 2; S += k * n
        lo = max(16 * S * N, (16 * math.ceil(math.exp((k - 1) ** 2)) * letters[-1]) if letters else 1)
        z = 1
        while z < lo:
            z *= 3
        idx = []
        for _ in range(2 * n):
            letters.append(z); block.append(k); idx.append(len(letters) - 1)
            z2 = z
            while z2 < 16 * math.ceil(math.exp(k * k)) * z:
                z2 *= 3
            z = z2
        left = idx[:]; random.shuffle(left); L, R = left[:n], left[n:]
        for i in range(n):
            for j in range(k):
                a, b = L[i], R[(i + j) % n]; h = random.randint(0, N)
                E.append((a, b, letters[a] + letters[b] + h, k))
    return letters, block, E


def forest(E):
    par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x:
            x = par[x]
        return x
    F = []
    for e in E:
        a, b = find(e[0]), find(e[1])
        if a != b:
            par[a] = b; F.append(e)
    return F


Z, block, E = build([(1, 1, 1), (2, 2, 4), (3, 3, 9)])
assert len(set(e[2] for e in E)) == len(E)
deg = {}
for a, b, _, _ in E:
    deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
assert all(deg[a] == block[a] for a in range(len(Z)))
pairs = 0; delta = {}
for e, f in itertools.combinations(E, 2):
    D = {e[0], e[1]} ^ {f[0], f[1]}; a = max(D); d = abs(e[2] - f[2]); pairs += 1
    assert 3 * Z[a] <= 4 * d <= 5 * Z[a]
    delta.setdefault(a, []).append(e[2] - f[2])
print("pairs e, e' checked:", pairs)
for _ in range(300):                                                  # sums with coefficients up to e^(k^2) (small sample of T)
    T = sorted(random.sample(sorted(delta), 3)); ds = [random.choice(delta[a]) for a in T]
    C = [min(int(math.exp(block[a] ** 2)), 12) for a in T]
    vals = {sum(c * d for c, d in zip(cs, ds)) for cs in itertools.product(*[range(c + 1) for c in C])}
    assert len(vals) == math.prod(c + 1 for c in C)
n_for = 0
for _ in range(400):
    sub = random.sample(E, random.randint(1, 11)); F = forest(sub)
    assert len(sub) <= len(F) ** 2
    assert all(sum(c * e[2] for c, e in zip(cs, F)) for cs in itertools.product((-1, 0, 1), repeat=len(F)) if any(cs)); n_for += 1
print("forests tested for quasi-independence (all coefficient vectors):", n_for)
k, m, n = 3, 3, 9; N = (3 ** m - 1) // 2; B = [a for a in range(len(Z)) if block[a] == k]
assert all(Z[a] % 3 ** m == 0 for a in B)
W = [(s * Z[a] + t * Z[b], a, b) for a, b in itertools.combinations(B, 2) for s in (1, -1) for t in (1, -1)] + [(s * Z[a], a, a) for a in B for s in (1, -1)]
cnt = 0
for size in range(0, 4):                                              # log|A| = log 14 = 2.6
    for B0 in itertools.combinations(B, size):
        if size == 3 and random.random() > 0.1:
            continue
        W0 = [w for w, a, b in W if a in B0 and b in B0]
        exc = [e for e in E if e[3] == k and not any(abs(e[2] - w) <= N for w in W0)]
        assert all(any(abs(e[2] - w) <= N for w, _, _ in W) for e in exc)
        assert 2 * len(exc) >= k * (len(B) - size); cnt += 1
print("r = 2: sets B_0 tested, exceptional elements >= (k/2)|B - B_0|:", cnt)
print("all assertions passed")
