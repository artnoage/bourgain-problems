"""Lemma 5 on random finite probability spaces (non-uniform sigma), random complex kernels with |T(z,w)|=|T(w,z)| (NOT hermitian: random
phases), every inequality of the proof checked, the expectations computed exactly (no sampling)."""
import numpy as np, itertools, math
rng = np.random.default_rng(2)
stats = []
for trial in range(400):
    L = int(rng.integers(60, 500)); s = rng.random(L) ** rng.integers(0, 3) + .05; s /= s.sum()
    # modulus: symmetric; mixture of a band and a random sparse symmetric part, plus small noise
    pos = np.cumsum(s) - s / 2; width = rng.uniform(.5, 6) / L
    D = np.abs(pos[:, None] - pos[None, :]); D = np.minimum(D, 1 - D)
    A = np.exp(-(D / width) ** rng.integers(1, 4)) / width
    if rng.random() < .5:
        P = rng.random((L, L)) < 1.5 / L; P = P | P.T; A = A + P * (1 / width) * rng.uniform(.2, 1)
    A = A + .2 * rng.random((1,)) ; A = (A + A.T) / 2
    T = A * np.exp(2j * np.pi * rng.random((L, L)))                    # E := column span, dim <= L; (i) holds
    if rng.random() < .3: T = A.astype(complex)
    aT = np.abs(T); assert np.allclose(aT, aT.T)
    int1 = aT @ s; int2 = aT ** 2 @ s; sup = aT.max()
    B = max(1.0, int1.max()); n = max(1.0, sup / B); eta = min(1.0, int2.min() / n)      # hypotheses (ii)-(iv) hold with these numbers
    t = eta * n / (2 * B); beta = eta / (2 * B); U = aT > t
    assert ((aT ** 2 * ~U) @ s <= t * B + 1e-12).all()
    assert ((aT * U) @ s >= beta - 1e-12).all()                                           # (2.1)
    assert (U @ s <= 2 * B * B / (eta * n) + 1e-12).all() and (s @ U <= 2 * B * B / (eta * n) + 1e-12).all()   # (2.2)
    N = 1 + math.floor(eta * n / (4 * B * B))
    su = s @ U                                                                            # sigma{z: zeta in U_z}
    exact = ((s @ (aT * U)) * (1 - su) ** (N - 1) * s).sum()                              # E int_{A_k}|T(theta_k,.)|
    assert exact >= beta / 2 - 1e-12
    # choose thetas with sum >= N beta/2 (exists since the mean is); take a random draw satisfying it
    for _ in range(2000):
        th = rng.choice(L, N, p=s); Uth = U[th]; cov = Uth.sum(0); Ak = Uth & (cov == 1)
        val = (aT[th] * Ak) @ s
        if val.sum() >= N * beta / 2: break
    else: raise SystemExit("no draw found")
    kap = beta / 4; K = np.flatnonzero(val >= kap); assert len(K) >= N * beta / (4 * B) - 1e-12 and val.max() <= B + 1e-12
    X = []
    for k in K:
        om = np.conj(T[th[k]]) / np.abs(T[th[k]]); X.append((T * (Ak[k] * om * s)[None, :]).sum(1))      # x_k(z)
    X = np.array(X)
    assert np.allclose([X[i][th[k]] for i, k in enumerate(K)], val[K]) and np.abs(X).sum(0).max() <= B + 1e-9                    # (2.3)
    # x_k in E = span of the columns T(.,zeta): it is a combination of columns by construction
    G = np.abs(X[:, th[K]]); np.fill_diagonal(G, 0); p = kap / (4 * B)
    # exact P(sum_{l in R,l!=k}|x_l(theta_k)|>kappa/2) for small K, Markov bound always
    assert (2 / kap * p * G.sum(0) <= .5 + 1e-12).all()
    if len(K) <= 12:
        tot = 0
        for i in range(len(K)):
            oth = [G[l, i] for l in range(len(K)) if l != i]; pr = 0
            for b in itertools.product((0, 1), repeat=len(oth)):
                if sum(x for x, y in zip(oth, b) if y) <= kap / 2: pr += p ** sum(b) * (1 - p) ** (len(oth) - sum(b))
            tot += p * pr
        assert tot >= p * len(K) / 2 - 1e-15
    # an R' as in the text exists: greedy deterministic search, then the final inequality on random coefficients
    R = []
    for i in range(len(K)):
        C = R + [i]
        if all(G[np.ix_(C, [j])].sum() <= kap / 2 for j in C): R = C
    assert len(R) >= p * len(K) / 2
    for _ in range(20):
        c = rng.normal(size=len(R)) + 1j * rng.normal(size=len(R)); v = np.abs(c @ X[R]).max(); mc = np.abs(c).max()
        assert kap / 2 * mc - 1e-9 <= v <= B * mc + 1e-9
    assert len(R) >= eta ** 3 * n / (2048 * B ** 6)
    stats.append((L, n, B, eta, N, len(K), len(R)))
a = np.array(stats)
print("Lemma 5: all inequalities true in", len(stats), "random finite cases;  ranges: n %.1f..%.1f, B %.2f..%.2f, eta %.3f..%.3f, N %d..%d, |K| %d..%d, |R'| %d..%d"
      % (a[:, 1].min(), a[:, 1].max(), a[:, 2].min(), a[:, 2].max(), a[:, 3].min(), a[:, 3].max(), a[:, 4].min(), a[:, 4].max(), a[:, 5].min(), a[:, 5].max(), a[:, 6].min(), a[:, 6].max()))
