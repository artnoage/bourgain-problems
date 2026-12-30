"""Eigenvectors of the two-particle operator in the box Q_N(0): decay away from the maximum (illustration only)."""
import numpy as np
import scipy.linalg as sla
from model import H_box, GOLD

N = 25
n = 2 * N + 1
r = np.arange(-N, N + 1)
X, Y = np.meshgrid(r, r, indexing="ij")
X = X.ravel()
Y = Y.ravel()
for lam in ((1.5, 1.5), (2.0, 2.0), (1.5, 2.0)):
    for th in ((0.0, 0.0), (0.123, 0.623), (0.31, 0.77)):
        for u in (0.0, 0.02):
            U = (lambda a, b: u * (a == b)) if u else None
            H = H_box(N, GOLD, th, lam, U)
            w, v = sla.eigh(H)
            rows = []
            for k in range(0, len(w), 3):
                a = np.abs(v[:, k])
                c = np.argmax(a)
                cx, cy = X[c], Y[c]
                if max(abs(cx), abs(cy)) > N - 16:
                    continue
                d = np.maximum(np.abs(X - cx), np.abs(Y - cy))
                m = a[(d >= 14) & (d <= 16)].max()
                rows.append((w[k], -np.log(m + 1e-300) / 15))
            rows = np.array(rows)
            far = np.abs(rows[:, 0]) >= 0.3
            near = ~far
            q = lambda x: "min %.3f med %.3f" % (x.min(), np.median(x)) if len(x) else "none"
            print("lam=%s th=%s u=%.2f  rate at distance 15: |E|>=0.3: %s | |E|<0.3: %s | log(lam_min)=%.3f"
                  % (lam, th, u, q(rows[far, 1]), q(rows[near, 1]), np.log(min(lam))), flush=True)
