"""[P] 2.2, 2.3 and [R] Lemma 5, (5.4), Lemma 6 for curves that are NOT graphs (loops, back-tracking inside the allowed deviation).
A strand is a polygon gamma:[0,L]->R^2 close to a line: |gamma(t)-(v+t m)| <= dev for t in the central interval (that is all that flatness
gives), otherwise arbitrary; loops and back-tracking of size about dev are put in on purpose."""
import math, random, sys
import numpy as np
def strand(rng, v, phi, a, b, dev, npts):
    """polygon with the parameter t in [a,b]; |gamma(t)-(v+t m)| <= dev at vertices and so everywhere"""
    m = np.array([math.cos(phi), math.sin(phi)]); t = np.sort(np.array([a, b]+[rng.uniform(a, b) for _ in range(npts)]))
    r = np.array([rng.uniform(0, dev) if rng.random() < .3 else dev for _ in t]); al = np.array([rng.uniform(0, 2*math.pi) for _ in t])
    return t, np.array(v)+np.outer(t, m)+np.stack([r*np.cos(al), r*np.sin(al)], 1)
def cross(P, Q):
    """first pair of segments that meet (exact enough for generic data)"""
    A, B = P[:-1], P[1:]; C, D = Q[:-1], Q[1:]
    def o(a, b, c): return (b[..., 0]-a[..., 0])*(c[..., 1]-a[..., 1])-(b[..., 1]-a[..., 1])*(c[..., 0]-a[..., 0])
    A_, B_ = A[:, None], B[:, None]; C_, D_ = C[None], D[None]
    M = (o(A_, B_, C_)*o(A_, B_, D_) <= 0) & (o(C_, D_, A_)*o(C_, D_, B_) <= 0)
    return M
rng = random.Random(int(sys.argv[1])); bad = 0; cnt = 0; far = 0; nong = 0
for trial in range(int(sys.argv[2])):
    # Lemma 6 of [R] / Lemma 2.4 of [P]: angle psi >= 1/20 between the lines (as undirected lines), scale R, |x(p)-x(q)| <= R/100-type bounds
    psi = rng.choice([1/20, rng.uniform(1/20, math.pi/2)]); R = 1.0; sgn = rng.choice([1, -1])
    phi = rng.uniform(0, 2*math.pi); psi2 = phi+sgn*psi+rng.choice([0, math.pi])
    dev = R/100; L = 100.0
    off = rng.uniform(0, 2*math.pi); dist = rng.uniform(0, 1.0)
    v = np.array([0., 0.]); w = v+dist*np.array([math.cos(off), math.sin(off)])
    n = rng.choice([200, 2000]); t1, g1 = strand(rng, v, phi, -L/2, L/2, dev*rng.choice([1, 10]), n); t2, g2 = strand(rng, w, psi2, -L/2, L/2, dev*rng.choice([1, 10]), n)
    M = cross(g1, g2); cnt += 1
    d = np.diff(g1 @ np.array([math.cos(phi), math.sin(phi)])); nong += (d < 0).any()
    if not M.any(): bad += 1; print('NO CROSSING', trial, psi, dist)
    else:
        i, j = np.nonzero(M); far = max(far, float(np.max(np.abs(t1[i]))), float(np.max(np.abs(t2[j]))))
print('RESULT crossing: trials', cnt, 'no crossing', bad, 'largest |parameter| of a crossing', far, 'curves with back-tracking', nong)
