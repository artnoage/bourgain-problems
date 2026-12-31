"""Tests of (2.5), (2.6), the Cayley-Hamilton variant, and Lemma 2.3 with extreme boxes. Evidence only."""
import numpy as np
from scipy.spatial import ConvexHull, HalfspaceIntersection
rng = np.random.default_rng(7)

def hull(pts):
    pts = np.vstack([pts, -pts]); H = ConvexHull(pts)
    # facets a.x <= 1
    A = -H.equations[:, :-1]/H.equations[:, -1:]
    return pts[H.vertices], A, H.volume
def gauge(A, pts): return (pts @ A.T).max(axis=1)     # Minkowski functional of {a.x<=1}

w5 = 0
for t in range(6000):
    d = rng.integers(2, 5)
    scale = 10**rng.uniform(-3, 0, size=d)
    K = rng.normal(size=(rng.integers(d, 3*d), d))*scale
    if rng.random() < .3: K = np.array(np.meshgrid(*[[-1, 1]]*d)).reshape(d, -1).T*scale
    if rng.random() < .3: K = np.eye(d)*scale
    try:
        vK, aK, volK = hull(K)
        extra = rng.normal(size=(rng.integers(1, 3), d))*scale*10**rng.uniform(-1, 3)
        vZ, aZ, volZ = hull(np.vstack([vK, extra]))
    except Exception: continue
    lam = gauge(aK, vZ).max()
    w5 = max(w5, lam*volK/volZ/d)
print("(2.5): max of [min lambda: Z in lambda K]*|K|/(d|Z|) = %.4f  (<=1 : so C_d=d works)" % w5)

w6 = 0; wch = 0
for t in range(20000):
    d = rng.integers(2, 5)
    O = np.linalg.qr(rng.normal(size=(d, d)))[0]
    if rng.random() < .5:                   # close to a scalar or to a block rotation
        S = rng.normal(size=(d, d)); S = (S-S.T)*10**rng.uniform(-4, 0)
        O = np.linalg.solve(np.eye(d)+S, np.eye(d)-S)
    r0 = 10**rng.uniform(-5, -.3); h = (1+rng.choice([-1, 1])*r0)*O
    Z = rng.normal(size=(2*d, d))*10**rng.uniform(-4, 0, size=d)
    try: vZ, aZ, volZ = hull(Z)
    except Exception: continue
    L = max(1.0, gauge(aZ, vZ @ h.T).max())
    inv = np.linalg.inv(np.eye(d)-h)
    lam = gauge(aZ, vZ @ inv.T).max()
    w6 = max(w6, lam/((L+1)**(d-1)*r0**(-d)))
print("(2.6): max of [min lambda: (1-h)^{-1}Z in lambda Z]/((L+1)^{d-1} rho0^{-d}) = %.4f" % w6)

# Lemma 2.3, d=1,2, uniform and adversarial densities on boxes with side lengths in [rho,1]
w3 = 0
for t in range(1500):
    M = 10**rng.uniform(1, 2.2); rho = 1/M
    d = 2
    R = rho**rng.uniform(0, 1, size=2); S = rho**rng.uniform(0, 1, size=2)
    k = rng.integers(0, 3)
    if k == 1: R[1] = rho; S[0] = rho
    n = [int(np.clip(np.ceil(8*M*r), 4, 40*4)) for r in (*R, *S)]
    ax = lambda r, m: (np.arange(m)+.5)/m*2*r-r
    z = np.stack(np.meshgrid(ax(R[0], n[0]), ax(R[1], n[1]), indexing='ij'), -1).reshape(-1, 2)
    u = np.stack(np.meshgrid(ax(S[0], n[2]), ax(S[1], n[3]), indexing='ij'), -1).reshape(-1, 2)
    if len(z)*len(u) > 3e7: continue
    H = rng.normal(size=(2, 2)); 
    if rng.random() < .5: H = np.outer(rng.normal(size=2), rng.normal(size=2))+10**rng.uniform(-3, 0)*rng.normal(size=(2, 2))
    if rng.random() < .3: H = H*10**rng.uniform(-3, 0)
    H /= max(1, np.linalg.norm(H, 2))
    HB = max(abs(np.array([a*R[0], b*R[1]]) @ H @ np.array([c*S[0], e*S[1]])) for a in (1, -1) for b in (1, -1) for c in (1, -1) for e in (1, -1))
    K = np.exp(1j*M*(z @ H @ u.T))
    # largest singular value of the normalised kernel = sup over all densities with ||F1||^2=1/|B|, ||F2||^2=1/|B~|
    v = rng.normal(size=len(u))+0j
    for _ in range(30):
        a = K @ v; v = K.conj().T @ a; v /= np.linalg.norm(v)
    s = np.linalg.norm(K @ v)/np.sqrt(len(z)*len(u))
    w3 = max(w3, s*np.sqrt(1+M*HB))
print("Lemma 2.3 (d=2, worst density): max |I|(1+M|H|)^{1/2} = %.2f" % w3)
