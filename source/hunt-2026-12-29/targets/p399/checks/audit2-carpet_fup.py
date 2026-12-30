# Sanity test of the FUP for a limit set with infinitely many full round circles:
# reflection group of the regular truncated tetrahedron with dihedral angles pi/7
# (convex cocompact, Lambda = round Sierpinski carpet, complement = orbit of 4 round discs).
# X = Lambda(h). Norm of 1_{X cap Q1} B_h 1_{X cap Q2}, kernel (2 pi h)^{-1}|x-y|^{2i/h}.  Floating point, illustration only.
import numpy as np, math, sys
from collections import deque
rng = np.random.default_rng(0)
m = 7
c = math.cos(math.pi / m)
r = 1.0; d = math.sqrt(2 / 3 * (1 + c)) * r; a = r * (-c + math.sqrt(c * c + (2 * c - 1) / 3)); R = math.sqrt(d * d - r * r)
sc = 1 / R; r *= sc; d *= sc; a *= sc; R = 1.0
# circles as vectors (A,B,C,D): A(x^2+y^2)-2Bx-2Cy+D=0 with B^2+C^2-AD=1
def vec(z, rad): return np.array([1 / rad, z.real / rad, z.imag / rad, (abs(z) ** 2 - rad ** 2) / rad])
J = np.array([[0, 0, 0, -.5], [0, 1, 0, 0], [0, 0, 1, 0], [-.5, 0, 0, 0]])
faces = [vec(0j, a)] + [vec(d * np.exp(2j * math.pi * k / 3), r) for k in range(3)]
Gram = np.array([[u @ J @ v for v in faces] for u in faces]); print(np.round(Gram, 6))
# discs orthogonal to three faces
discs = []
for k in range(4):
    M = np.array([faces[j] @ J for j in range(4) if j != k]); _, _, vh = np.linalg.svd(M); v = vh[-1]; v = v / math.sqrt(v @ J @ v)
    discs.append(v if v[0] > 0 else -v)
refl = [np.eye(4) - 2 * np.outer(f, f @ J) for f in faces]
def orbit(rmin):
    seen = {}; q = deque(discs); out = []
    for v in discs: seen[tuple(np.round(v if v[0] > 0 else -v, 5))] = 1
    while q:
        v = q.popleft(); out.append(v)
        for S in refl:
            w = S @ v
            if w[0] < 0: w = -w
            if w[0] <= 1e-9 or 1 / w[0] < rmin: continue
            key = tuple(np.round(w, 5))
            if key not in seen: seen[key] = 1; q.append(w)
    return np.array(out)
def norm_op(x, y, h, step, it=40):
    n1, n2 = len(x), len(y); T = 2 / h
    K = np.empty((n1, n2), np.complex64)
    for i in range(0, n1, 512):
        K[i:i + 512] = np.exp(1j * T * np.log(np.abs(x[i:i + 512, None] - y[None, :])))
    K *= step * step / (2 * np.pi * h)
    v = (rng.normal(size=n2) + 1j * rng.normal(size=n2)).astype(np.complex64); v /= np.linalg.norm(v); s = 0
    for _ in range(it):
        u = K @ v; v = np.conj(np.conj(u) @ K); s = np.linalg.norm(v); v /= s
    return math.sqrt(s)
Q1 = (-0.75, -0.2); Q2 = (0.35, -0.2); side = 0.4
res = []
for h in [1/50, 1/100, 1/200, 1/400, 1/600]:
    orb = orbit(h * .8); cen = (orb[:, 1] + 1j * orb[:, 2]) / orb[:, 0]; rad = 1 / orb[:, 0]
    step = h
    def cells(Q):
        g = np.arange(int(side / step)) * step + step / 2
        z = (Q[0] + g[None, :] + 1j * (Q[1] + g[:, None])).ravel(); keep = np.abs(z) <= 1 + h
        for ce, ra in zip(cen, rad):
            if abs(ce) < 1e-9 and abs(ra - 1) < 1e-9: continue
            keep &= ~(np.abs(z - ce) < ra - h)
        return z[keep], len(z)
    x, n1 = cells(Q1); y, n2 = cells(Q2)
    s = norm_op(x, y, h, step); full = None
    res.append((h, s)); print('h=1/%d discs=%d cells %d/%d and %d/%d norm=%.4f' % (round(1 / h), len(orb), len(x), n1, len(y), n2, s), end='')
    if len(res) > 1: print('  local exponent %.3f' % (math.log(res[-2][1] / s) / math.log(res[-2][0] / h)), end='')
    print(); sys.stdout.flush()
