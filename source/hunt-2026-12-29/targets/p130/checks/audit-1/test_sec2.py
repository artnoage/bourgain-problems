import math, random, itertools
from series import *

rng = random.Random(20261230)
print("s =", S, " c_s =", CS, " beta_* =", BETA_STAR, " log2 beta_* =", math.log2(BETA_STAR))
print("check (2.12):", BETA_STAR ** S * math.exp(S), math.exp(S / 2) - 1, " 1/(e s) =", 1 / (math.e * S))

# ---- (2.3) and monotonicity
bad = 0
for _ in range(200000):
    N = 5
    W = Weight([10 ** rng.uniform(-3, 3) for _ in range(N)], [10 ** rng.uniform(-3, 3) for _ in range(N)])
    A = set(j for j in range(N) if rng.random() < .5)
    B = set(j for j in range(N) if rng.random() < .5)
    j = rng.randrange(N)
    if A:
        k = rng.choice(sorted(A))
        if W.W(A | B) > W.W(A) * W.rel(k, B) * (1 + 1e-12):
            bad += 1
        if abs(W.W(A) - W.W({k}) * W.rel(k, A)) > 1e-9 * W.W(A):
            bad += 1
    k = rng.choice(sorted(A | {j}))
    if W.rel(j, A | B) > W.rel(j, A) * W.rel(k, B) * (1 + 1e-12):
        bad += 1
print("(2.3) violations:", bad)

# ---- (2.4)
worst = 0
for _ in range(400):
    N = 3
    W = Weight([10 ** rng.uniform(0, 3) for _ in range(N)], [10 ** rng.uniform(0, 3) for _ in range(N)])
    f = rand_series(rng, N, 8, 2, 1.0)
    g = rand_series(rng, N, 8, 2, 1.0)
    k = rng.randrange(N)
    sg = rng.uniform(0, 2)
    worst = max(worst, comp(mul(f, g), W, k, sg) / (comp(f, W, k, sg) * comp(g, W, k, sg)))
print("(2.4) worst ratio (<=1 wanted):", worst)


def scale_to(f, W, k, sigma, target):
    c = comp(f, W, k, sigma)
    if c == 0:
        return f
    return scal(f, (target / c) ** (1 / S))


# ---- Lemma 1
w1 = w2 = w3 = w4 = 0
for trial in range(200):
    N = rng.choice([1, 2])
    I = [10 ** rng.uniform(-3, 0) for _ in range(N)]
    W = Weight([x ** (-S) for x in I], [2 ** rng.uniform(0, 6) for _ in range(N)])
    delta = rng.choice([1, .5, .1])
    sigma = rng.uniform(0, 1)
    u = [S * delta / 4 / CS * rng.choice([1, 1, .3]) for _ in range(N)]
    a = [scale_to(rand_series(rng, N, 2, 2, 1.0), W, k, sigma, u[k]) for k in range(N)]
    b = [scale_to(rand_series(rng, N, 2, 2, 1.0), W, k, sigma, u[k]) for k in range(N)]
    mu = (tuple(rng.randint(-2, 2) for _ in range(N)), tuple(rng.randint(0, 2) for _ in range(N)),
          tuple(rng.randint(0, 1) for _ in range(N)), 0)
    if not supp(mu):
        continue
    e = {mu: 1.0}
    g = substitute(e, a, b, qmax=3)
    dg = add(g, e, -1.0)
    A = supp(mu)
    j = rng.randrange(N)
    su = sum(u[k] for k in A)
    w1 = max(w1, glob(g, W, sigma) / (W.W(A) * math.exp(S * (sigma + delta / 4) * size(mu))))
    w2 = max(w2, comp(g, W, j, sigma) / (W.rel(j, A) * math.exp(S * (sigma + delta / 4) * size(mu))))
    bd = 4 * CS / (S * delta) * su * math.exp(S * (sigma + delta / 2) * size(mu))
    w3 = max(w3, glob(dg, W, sigma) / (bd * W.W(A)))
    w4 = max(w4, comp(dg, W, j, sigma) / (bd * W.rel(j, A)))
print("Lemma 1: worst ratios (2.7)glob, (2.7)comp, (2.8)glob, (2.8)comp (<=1 wanted):", w1, w2, w3, w4)

# ---- Lemma 2
c1 = S / (8 * 16 * CS)
print("explicit c_1 =", c1)
ra = rb = r10 = r11 = 0
for trial in range(30):
    N = rng.choice([1, 2])
    I = [10 ** rng.uniform(-3, 0) for _ in range(N)]
    W = Weight([x ** (-S) for x in I], [2 ** rng.uniform(0, 6) for _ in range(N)])
    delta = rng.choice([1, .5, .1])
    sigma = rng.uniform(0, 1)
    F = rand_series(rng, N, 2, 1, 1.0, real=True)
    if not F:
        continue
    m = max(loc(F, W, k, sigma + delta, I) for k in range(N))
    if m == 0:
        continue
    F = scal(F, (c1 * delta ** 2 / m) ** (1 / S))
    a, b = flow(F, I, 3)
    for k in range(N):
        lf = loc(F, W, k, sigma + delta, I)
        if lf > 0:
            ra = max(ra, comp(a[k], W, k, sigma) / (16 / delta * lf))
            rb = max(rb, comp(b[k], W, k, sigma) / (16 / delta * lf))
    G = rand_series(rng, N, 2, 1, 1.0)
    GG = substitute(G, a, b, qmax=3, maxt=3)
    r10 = max(r10, glob(GG, W, sigma) / glob(G, W, sigma + delta))
    d = add(GG, G, -1.0)
    C11 = 8 * CS / S * 16 * 8
    r11 = max(r11, glob(d, W, sigma) / (C11 * delta ** -3 * glob(F, W, sigma + delta) *
                                        max(loc(G, W, k, sigma + delta, I) for k in range(N))))
print("Lemma 2: worst ratios (2.9)a, (2.9)b, (2.10), (2.11) (<=1 wanted):", ra, rb, r10, r11)

# ---- Lemma 3
w = [0, 0, 0, 0]
for trial in range(2000):
    N = 3
    I = [10 ** rng.uniform(-3, 0) for _ in range(N)]
    W = Weight([x ** (-S) for x in I], [2 ** rng.uniform(0, 6) for _ in range(N)])
    sigma = rng.uniform(.5, 1)
    c, be = [], []
    for j in range(N):
        if rng.random() < .3:
            c.append(0.0), be.append(1.0)
        else:
            c.append(rng.choice([-1, 1, rng.uniform(-1, 1), 0.0])), be.append(BETA_STAR * rng.choice([1, 1, .5, 1e-3]))
    F = rand_series(rng, N, 4, 2, 1.0)
    Fc = {}
    for (l, m, al, n), v in F.items():
        for i in itertools.product(*[range(x + 1) for x in al]):
            co = v
            for j in range(N):
                co *= math.comb(al[j], i[j]) * (c[j] ** (al[j] - i[j])) * be[j] ** i[j]
            kk = (l, m, i, n)
            Fc[kk] = Fc.get(kk, 0) + co
    k = rng.randrange(N)
    w[0] = max(w[0], glob(Fc, W, sigma) / glob(F, W, sigma)) if glob(F, W, sigma) else w[0]
    if loc(F, W, k, sigma, I):
        w[1] = max(w[1], loc(Fc, W, k, sigma, I) / loc(F, W, k, sigma, I))
    w[2] = max(w[2], comp(Fc, W, k, sigma) / comp(F, W, k, sigma))
    # (b)
    f = {key: v for key, v in F.items()}
    f = {((0,) * N, (0,) * N, key[2], 0): v for key, v in f.items()}
    fc = {}
    for (l, m, al, n), v in f.items():
        for i in itertools.product(*[range(x + 1) for x in al]):
            if not any(i):
                continue
            co = v
            for j in range(N):
                co *= math.comb(al[j], i[j]) * (c[j] ** (al[j] - i[j])) * be[j] ** i[j]
            kk = (l, m, i, n)
            fc[kk] = fc.get(kk, 0) + co
    rhs = sum(abs(v) ** S * W.rel(k, supp(key)) * sum(key[2]) * math.exp(S * sigma * sum(key[2])) *
              max(be[j] ** S for j in range(N) if key[2][j]) for key, v in f.items() if any(key[2]))
    if rhs:
        w[3] = max(w[3], comp(fc, W, k, sigma) / rhs)
print("Lemma 3: worst ratios (a)glob,(a)loc,(a)comp,(b) (<=1 wanted):", w)
