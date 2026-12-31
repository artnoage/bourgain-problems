"""Section 2 (new proof of (3.3), Lemma 1) and the two estimates of E||p|| in the proof of Corollary 2."""
import itertools, math, random
import numpy as np

random.seed(3); rng = np.random.default_rng(3)
U = [1, 1j, -1, -1j]

# (a) sum_f q^(f) v(f) = sum_x eta_x S_x[v], also if b - z_x = b' - z_x' for different x
mx = 0; coinc = 0
for _ in range(3000):
    nX, d = random.randint(1, 5), random.randint(1, 5)
    pool = random.sample(range(-60, 61), nX * d)
    A = [pool[i * d:(i + 1) * d] for i in range(nX)]
    z = [random.choice(a) - random.choice([0, 1, 2]) for a in A]
    F = sorted({b - z[i] for i in range(nX) for b in A[i]}); coinc += nX * d - len(F)
    v = {f: math.sqrt(random.random()) * np.exp(2j * math.pi * random.random()) for f in F}
    u = {b: random.uniform(0.01, 1) for b in pool}; e = {b: np.exp(2j * math.pi * random.random()) for b in pool}
    eta = np.exp(2j * np.pi * rng.random(nX))
    q = {}
    for i in range(nX):
        for b in A[i]:
            q[b - z[i]] = q.get(b - z[i], 0) + d ** -0.5 * eta[i] * u[b] * e[b]
    S = [d ** -0.5 * sum(u[b] * v[b - z[i]] * e[b] for b in A[i]) for i in range(nX)]
    mx = max(mx, abs(sum(q[f] * v[f] for f in F) - sum(eta[i] * S[i] for i in range(nX))))
    g = random.uniform(0, 7)                                   # q(g) = sum eta_x conj(z_x(g)) S_x(g)
    Sg = [d ** -0.5 * sum(u[b] * e[b] * np.exp(1j * b * g) for b in A[i]) for i in range(nX)]
    mx = max(mx, abs(sum(q[f] * np.exp(1j * f * g) for f in F) - sum(eta[i] * np.exp(-1j * z[i] * g) * Sg[i] for i in range(nX))))
print("(a) identity for q, 3000 cases, %d coincidences b - z_x = b' - z_x', largest error %.1e" % (coinc, mx))

# (b) the two proofs of (3.3): simulation of sum_x |S_x[v]| for fixed v, and the constants
for L in (1, 2, 5, 10, 100):
    assert math.log(5) - L - 4 + L <= math.log(1 / 4)          # first proof (|X| = 1 is the worst case)
    assert math.sqrt(2 * L + 8 * math.log(2)) <= 2 * math.sqrt(L + 4)   # second proof
T = 400000; w1 = 0; w2 = 0; worst2 = 0; seen = 0
for nX, d in ((1, 8), (1, 30), (2, 8), (3, 8), (4, 5)):
    for full in (0, 1):
        c = (1.0 if full else np.sqrt(rng.random((nX, d)))) * np.exp(2j * np.pi * rng.random((nX, d)))
        S = np.abs((c[None] * np.exp(2j * np.pi * rng.random((T, nX, d)))).sum(2)) / math.sqrt(d)
        worst2 = max(worst2, np.exp(S ** 2 / 4).mean())
        for t in np.arange(0.5, 2.6, 0.1):                     # general thresholds: the event is then really observed
            p1 = (S.sum(1) >= 2 * t * nX).mean(); p2 = (S.sum(1) >= math.sqrt(2) * t * nX).mean(); seen += (p1 > 0) + (p2 > 0)
            w1 = max(w1, p1 / (5 ** nX * math.exp(-t * t * nX))); w2 = max(w2, p2 / (4 ** nX * math.exp(-t * t * nX)))
assert w1 <= 1 and w2 <= 1 and worst2 <= 5
print("(b) tail of sum|S_x[v]|, thresholds 2t|X| (bound 5^|X| e^(-t^2|X|)) and 2^(1/2) t|X| (bound 4^|X| e^(-t^2|X|)): largest "
      "frequency/bound %.3f and %.3f (%d thresholds with the event observed);  largest E exp(|S|^2/4): %.3f (bound 5)" % (w1, w2, seen, worst2))
s = rng.normal(size=(100000, 6)) + 1j * rng.normal(size=(100000, 6))
best = np.max(np.real(s[..., None] * np.array(U)), axis=2)
assert (np.abs(s) <= math.sqrt(2) * best + 1e-12).all()

# (c) Lemma 1: sup over T^N by coordinatewise maximisation, against the maximum over U^N
res = {}
for N in range(1, 6):
    for l in range(0, N + 2):
        mons = [a for a in itertools.product((0, 1), repeat=N) if sum(a) <= l]
        E = np.array(mons)
        UN = np.array(list(itertools.product(U, repeat=N)))
        MU = np.prod(np.where(E[None] == 1, UN[:, None, :], 1), axis=2)       # (points, monomials)
        r = 0
        for trial in range(200 if N < 5 else 60):
            c = rng.normal(size=len(mons)) + 1j * rng.normal(size=len(mons))
            if trial % 2:
                c *= rng.random(len(mons)) < 0.5
                if not np.any(c):
                    c[0] = 1
            m = np.abs(MU @ c).max()
            sup = 0
            for start in range(6):
                zt = np.exp(2j * np.pi * rng.random(N))
                for it in range(12):
                    for j in range(N):
                        rest = np.prod(np.where(np.delete(E, j, 1) == 1, np.delete(zt, j), 1), axis=1)
                        a = (c * rest * (E[:, j] == 0)).sum(); b = (c * rest * (E[:, j] == 1)).sum()
                        if abs(a) > 1e-14 and abs(b) > 1e-14:
                            zt[j] = a / abs(a) * abs(b) / b
                val = abs((c * np.prod(np.where(E == 1, zt, 1), axis=1)).sum()); sup = max(sup, val)
            r = max(r, sup / m)
            assert sup <= 2 ** (l / 2) * m * (1 + 1e-12)
        res[(N, l)] = round(r, 3)
print("(c) Lemma 1, largest sup/max found for (N, l), always <= 2^(l/2):", res)

# (d) Chebyshev step of the second derivation of Step 4
def cheb(l, x):
    a, b = 1.0, x
    for _ in range(l):
        a, b = b, 2 * x * b - a
    return a
xs = np.linspace(-0.5, 0.5, 4001)
for l in range(0, 6):
    r = 0
    for _ in range(400):
        c = rng.normal(size=l + 1) * 2.0 ** np.arange(l + 1) + 1j * rng.normal(size=l + 1) * 2.0 ** np.arange(l + 1)
        r = max(r, abs(np.polyval(c, 1.0)) / np.abs(np.polyval(c, xs)).max())
    assert r <= cheb(l, 2.0) * (1 + 1e-6)
print("(d) |p(1)| <= T_l(2) max_[-1/2,1/2] |p|: no violation, T_l(2) =", [cheb(l, 2.0) for l in range(6)])

# (e) Corollary 2, lower bound: E int Re(p) P dg = q/2 for quasi-independent Q (average over eps in U^Q is exact here)
def qi(Q, N):
    return all(sum(a * b for a, b in zip(n, Q)) % N for n in itertools.product((-1, 0, 1), repeat=len(Q)) if any(n))
done = 0; err = 0
while done < 60:
    N = random.choice([9, 15, 16, 27, 40, 64]); k = random.randint(1, 3); Q = random.sample(range(1, N), k)
    if not qi(Q, N):
        continue
    ch = np.exp(2j * np.pi * np.outer(np.arange(N), Q) / N)
    tot = 0
    for ep in itertools.product(U, repeat=k):
        t = ch * np.array(ep); p = t.sum(1); P = np.prod(1 + t.real, axis=1)
        err = max(err, abs(P.mean() - 1)); tot += (p.real * P).mean()
        assert np.abs(p).max() >= (p.real * P).mean() - 1e-12
    err = max(err, abs(tot / 4 ** k - k / 2)); done += 1
print("(e) Corollary 2, lower bound: 60 quasi-independent sets, largest error %.1e" % err)
