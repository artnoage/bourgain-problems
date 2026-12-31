"""Numerical plausibility tests (no part of any proof):
 (A) the mean square in (0.1) for a Fuchsian Schottky group, for groups with a generator that turns R by a right angle,
     and for near-Fuchsian groups, with a search over u (also mirror configurations);
 (B) the average of A_sigma in Lemma 5.1 (l1=l2=l3=1);
 (C) the law of |cos S| in (5.13)/(b2): P(|cos S| < eps)."""
import numpy as np, sys
rng = np.random.default_rng(0)

def gens(kind, r=0.93, eps=0.0):
    # poles / images on the real line; c = r^2 e^{i theta}
    P = [(-5.0, -3.0), (-1.0, 1.0), (3.0, 5.0)]
    th = {"fuchs": [0, 0, 0], "turn": [0, 0, np.pi/2], "turn2": [0, np.pi/2, np.pi/2], "near": [0, 0, eps]}[kind]
    out = []
    for (p, q), t in zip(P, th):
        k = r*r*np.exp(1j*t)
        # g(z) = q - k/(z-p)
        out.append((q, p, k)); out.append((p, q, k))   # g, g^{-1}
    return np.array(out, dtype=complex)

def apply(g, z): return g[..., 0]-g[..., 2]/(z-g[..., 1])
def deriv(g, z): return g[..., 2]/(z-g[..., 1])**2
INV = lambda j: j ^ 1

def delta_and_h(g, depth=6):
    """critical exponent by the transfer operator on cylinder points"""
    m = len(g)
    # points: one point in every cylinder of given depth
    pts = {(): None}
    words = [[j] for j in range(m)]
    Z = [g[j, 0] for j in range(m)]
    W = np.array([[j] for j in range(m)]); Zp = np.array([g[j, 0] for j in range(m)])
    for _ in range(depth-1):
        nW, nZ = [], []
        for j in range(m):
            ok = W[:, 0] != INV(j)
            nW.append(np.concatenate([np.full((ok.sum(), 1), j), W[ok]], axis=1)); nZ.append(apply(g[j], Zp[ok]))
        W = np.concatenate(nW); Zp = np.concatenate(nZ)
    first = W[:, 0]
    # L_s f(z) = sum_{j != inv(first(z))} |g_j'(z)|^s f(g_j z);  f constant on cylinders of depth `depth`
    code = {tuple(w): i for i, w in enumerate(W.tolist())}
    nxt = -np.ones((len(W), m), int); dv = np.zeros((len(W), m))
    for i, w in enumerate(W.tolist()):
        for j in range(m):
            if j != INV(w[0]):
                nxt[i, j] = code[tuple([j]+w[:-1])]; dv[i, j] = abs(deriv(g[j], Zp[i]))
    def rad(s):
        f = np.ones(len(W)); lam = 1
        for _ in range(60):
            h = np.zeros(len(W))
            for j in range(m):
                ok = nxt[:, j] >= 0
                h[ok] += dv[ok, j]**s*f[nxt[ok, j]]
            lam = h.max(); f = h/lam
        return lam
    lo, hi = 0.05, 1.95
    for _ in range(40):
        mid = (lo+hi)/2
        if rad(mid) > 1: lo = mid
        else: hi = mid
    s = (lo+hi)/2
    # eigenmeasure of the adjoint
    mu = np.ones(len(W))/len(W)
    for _ in range(80):
        nu = np.zeros(len(W))
        for j in range(m):
            ok = nxt[:, j] >= 0
            np.add.at(nu, nxt[ok, j], dv[ok, j]**s*mu[ok])
        mu = nu/nu.sum()
    m1 = np.array([mu[first == j].sum() for j in range(m)])
    return s, m1, W, Zp, mu

def atoms(g, s, m1, eps):
    """partition of the limit set into cylinders of diameter about eps: points and masses"""
    m = len(g)
    # words represented by the composed map (q,p,k); start: empty word
    pts, mass = [], []
    cur = [(np.array([[g[j, 0], g[j, 1], g[j, 2]]]), np.array([j])) for j in range(m)]
    G0 = np.concatenate([c[0] for c in cur]); last = np.concatenate([c[1] for c in cur])
    sample = []  # representative base points for each allowed next letter
    base = {j: g[j, 0] for j in range(m)}
    while len(G0):
        # mass of cylinder w = sum_{j != inv(last)} int_{D_j} |w'|^s dmu ~ sum_j |w'(q_j)|^s m1_j
        M = np.zeros(len(G0)); C = np.zeros(len(G0), complex)
        for j in range(m):
            ok = last != INV(j)
            d = np.abs(deriv(G0[ok], g[j, 0]))**s*m1[j]
            M[ok] += d; C[ok] += d*apply(G0[ok], g[j, 0])
        small = np.abs(G0[:, 2]) < eps
        pts.append(C[small]/M[small]); mass.append(M[small])
        G0, last = G0[~small], last[~small]
        nG, nl = [], []
        for j in range(m):
            ok = last != INV(j)
            a, b = G0[ok], g[j]
            q = a[:, 0]-a[:, 2]/(b[0]-a[:, 1]); p = b[1]-b[2]/(a[:, 1]-b[0]); k = a[:, 2]*b[2]/(b[0]-a[:, 1])**2
            nG.append(np.stack([q, p, k], 1)); nl.append(np.full(ok.sum(), j))
        G0 = np.concatenate(nG) if nG else np.zeros((0, 3)); last = np.concatenate(nl) if nl else np.zeros(0, int)
    pts = np.concatenate(pts); mass = np.concatenate(mass)
    return pts, mass/mass.sum()

def lhs(pts, mass, x, u, h, c1=0.4, nx=4000):
    X = x+u
    idx = np.arange(len(pts)) if len(pts) <= nx else rng.choice(len(pts), nx, p=mass)
    wx = mass[idx]/mass[idx].sum() if len(pts) <= nx else np.full(nx, 1/nx)
    y = pts
    def cut(d): return np.clip((np.abs(d)-2*c1)/c1, 0, 1)   # Lipschitz, zero for |d|<2c1
    ax = cut(X-y)
    base = (2/h)*np.log(np.maximum(np.abs(X-y), 1e-300))
    out = 0.0
    for lo in range(0, len(idx), 256):
        xp = pts[idx[lo:lo+256]][:, None]+u
        d = xp-y[None]
        ph = base[None]-(2/h)*np.log(np.maximum(np.abs(d), 1e-300))
        K = (np.exp(1j*ph)*ax[None]*cut(d)) @ mass
        out += (np.abs(K)**2*wx[lo:lo+256]).sum()
    return out

if __name__ == "__main__":
    for kind, e in [("fuchs", 0), ("turn", 0), ("turn2", 0), ("near", 0.03)]:
        g = gens(kind, eps=e)
        s, m1, W, Zp, mu = delta_and_h(g, 5)
        print(f"== {kind} eps={e}: delta ~ {s:.4f}")
        for h in [1e-1, 3e-2, 1e-2, 3e-3, 1e-3]:
            pts, mass = atoms(g, s, m1, h*0.15)
            best = 0; arg = None
            tests = []
            for _ in range(10):
                x = pts[rng.choice(len(pts), p=mass)]
                for u in [0, 0.7j, -0.7j, 1j, 0.5+0.5j, 0.05j, rng.uniform(-.7, .7)+1j*rng.uniform(-.7, .7)]:
                    tests.append((x, u))
            vals = [lhs(pts, mass, x, u, h, nx=1200) for x, u in tests]
            i = int(np.argmax(vals))
            print(f"  h={h:.0e}  atoms={len(pts):6d}  mean={np.mean(vals):.3e}  max={vals[i]:.3e}  at x={tests[i][0]:.3f}, u={tests[i][1]:.3f}")
            sys.stdout.flush()
