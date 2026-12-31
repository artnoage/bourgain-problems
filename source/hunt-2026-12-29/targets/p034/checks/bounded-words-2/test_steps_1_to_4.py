"""Section 3, Steps 1, 2, 3 (lower bound), 4 as algorithms, Gamma = Z, F = A - A = [-N, N], J = Fejer type measure.

Letters: s*3^j (words have few representations) or s*2^j (the same element has many representations), s = 2N+1, so that B is
quasi-independent modulo V = [-2N, 2N].  Exact rational arithmetic for probabilities and influences; floating point numbers only
for the sup norms in Step 4.
"""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np

random.seed(7); rng = np.random.default_rng(7)


def words(B, r):
    for k in range(1, r + 1):
        for S in itertools.combinations(range(len(B)), k):
            for sg in itertools.product((1, -1), repeat=k):
                yield S, sg


def member(e, B, r, N):
    return any(abs(e - sum(B[i] * s for i, s in zip(S, sg))) <= N for S, sg in words(B, r))


def Jhat(c, N):
    return Fr(max(0, 2 * N + 1 - abs(c)), 2 * N + 1)


stats = dict(inst=0, removed=0, nonempty=0, multi=0, expect=0, infl=0, norm=0, same_f=0, partial=0, Ynonempty=0)
ratio_min = 1e9; ratio2_min = 1e9; exp_min = 1e9; r_used = {}

while stats['norm'] < 1500:
    N = random.choice([1, 1, 2, 4]); s = 2 * N + 1
    base = random.choice([2, 3]); r = random.choice([1, 2, 2, 3, 3])
    size = random.randint(3, 7); B = [s * base ** j for j in range(size)]
    # quasi-independence modulo V, checked directly
    assert all(abs(sum(a * b for a, b in zip(n, B))) > 2 * N for n in itertools.product((-1, 0, 1), repeat=size) if any(n))
    allw = {}
    for S, sg in words(B, r):
        c = sum(B[i] * t for i, t in zip(S, sg))
        for h in range(-N, N + 1):
            allw.setdefault(c + h, []).append((S, sg, h))
    p = random.choice([0.1, 0.3, 0.6, 1.0])
    wt = [random.choice([0.05, 1.0]) for _ in B]                       # some letters are rare
    Lam = [e for e, reps in allw.items() if random.random() < p * min(wt[i] for i in reps[0][0])]
    if not Lam:
        continue
    K = random.choice([2, 3, 5, 8])
    rep = {e: random.choice(allw[e]) for e in Lam}                      # fixed once for all
    stats['multi'] += sum(len(allw[e]) > 1 for e in Lam)
    # Step 1
    letters, E = set(range(size)), set(Lam); removed = 0
    while True:
        occ = {b: [e for e in E if b in rep[e][0]] for b in letters}
        low = [b for b in letters if len(occ[b]) < K]
        if not low:
            break
        b = random.choice(low); letters.discard(b); removed += len(occ[b]); E -= set(occ[b])
    B0 = sorted(letters)
    assert removed <= K * (size - len(B0))
    outside = [e for e in Lam if not member(e, [B[i] for i in B0], r, N)]
    assert len(outside) <= removed <= K * (size - len(B0))
    assert all(set(rep[e][0]) <= letters for e in E)
    stats['inst'] += 1; stats['removed'] += removed
    if not B0:
        assert not E
        continue
    stats['nonempty'] += 1; stats['partial'] += len(B0) < size
    # sign change
    sign = {b: 1 if 2 * sum(rep[e][1][rep[e][0].index(b)] == 1 for e in E if b in rep[e][0]) >=
            sum(b in rep[e][0] for e in E) else -1 for b in B0}
    let = {b: sign[b] * B[b] for b in B0}
    ne = {e: {b: sign[b] * t for b, t in zip(rep[e][0], rep[e][1])} for e in E}
    he = {e: rep[e][2] for e in E}
    assert all(sum(let[b] * t for b, t in ne[e].items()) + he[e] == e for e in E)
    k = -(-K // 2)
    Eb = {b: random.sample(sorted(e for e in E if ne[e].get(b) == 1), k) for b in B0}
    # Step 2: exact expectation over all X_0
    ex = Fr(0); best = None
    for mask in itertools.product((0, 1), repeat=len(B0)):
        X0 = [b for b, t in zip(B0, mask) if t]
        pr = Fr(1)
        for t in mask:
            pr *= Fr(1, r) if t else 1 - Fr(1, r)
        if pr == 0:
            continue
        Ax = {x: [e for e in Eb[x] if all(ne[e].get(y, 0) == 0 for y in X0 if y != x)] for x in X0}
        X = [x for x in X0 if len(Ax[x]) >= k / (2 * math.e)]
        ex += pr * len(X)
        if best is None or len(X) > len(best[0]) or (len(X) == len(best[0]) and random.random() < 0.3):
            best = (X, {x: Ax[x] for x in X})
    q = float(ex) * 2 * math.e * r / len(B0)
    assert q >= 1; exp_min = min(exp_min, q); stats['expect'] += 1
    X, Ax = best
    assert len(X) >= len(B0) / (2 * math.e * r)
    Y = [b for b in B0 if b not in X]; stats['Ynonempty'] += bool(Y)
    # Step 3: influences
    for x in X:
        for e in Ax[x]:
            assert ne[e][x] == 1 and all(ne[e].get(y, 0) == 0 for y in X if y != x)
            a = Fr(0)
            for n in itertools.product((-1, 0, 1), repeat=len(Y)):
                a += Fr(1, 2 ** (1 + sum(map(abs, n)))) * Jhat(e - let[x] - sum(t * let[y] for t, y in zip(n, Y)), N)
            assert a >= Fr(1, 2 ** r * 2); stats['infl'] += 1          # D = 2
    # Step 4
    F1 = {}
    for x in X:
        for e in Ax[x]:
            f = e - let[x]
            if f in F1:
                stats['same_f'] += 1
                if random.random() < 0.5:
                    continue
            F1[f] = ([ne[e].get(y, 0) for y in Y], he[e])
    for f, (n, h) in F1.items():
        assert sum(map(abs, n)) <= r - 1 and abs(h) <= N and sum(t * let[y] for t, y in zip(n, Y)) + h == f
    if len(Y) > 3:
        continue
    fs = sorted(F1); nmat = np.array([F1[f][0] for f in fs]).reshape(len(fs), len(Y)); hv = np.array([F1[f][1] for f in fs])
    pts = np.arange(math.ceil(2 * math.pi * N)) * 2 * np.pi / math.ceil(2 * math.pi * N)   # norming set of [-N,N], factor 2
    chars = np.exp(1j * np.outer(hv, pts))                                                # (f, g')
    U = [1, 1j, -1, -1j]
    V2 = []
    for uv in itertools.product(range(4), repeat=2 * len(Y)):
        ph = np.zeros(len(fs), dtype=int)
        for i in range(len(Y)):
            ph += (nmat[:, i] == 1) * uv[2 * i] + (nmat[:, i] == -1) * uv[2 * i + 1]
        V2.append(ph % 4)
    V2 = np.unique(np.array(V2).reshape(-1, len(fs)), axis=0)
    V1 = np.unique(np.array([(nmat @ np.array(w, dtype=int)) % 4 if len(Y) else np.zeros(len(fs), dtype=int)
                             for w in itertools.product(range(4), repeat=len(Y))]).reshape(-1, len(fs)), axis=0)
    M = 2; M1 = 2 ** ((r - 1) / 2) * M; Tc = [1, 2, 7][r - 1]                              # T_{r-1}(2)
    top = max(1, max(abs(f) for f in fs)); grid = np.arange(32 * top) * 2 * np.pi / (32 * top)
    P = np.exp(1j * np.outer(grid, fs))
    for _ in range(6):
        c = rng.normal(size=len(fs)) + 1j * rng.normal(size=len(fs))
        if rng.random() < 0.5:                                                            # make q peak at a random point
            g = rng.uniform(0, 2 * np.pi); c = np.abs(c) * np.exp(-1j * np.array(fs) * g)
        sup = np.abs(P @ c).max()
        for W, const, which in ((V2, M1, 0), (V1, Tc * M, 1)):
            vals = np.abs((np.array(U)[W] * c) @ chars).max()
            assert sup <= const * vals + 1e-9
            if which == 0:
                ratio_min = min(ratio_min, const * vals / sup)
            else:
                ratio2_min = min(ratio2_min, const * vals / sup)
    stats['norm'] += 1; r_used[r] = r_used.get(r, 0) + 1
print(stats)
print("smallest value of E|X| / (|B_0|/(2er)):", round(exp_min, 3))
print("Step 4: smallest M_1 max|..| / ||q||:", round(ratio_min, 3), " second derivation, T_{r-1}(2) M:", round(ratio2_min, 3), " r used:", r_used)
print("all assertions passed")
