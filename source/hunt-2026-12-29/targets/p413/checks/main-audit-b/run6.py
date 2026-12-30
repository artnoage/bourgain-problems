"""phi=0: exchange symmetry pairs the sites (a,b),(b,a).  Decay measured from the nearest of the two centres."""
import numpy as np
from run5box import box
from numpy.linalg import eigh
OM = (np.sqrt(5) - 1) / 2
rng = np.random.default_rng(11)
L, margin = 14, 5
lam, f = 20, {0: 30.0, 1: 14, -1: -9}
worst, cnt, two = 9, 0, 0
for trial in range(6):
    th = rng.random(); om = (OM if trial < 3 else (np.sqrt(2) - 1))
    H, n1, n2 = box(lam, th, 0.0, f, L, om)
    e, U = eigh(H); A = np.abs(U); c = A.argmax(0)
    for j in np.where((np.abs(n1[c]) <= L - margin) & (np.abs(n2[c]) <= L - margin))[0]:
        a, b = n1[c[j]], n2[c[j]]
        d = np.minimum(np.maximum(abs(n1 - a), abs(n2 - b)), np.maximum(abs(n1 - b), abs(n2 - a)))
        far = d >= 4
        r = (-np.log(np.maximum(A[far, j], 1e-300) / A[c[j], j]) / (d[far] - 2)).min()
        worst = min(worst, r); cnt += 1
        m = np.where((n1 == b) & (n2 == a))[0][0]
        two += (a != b) and A[m, j] > 0.1 * A[c[j], j]
print(f'phi=0: {cnt} eigenvectors, {two} with two mirror centres of comparable size; min decay rate from the nearest centre {worst:.3f}')
