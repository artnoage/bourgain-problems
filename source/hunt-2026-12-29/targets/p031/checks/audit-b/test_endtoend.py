#!/usr/bin/env python3
"""End-to-end sanity checks of the construction (floating point, not proof).
A. Section 6 on G = T^2 / T^3 (homogeneous polynomials on the polydisc): kernel K, norms, greedy version of Lemma 5, resulting l_infty system.
B. H_k on the ball B_2, B_3: L^1 norm of the reproducing kernel against 2^(m-1) and the closed formula.
C. Lemma 10 counting inequality on random examples.
"""
import numpy as np, math, itertools, random
from math import comb, gamma

rng = np.random.default_rng(5); random.seed(5)

def h_I(x, p):
    r = 2.0**(p-1); c = 3*r
    D = lambda rho, u: np.maximum(0, 1-np.abs(u)/rho)
    return 2*D(2*r, x-c)-D(r, x-c)

def lemma5(Tabs, T, n, B, eta, cols_weight, label):
    """T: matrix T[z,zeta] on a grid with uniform measure; greedy choice of theta_j, A_j ; returns best system"""
    G = T.shape[0]
    t = eta*n/(2*B); U = Tabs > t
    beta = eta/(2*B)
    m1 = (Tabs*U).mean(axis=1).min()
    N = 1+int(eta*n/(4*B*B))
    V = np.zeros(G, bool); th = []; A = []
    for j in range(N):
        val = (Tabs*(U & ~V[None, :])).mean(axis=1)
        k = int(val.argmax())
        if val[k] < beta/2: raise RuntimeError("greedy step failed: contradiction to Lemma 5")
        th.append(k); A.append(U[k] & ~V); V |= U[k]
    X = []
    for k, a in zip(th, A):
        om = np.where(Tabs[k] > 0, np.conj(T[k])/np.maximum(Tabs[k], 1e-300), 0)
        X.append((T*(a*om)[None, :]).mean(axis=1))
    X = np.array(X)             # x_k(z)
    S = np.abs(X).sum(axis=0).max()
    diag = np.array([X[i, th[i]].real for i in range(N)])
    # selection: greedy removal until off-diagonal row sums <= kappa/2
    kap = diag.min(); R = list(range(N)); M = np.abs(X[:, th])   # M[l,k] = |x_l(theta_k)|
    while True:
        sub = M[np.ix_(R, R)]; off = sub.sum(axis=0)-np.diag(sub); w = int(off.argmax())
        if off[w] <= kap/2: break
        # remove the element l that contributes most to all bad rows
        contrib = (sub-np.diag(np.diag(sub))).sum(axis=1)+(sub-np.diag(np.diag(sub))).sum(axis=0); R.pop(int(contrib.argmax()))
    d = S/(kap/2)
    print(f"  {label}: n={n}, B={B:.2f}, eta={eta:.3f}, (2.1) min={m1:.3f}>=beta={beta:.3f}, N={N}, kappa={kap:.3f}, sup sum|x_k|={S:.2f}<=B, "
          f"|R'|={len(R)}, distance <= {d:.1f}; text guarantees dim >= {eta**3*n/(2048*B**6):.2e}, d <= {16*B*B/eta:.0f}")

print("A1. E_N in A(D^2): exponents a+b=N  (as span{e^{ijs}, 0<=j<=N}); q = 1 (projection)")
for N in (15, 40, 100):
    j = np.arange(N+1)
    # both coordinates localized: choose p, p' with most points
    best = max(((p, q) for p in range(0, 9) for q in range(0, 9)), key=lambda pq: ((2**pq[0] <= j) & (j < 2**(pq[0]+1)) & (2**pq[1] <= N-j) & (N-j < 2**(pq[1]+1))).sum())
    p, q = best
    coef = h_I(j, p)*h_I(N-j, q)
    loc = ((2**p <= j) & (j < 2**(p+1)) & (2**q <= N-j) & (N-j < 2**(q+1))).sum()
    G = 1024 if N <= 40 else 1536
    s = 2*np.pi*np.arange(G)/G
    K = (np.exp(1j*np.outer(s, j))*coef).sum(axis=1)
    B = np.abs(K).mean(); L2 = (np.abs(K)**2).mean()
    print(f"  N={N}: ||K||_1={B:.3f} (<= 9), ||K||_2^2={L2:.1f} >= localized points {loc}, ||K||_inf={np.abs(K).max():.1f} <= {N+1}")
    T = K[(np.arange(G)[:, None]-np.arange(G)[None, :]) % G]
    B = max(1.0, B); lemma5(np.abs(T), T, N+1, B, min(1.0, L2/(N+1)), None, f"Lemma 5, N={N}")

print("A2. homogeneous polynomials of degree N in A(D^3): exponents a+b+c=N")
for N in (6, 9):
    ex = [(a, b, N-a-b) for a in range(N+1) for b in range(N+1-a)]
    ex = np.array(ex)
    best = max(itertools.product(range(0, 4), repeat=3), key=lambda P: np.all([(2**P[i] <= ex[:, i]) & (ex[:, i] < 2**(P[i]+1)) for i in range(3)], axis=0).sum())
    coef = np.prod([h_I(ex[:, i], best[i]) for i in range(3)], axis=0)
    g = 48; s = 2*np.pi*np.arange(g)/g
    X = np.array([(u, v) for u in s for v in s])
    K = (np.exp(1j*(X @ ex[:, :2].T))*coef).sum(axis=1).reshape(g, g)
    B = np.abs(K).mean(); L2 = (np.abs(K)**2).mean(); n = len(ex)
    I = np.array(list(itertools.product(range(g), repeat=2)))
    T = K[(I[:, None, 0]-I[None, :, 0]) % g, (I[:, None, 1]-I[None, :, 1]) % g]
    print(f"  N={N}: ||K||_1={B:.3f} (<= 27), ||K||_2^2={L2:.1f}, n={n}")
    lemma5(np.abs(T), T, n, max(1.0, B), min(1.0, L2/n), None, f"Lemma 5, N={N}")

print("B. int_{S_m} |K_k(z,zeta)| dsigma = Gamma(m+k)Gamma(1+k/2)/(Gamma(1+k)Gamma(m+k/2)) <= 2^(m-1)")
from mpmath import mp, mpf, quad, gamma as mg
mp.dps = 20
for m in (2, 3, 4):
    row = []
    for k in (1, 2, 5, 20, 100):
        closed = mg(m+k)*mg(1+mpf(k)/2)/(mg(1+k)*mg(m+mpf(k)/2))
        num = comb(k+m-1, m-1)*(m-1)*quad(lambda t: t**(mpf(k)/2)*(1-t)**(m-2), [0, 0.5, 1])
        assert abs(closed-num) < 1e-8 and closed <= 2**(m-1)
        row.append(f"{float(closed):.4f}")
    print(f"  m={m}: k=1,2,5,20,100 -> {row}, bound {2**(m-1)}")

print("C. counting in Lemma 10 and in the second derivation (exact, random sets)")
bad = 0; worst = 0; worst2 = 0
for trial in range(300):
    dim = random.choice([1, 2]); size = random.randint(3, 14)
    S = set()
    while len(S) < size: S.add(tuple(random.randint(0, random.choice([3, 20, 60])) for _ in range(dim)))
    S = list(S); Tset = random.sample(S, random.randint(2, size)); n = len(S)
    l = (lambda g: g[0]) if dim == 1 or random.random() < .5 else (lambda g: g[0]+2*g[1])
    s = 3 if size > 9 else random.choice([3, 5])
    SS = set(S)
    cls = lambda x: -10**9 if x == 0 else math.floor(math.log2(x)+1e-12)
    cnt = {}
    for g in Tset: cnt[cls(l(g))] = cnt.get(cls(l(g)), 0)+1
    eps0n = max(cnt.values())
    R = 0; Rs = 0
    for tup in itertools.product(Tset, repeat=s):
        t0 = tuple(sum((-1)**i*tup[i][k] for i in range(s)) for k in range(dim))
        if t0 in SS:
            R += 1
            lv = [l(g) for g in tup]
            if all(lv[i] >= lv[i+1] for i in range(s-1)): Rs += 1
    r = (s+1)//2
    bound = (s+1)**2*len(S)*(2+2*math.log2(r))*eps0n*len(Tset)**(s-2)
    bound2 = 4*eps0n*n*len(Tset)**(s-2)
    worst = max(worst, R/bound); worst2 = max(worst2, Rs/bound2)
    if R > bound or Rs > bound2: bad += 1
print(f"  violations: {bad}; max |R|/bound (text) = {worst:.4f}; max N_s/(4 eps_0 n^2 |T|^(s-2)) (second derivation) = {worst2:.4f}")
