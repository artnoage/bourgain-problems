"""Numerical test of Lemma 2.7 (discrete inequality) of RESULT.md.

S = sum_{p,q} f(p) g(q) h(-p-q) rho(a p + q),   l2-norms <= 1.
1. S <= 1 for a != 0,1 (random + alternating maximisation).
2. Largest S under the constraint max_p f(p)^2 <= 1 - theta: must be < 1 - (theta/16)^4.
3. a = 0: the example of the text gives S -> 1 with spread f.
a = P/Q rational; p runs over Q*Z so that a p is an integer.
"""
import numpy as np
rng = np.random.default_rng(1)

def setup(aP, aQ, n):
    p = aQ*np.arange(n)
    q = np.arange(-n*max(1,abs(aP)), n*max(1,abs(aP))+1)
    PP, QQ = np.meshgrid(p, q, indexing='ij')
    H = -PP-QQ; R = (aP*PP)//aQ + QQ
    hmin, rmin = H.min(), R.min()
    return p, q, H-hmin, R-rmin, H.max()-hmin+1, R.max()-rmin+1

def cap(v, theta):
    """maximise <v,f> s.t. ||f||=1, f_i^2 <= 1-theta."""
    v = np.maximum(v, 0)
    nv = np.linalg.norm(v)
    if nv == 0: return v
    f = v/nv
    i = np.argmax(f)
    if f[i]**2 <= 1-theta: return f
    rest = f.copy(); rest[i] = 0
    nr = np.linalg.norm(rest)
    if nr == 0:
        j = (i+1) % len(f); rest[j] = 1; nr = 1
    g = rest/nr*np.sqrt(theta); g[i] = np.sqrt(1-theta)
    return g

def altmax(aP, aQ, n, theta=None, iters=300, restarts=40):
    p, q, H, R, nh, nr = setup(aP, aQ, n)
    best = 0; bf = None
    for _ in range(restarts):
        k = rng.integers(1, 6)
        f = rng.random(len(p))**k; g = rng.random(len(q))**(3*k); h = rng.random(nh)**k; r = rng.random(nr)**k
        for v in (f, g, h, r): v /= np.linalg.norm(v)
        S = 0
        for it in range(iters):
            f = (h[H]*r[R]) @ g
            f = cap(f, theta) if theta else f/np.linalg.norm(f)
            g = f @ (h[H]*r[R]); g /= np.linalg.norm(g)
            M = f[:, None]*g[None, :]
            h = np.bincount(H.ravel(), (M*r[R]).ravel(), minlength=nh); h /= np.linalg.norm(h)
            r = np.bincount(R.ravel(), (M*h[H]).ravel(), minlength=nr)
            S2 = np.linalg.norm(r); r /= S2
            if abs(S2-S) < 1e-13: break
            S = S2
        if S2 > best: best = S2; bf = (f.copy(), g.copy(), h.copy(), r.copy())
    return best, bf

for (aP, aQ) in [(2, 1), (-1, 1), (3, 1), (1, 2), (-1, 2), (3, 2), (10, 1), (11, 10)]:
    b, _ = altmax(aP, aQ, 8)
    out = [f"a={aP}/{aQ}: sup S={b:.6f}"]
    for th in (0.01, 0.05, 0.2, 0.5):
        bt, sol = altmax(aP, aQ, 8, theta=th, restarts=25)
        out.append(f"theta={th}: S<={bt:.5f} (loss/theta={(1-bt)/th:.3f})")
    print("; ".join(out))

# a = 0
for n in (5, 50, 500):
    f = np.ones(n)/np.sqrt(n)
    # g = rho = 2^{-1/2}(1_0+1_d); h(-p-q)
    h = np.ones(n+1)/np.sqrt(n+1)
    S = sum(f[p]*0.5*h[p+q] for p in range(n) for q in (0, 1))
    print("a=0, progression length", n, "S =", S)
