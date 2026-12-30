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

def rates(H, n1, n2, L, margin):
    e, U = eigh(H)
    out = []
    A = np.abs(U)
    c = A.argmax(0)
    d = np.maximum(np.abs(n1[:, None] - n1[c][None, :]), np.abs(n2[:, None] - n2[c][None, :]))
    inside = (np.abs(n1[c]) <= L - margin) & (np.abs(n2[c]) <= L - margin)
    for j in np.where(inside)[0]:
        far = d[:, j] >= 4
        with np.errstate(divide='ignore'):
            r = (-np.log(np.maximum(A[far, j], 1e-300) / A[c[j], j]) / (d[far, j] - 2)).min()
        out.append((e[j], r, (A[:, j]**4).sum()**-1))
    return np.array(out)

rng = np.random.default_rng(11)
L = 14
for lam, f, phi in [(20, {0: 30.0}, 0.2137), (20, {0: 30.0, 1: 14, -1: -9}, 0.0), (40, {0: 60.0, 2: 20}, 0.377)]:
    res = []
    for trial in range(6):
        th = rng.random(); om = (OM if trial < 3 else (np.sqrt(2) - 1))
        H, n1, n2 = box(lam, th, phi, f, L, om)
        res.append(rates(H, n1, n2, L, 5))
    R = np.vstack(res)
    en = R[:, 0]
    print(f'lam {lam} f {f} phi {phi}: eigenvectors {len(R)}; min decay rate {R[:,1].min():.3f} (log lam = {np.log(lam):.2f}); '
          f'near E=0 (|E|<0.02): {np.sum(abs(en)<0.02)} vectors, min rate {R[abs(en)<0.02,1].min() if np.any(abs(en)<0.02) else np.nan:.3f}, max participation {R[abs(en)<0.02,2].max() if np.any(abs(en)<0.02) else np.nan:.1f}; '
          + '; '.join(f'near f({k})/lam: {np.sum(abs(en-v/lam)<0.02)} vec, min rate {R[abs(en-v/lam)<0.02,1].min() if np.any(abs(en-v/lam)<0.02) else np.nan:.2f}' for k, v in f.items()))
# exact resonance p=1, f supported on even k: Remark (3): delocalised flat state at E=0; and p=0 with f(0)!=0
for (p, f) in [(1, {0: 30.0}), (0, {0: 30.0}), (0, {1: 14.0, -1: -9.0})]:
    phi = 0.2137; th = ((0.5 - phi - p * OM) % 1) / 2
    H, n1, n2 = box(20, th, phi, f, L)
    psi = np.where(n1 + n2 == p, (-1.0)**n2, 0.0)
    print(f'resonant theta_1, p={p}, f={f}: ||H psi||_inf for the antidiagonal function = {np.abs(H@psi)[(np.abs(n1)<L)&(np.abs(n2)<L)].max():.2e} (0 iff Remark 3 applies)')
