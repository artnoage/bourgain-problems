"""Step 3 of Proposition 2: vol K(g) <= vol K_0 for functions g_j of mean value 0 on H, and vol K_0 <= e^{-4n} vol B.

(a) p = 2, real coefficients (real dimension n): K_R(g0,g2) = {q real in C_A : q <= t + g0, -q <= t + g2}.
(b) p = 3, complex coefficients (real dimension 2n), the full set K(g0,g1,g2,g3) of the note.
Volumes with qhull (HalfspaceIntersection + ConvexHull); not a proof, only a test of (3.5).
"""
import itertools
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import HalfspaceIntersection, ConvexHull

rng = np.random.default_rng(2)


def volume(A, b):
    """volume of {x : A x <= b}; 0 if empty or lower dimensional"""
    d = A.shape[1]
    norm = np.linalg.norm(A, axis=1)
    r = linprog(np.r_[np.zeros(d), -1.0], A_ub=np.c_[A, norm], b_ub=b, bounds=[(None, None)] * d + [(None, 1e6)], method="highs")
    if r.status != 0 or r.x[-1] <= 1e-9:
        return 0.0
    hs = HalfspaceIntersection(np.c_[A, -b], r.x[:-1])
    return ConvexHull(hs.intersections).volume


def group(p, m):
    pts = np.array(list(itertools.product(range(p), repeat=m)))
    w = np.exp(2j * np.pi / p)
    return w ** ((pts @ pts.T) % p), pts


t = 1.0
worst = 0.0
cnt = pos = 0
for m in (2, 3):
    X, pts = group(2, m)
    X = X.real
    N = 2 ** m
    for n in range(2, min(5, N)):
        for trial in range(60):
            A = rng.choice(np.arange(1, N), size=n, replace=False)
            M = np.vstack([X[A].T, -X[A].T])
            V0 = volume(M, np.full(2 * N, t))
            scale = rng.choice([0.2, 0.7, 1.5, 3.0])
            g0 = rng.normal(size=N) * scale
            g2 = rng.normal(size=N) * scale
            g0 -= g0.mean()
            g2 -= g2.mean()
            V = volume(M, np.r_[t + g0, t + g2])
            worst = max(worst, V / V0)
            cnt += 1
            pos += V > 0
print("(a) F_2, real: tests", cnt, "nonempty", pos, "max vol K / vol K0 =", worst)

worst = 0.0
cnt = pos = 0
for (p, m) in ((3, 1), (3, 2)):
    X, pts = group(p, m)
    N = p ** m
    for n in (1, 2):
        for trial in range(60):
            A = rng.choice(np.arange(1, N), size=n, replace=False)
            rows = []
            for j in range(4):
                Y = (1j ** j) * X[A].T  # N x n ; Re(Y (u+iv)) = Re Y u - Im Y v
                rows.append(np.c_[Y.real, -Y.imag])
            M = np.vstack(rows)
            V0 = volume(M, np.full(4 * N, t))
            scale = rng.choice([0.2, 0.7, 1.5, 3.0])
            g = rng.normal(size=(4, N)) * scale
            g -= g.mean(axis=1, keepdims=True)
            V = volume(M, (t + g).ravel())
            worst = max(worst, V / V0)
            cnt += 1
            pos += V > 0
print("(b) F_3, complex: tests", cnt, "nonempty", pos, "max vol K / vol K0 =", worst)

# control: without the hypothesis "mean value 0" the inequality is false
X, pts = group(2, 2)
X = X.real
A = [1, 2]
M = np.vstack([X[A].T, -X[A].T])
print("control, g = +0.3 constant (mean not 0): ratio", volume(M, np.full(8, 1.3)) / volume(M, np.full(8, 1.0)), "> 1, as expected")
print("numerical inequality 4 - log 4 =", 4 - np.log(4), "> 2")
