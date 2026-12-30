"""Sanity check of Theorem 1 / Remarks (2),(3): eigenvectors of the 2D box operator (normalised by lambda).
Decay measure: for each eigenvector the smallest rate g such that |psi(n)| <= e^{-g(|n-c|-3)} , c = maximum."""
import numpy as np
from numpy.linalg import eigh
OM = (np.sqrt(5) - 1) / 2

def box(lam, th1, phi, f, L, om=OM):
    n = np.arange(-L, L + 1); N = len(n)
    n1, n2 = np.meshgrid(n, n, indexing='ij')
    V = np.cos(2 * np.pi * (th1 + n1 * om)) + np.cos(2 * np.pi * (th1 + phi + n2 * om)) + np.vectorize(lambda k: f.get(int(k), 0.0))(n1 - n2) / lam
    H = np.diag(V.reshape(-1))
    idx = np.arange(N * N).reshape(N, N)
    for a, b in ((idx[1:, :], idx[:-1, :]), (idx[:, 1:], idx[:, :-1])):
        H[a.reshape(-1), b.reshape(-1)] += 1 / lam; H[b.reshape(-1), a.reshape(-1)] += 1 / lam
    return H, n1.reshape(-1), n2.reshape(-1)

