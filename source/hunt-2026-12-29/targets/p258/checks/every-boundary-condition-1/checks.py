"""Checks of single inequalities (evidence only).
 A. weak type bound (*):  |{E in R: R_E(b) < eta/(3 sqrt2) ||P|| R_E(x)}| <= 16 eta,  P = A_b...A_{x+1}  (second derivation of Theorem 2.2)
 B. (E1) pointwise on a grid of energies, (E2) for the measure, for V = lambda mu^2, lambda mu, lambda liouville
 C. (2.2): |{R_E(b) <= delta R_E(a)}| <= 2 pi delta^2
"""
import numpy as np, math
rng = np.random.default_rng(1)

def mult(N):
    mu = np.ones(N + 1, int); li = np.ones(N + 1, int); comp = np.zeros(N + 1, bool)
    for p in range(2, N + 1):
        if comp[p]: continue
        comp[2 * p::p] = True
        mu[p::p] *= -1
        if p * p <= N: mu[p * p::p * p] = 0
        q = p
        while q <= N: li[q::q] *= -1; q *= p
    return mu, li

def orbit(V, E):
    """log R_E(n), n=0..N, for a vector E"""
    N = len(V) - 1
    a = np.ones_like(E); b = np.zeros_like(E); S = np.zeros_like(E); L = [S.copy()]
    for n in range(1, N + 1):
        a, b = (E - V[n]) * a - b, a
        r = np.hypot(a, b); a = a / r; b = b / r; S = S + np.log(r); L.append(S.copy())
    return np.array(L)

def lognorm(V, x, n, E):
    a = np.ones_like(E); b = np.zeros_like(E); c = np.zeros_like(E); d = np.ones_like(E); S = np.zeros_like(E)
    for i in range(1, n + 1):
        t = E - V[x + i]
        a, b, c, d = t * a - c, t * b - d, a, b
        r = np.sqrt(a * a + b * b + c * c + d * d); a, b, c, d = a / r, b / r, c / r, d / r; S = S + np.log(r)
    # operator norm of the normalised matrix (HS norm 1), det = exp(-2S)
    det = np.exp(-2 * S)
    return S + 0.5 * np.log((1 + np.sqrt(np.maximum(1 - 4 * det ** 2, 0))) / 2)

mu, li = mult(6000)
# A and C
Eg = np.linspace(-12, 12, 1_200_001); h = Eg[1] - Eg[0]
worst = 0; worstC = 0
for trial in range(40):
    b = int(rng.integers(2, 26)); x = int(rng.integers(0, b - 1))
    kind = trial % 4
    V = np.zeros(b + 1)
    V[1:] = [rng.uniform(-3, 3, b), rng.choice([-1.0, 1.0], b), 1.5 * mu[1:b + 1], 1.0 * li[1:b + 1]][kind]
    L = orbit(V, Eg); ln = lognorm(V, x, b - x, Eg)
    g = ln + L[x] - L[b]
    for eta in (0.5, 0.2, 0.1, 0.05, 0.02):
        m = h * np.count_nonzero(g > math.log(3 * math.sqrt(2) / eta)); worst = max(worst, m / (16 * eta))
    for dl in (0.7, 0.3, 0.1, 0.05):
        m = h * np.count_nonzero(L[b] <= math.log(dl) + L[x]); worstC = max(worstC, m / (2 * math.pi * dl ** 2))
print(f"A. largest ratio measure/(16 eta) in 40 random tests: {worst:.4f} (must be <= 1)")
print(f"C. largest ratio measure/(2 pi delta^2): {worstC:.4f} (must be <= 1)")
# sharper look at the weak type constant without the factor 3 sqrt2
# B
for name, V0 in (("mu^2", mu ** 2), ("mu", mu), ("liouville", li)):
    for lam in (1.0, 3.0):
        V = lam * V0[:3001].astype(float); N = 3000
        E = np.linspace(-2.5 - lam, 2.5 + lam, 4001); I = E[-1] - E[0]
        L = orbit(V, E); M = 1 + abs(E).max() + lam
        for n, eps in ((10, 0.3), (40, 0.1), (100, 0.05)):
            X = N - n + 1
            logs = np.zeros_like(E); Z = np.zeros_like(E)
            for x in range(0, X):
                Z += (L[x + 1:x + n + 1].min(axis=0) <= L[x] - eps * n)
            # sum of log||M_n(x,E)|| (vectorised over x for a subset of energies)
            sub = slice(0, None, 8); Es = E[sub]
            a = np.ones((X, len(Es))); b = np.zeros_like(a); c = np.zeros_like(a); d = np.ones_like(a); S = np.zeros_like(a)
            for i in range(1, n + 1):
                t = Es[None, :] - V[np.arange(X) + i][:, None]
                a, b, c, d = t * a - c, t * b - d, a, b
                r = np.sqrt(a * a + b * b + c * c + d * d); a, b, c, d = a / r, b / r, c / r, d / r; S += np.log(r)
            det = np.exp(-2 * S); ln = S + 0.5 * np.log((1 + np.sqrt(np.maximum(1 - 4 * det ** 2, 0))) / 2)
            rhs = ln.sum(axis=0) / n - N * (2 * eps + math.log(2 + n * M) / n) - 2 * math.log(M) * Z[sub] - 2 * n * math.log(M)
            slack = (L[N][sub] - rhs).min()
            rhs2 = ln.sum(axis=0) / n - eps * N - n * math.log(M)
            bad2 = np.count_nonzero(L[N][sub] < rhs2) / len(Es) * I
            meas = np.count_nonzero(Z > N * math.exp(-eps * n)) / len(E) * I
            print(f"B. {name:9s} lam={lam} n={n:3d} eps={eps}: min(lhs-rhs of (E1))={slack:9.2f} (>=0);  |{{Z>N e^(-eps n)}}|={meas:.3f} <= {2*math.pi*n*math.exp(-eps*n):.3f};"
                  f"  second form: measure {bad2:.3f}; mean Z/N={Z.mean()/N:.2e}")
