"""phi=0: what are the eigenvectors with the smallest decay rate?  List all sites carrying > 1 % of the maximum,
their potential values, and the decay from the nearest of these sites."""
import numpy as np
from run5box import box
from numpy.linalg import eigh
OM = (np.sqrt(5) - 1) / 2
rng = np.random.default_rng(11)
L, margin = 14, 5
lam, f = 20, {0: 30.0, 1: 14, -1: -9}
rows = []
for trial in range(6):
    th = rng.random(); om = (OM if trial < 3 else (np.sqrt(2) - 1))
    H, n1, n2 = box(lam, th, 0.0, f, L, om)
    V = np.diag(H)
    e, U = eigh(H); A = np.abs(U); c = A.argmax(0)
    for j in np.where((np.abs(n1[c]) <= L - margin) & (np.abs(n2[c]) <= L - margin))[0]:
        a, b = n1[c[j]], n2[c[j]]
        d = np.minimum(np.maximum(abs(n1 - a), abs(n2 - b)), np.maximum(abs(n1 - b), abs(n2 - a)))
        far = d >= 4
        r = (-np.log(np.maximum(A[far, j], 1e-300) / A[c[j], j]) / (d[far] - 2)).min()
        S = np.where(A[:, j] > 0.05 * A[c[j], j])[0]
        dS = np.min(np.maximum(np.abs(n1[:, None] - n1[S][None, :]), np.abs(n2[:, None] - n2[S][None, :])), 1)
        fr = dS >= 3
        r2 = (-np.log(np.maximum(A[fr, j], 1e-300) / A[c[j], j]) / dS[fr]).min()
        rows.append((r, trial, e[j], [(int(n1[s]), int(n2[s]), round(float(A[s, j]), 3), round(float(V[s]), 4)) for s in S], r2, th))
rows.sort(key=lambda z: z[0])
for z in rows[:12]:
    print(f'rate {z[0]:.3f} trial {z[1]} E={z[2]:+.5f} multi-centre rate {z[4]:.2f} sites {z[3][:8]}')
print('min multi-centre rate over all eigenvectors', min(z[4] for z in rows), ' eigenvectors with > 6 large sites:', sum(len(z[3]) > 6 for z in rows))
