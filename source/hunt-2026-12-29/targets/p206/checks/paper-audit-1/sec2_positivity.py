"""Lemma 2.3 (positivity uniform in N): smallest eigenvalue of w -> P_V(theta w) on Z/N1 cosets, for growing N1.
 A = { s mod N1 : s mod P not in R  or |s|_{N1} <= L }.   theta = function on the coset (t0 + i/N1), y = N t0 fixed.
Case |R| >= 2 nu (hypothesis), and cases nu <= |R| < 2 nu (hypothesis violated)."""
import numpy as np
from numpy.linalg import eigvalsh
def mineig(theta, P, R, L):
    N = len(theta); s = np.arange(N); ab = np.minimum(s, N - s)
    A = np.where(~np.isin(s % P, R) | (ab <= L))[0]
    th = np.fft.fft(theta) / N               # Fourier coefficients
    M = th[(A[:, None] - A[None, :]) % N]     # Toeplitz-like matrix of the compression
    return eigvalsh(M)[0], len(A)
def dist(x): x = np.mod(x, 1); return np.minimum(x, 1 - x)
def smooth_theta(t, centers, r, w):
    d = np.min([dist(t - c) for c in centers], axis=0)
    return np.clip((d - r) / w, 0, 1) ** 2
if __name__ == "__main__":
    P = 27
    R = np.arange(11, 17)            # R_e^- for P=27: 3P/8<r<5P/8 , length 6
    rng = np.random.default_rng(0)
    print('P=27, |R|=6')
    for name, centers in [('nu=1', [0.013]), ('nu=2', [0.013, 0.013 + 5 / 27 + 0.001]), ('nu=3', [0.013, 0.013 + 5 / 27 + .001, .013 + 9 / 27 - .001]),
                          ('nu=3 adjacent', [0.013, 0.013 + 1 / 27, .013 + 2 / 27]),
                          ('nu=4 (hyp. violated)', [0.013, 0.013 + 1 / 27, .013 + 2 / 27, .013 + 3 / 27]),
                          ('nu=6 (hyp. violated)', [0.013 + j / 27 for j in range(6)])]:
        for L in (0, 3, 14):
            row = []
            for N1 in (27, 81, 243, 729, 1458):
                best = 9
                for t0 in np.linspace(0, 1 / N1, 7)[:-1]:
                    t = t0 + np.arange(N1) / N1
                    best = min(best, mineig(smooth_theta(t, centers, 0.004, 0.02), P, R, L)[0])
                row.append(best)
            print(f'{name:22s} L={L:2d}', ' '.join(f'{x:.3e}' for x in row))
