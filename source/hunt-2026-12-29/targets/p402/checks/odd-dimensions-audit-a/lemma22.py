# Lemma 2.2: is V_x*V_q/rho bounded?  Random and adversarial configurations (hill climbing on log ratio), float64 with
# mpmath re-evaluation of the best configurations.  R = 3.
import numpy as np, math, sys
import mpmath as mp
rng = np.random.default_rng(12345)
R = 3.0

def v(x):
    return np.concatenate([x, [x @ x, 1.0]])

def rho_V(X, Q):
    m = ((X[:, None, :] - Q[None, :, :]) ** 2).sum(-1)
    if m.min() < 1 / R**2: return None
    if (X**2).sum(1).max() > R**2 or (Q**2).sum(1).max() > R**2: return None
    r = np.abs(m * m[0, 0] / (m[:, :1] * m[:1, :]) - 1).max()
    A = np.array([v(x) for x in X]); B = np.array([v(q) for q in Q])
    Vx = np.prod(np.linalg.svd(A, compute_uv=False)); Vq = np.prod(np.linalg.svd(B, compute_uv=False))
    return r, Vx, Vq

def mp_eval(X, Q):
    mp.mp.dps = 60
    n = len(X); d = X.shape[1]
    X = [[mp.mpf(float(t)) for t in x] for x in X]; Q = [[mp.mpf(float(t)) for t in q] for q in Q]
    m = [[sum((a - b) ** 2 for a, b in zip(x, q)) for q in Q] for x in X]
    r = max(abs(m[i][j] * m[0][0] / (m[i][0] * m[0][j]) - 1) for i in range(n) for j in range(n))
    def vol(P):
        A = mp.matrix([[*p, sum(t * t for t in p), mp.mpf(1)] for p in P])
        return mp.sqrt(mp.det(A * A.T))
    return r, vol(X), vol(Q)

def random_conf(d, n):
    while True:
        X = rng.uniform(-R, R, (n, d)) * 0.7; Q = rng.uniform(-R, R, (n, d)) * 0.7
        if rho_V(X, Q): return X, Q

def linked_conf(d, n, s1, eps):
    # two "linked spheres" with constant distance: s1 + s2 = d-1; Sigma1 = unit s1-sphere in R^{s1+1}, Sigma2 = the
    # (d-1-s1)-plane orthogonal through the centre (|x-q|^2 = 1+|q|^2 depends on q only => cross ratios are 1)
    s2 = d - 1 - s1
    while True:
        X = np.zeros((n, d)); Q = np.zeros((n, d))
        G = rng.normal(size=(n, s1 + 1)); X[:, :s1 + 1] = G / np.linalg.norm(G, axis=1, keepdims=True)
        if s2 > 0: Q[:, s1 + 1:] = rng.uniform(-1.3, 1.3, (n, s2))
        X += eps * rng.normal(size=X.shape); Q += eps * rng.normal(size=Q.shape)
        if rho_V(X, Q): return X, Q

def climb(X, Q, it=6000):
    r, a, b = rho_V(X, Q); best = math.log(a * b / r); step = 0.1
    for k in range(it):
        s = step * 10 ** rng.uniform(-6, 0)
        mask = rng.random(X.shape) < 0.3; mask2 = rng.random(Q.shape) < 0.3
        X1 = X + s * rng.normal(size=X.shape) * mask; Q1 = Q + s * rng.normal(size=Q.shape) * mask2
        t = rho_V(X1, Q1)
        if t is None or t[0] < 1e-12: continue
        val = math.log(t[1] * t[2] / t[0]) if t[1] * t[2] > 0 else -1e9
        if val > best: X, Q, best = X1, Q1, val
    return X, Q, best

if __name__ == "__main__":
    for d in range(2, 8):
        p = (d + 1) // 2; n = p + 1; N = n + 1
        res = []
        for trial in range(6):
            X, Q = random_conf(d, N); X, Q, b = climb(X, Q); res.append((b, "rand", X, Q))
        for s1 in range(0, d):
            for eps in (1e-1, 1e-2, 1e-3, 1e-4):
                X, Q = linked_conf(d, N, s1, eps)
                b0 = rho_V(X, Q); start = b0[1] * b0[2] / b0[0]
                X, Q, b = climb(X, Q, 3000); res.append((b, f"linked s1={s1} eps={eps:g} start={start:.2g}", X, Q))
        res.sort(key=lambda t: -t[0])
        top = res[0]
        r, a, b = mp_eval(top[2], top[3])
        print(f"d={d} p={p} n={n}: max V_x V_q/rho = {math.exp(top[0]):.4g} ({top[1]}); mp check: rho={mp.nstr(r,5)} Vx={mp.nstr(a,5)} Vq={mp.nstr(b,5)} ratio={mp.nstr(a*b/r,6)}")
        # worst starting ratios of the near-degenerate configurations
        print("   sample of ratios after climbing:", ", ".join(f"{math.exp(t[0]):.3g}" for t in res[:12]))
        sys.stdout.flush()
