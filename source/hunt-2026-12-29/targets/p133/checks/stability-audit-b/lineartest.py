"""
Test of the identities behind the complement (Section 7 of AUDIT.md). Evidence only.
 f_tau = e^{tau A} f = G[e^{-i tau (1+k^2)} h], h odd, smooth, vanishing near k=0.
 (1) d/dtau ||f_tau||^2 = 2 Re int A f conj(f) = 12 Im int w f^2      (the L^2 norm is not conserved by the linear flow)
 (2) ||L f_tau||^2 = (1/pi) int_0^infty (|h_+|^2+|h_-|^2) dk          (is conserved)
 so q(f) = ||f||^2 - ||L f||^2 cannot vanish on a linear space that is invariant up to finite codimension.
"""
import numpy as np
from fft_transform import FastDFT
from dw import w
D = FastDFT()
k, y, wy = D.k, D.y, D.wy
def bump(c, r):
    z = np.zeros_like(k); m = np.abs(k - c) < r
    z[m] = np.exp(1 - 1 / (1 - ((k[m] - c) / r) ** 2)); return z
rng = np.random.default_rng(3)
def n2(fp, fm): return np.sum(wy * (np.abs(fp) ** 2 + np.abs(fm) ** 2))
def J(fp, fm): return np.sum(wy * w(y) * ((fp ** 2) + (fm ** 2))).imag
for trial in range(4):
    c = rng.normal(size=4) + 1j * rng.normal(size=4)
    h = {"+": c[0] * bump(0.8, 0.6) + c[1] * bump(1.6, 0.7), "-": c[2] * bump(0.9, 0.7) + c[3] * bump(1.9, 0.8)}
    V = sum(np.sum(np.abs(h[s]) ** 2) for s in "+-") * D.dk / np.pi
    for tau in (0.0, 0.7, 2.0):
        def f(t): return D.G({s: np.exp(-1j * t * (1 + k ** 2)) * h[s] for s in "+-"})
        d = 1e-3
        der = (n2(*f(tau + d)) - n2(*f(tau - d))) / (2 * d)
        fp, fm = f(tau)
        print("trial %d tau %.1f  d/dtau||f||^2=%.6f  12 Im int w f^2=%.6f  q(f)=%.6f  ||Lf||^2=%.6f" % (trial, tau, der, 12 * J(fp, fm), n2(fp, fm) - V, V))
# signature of q: smallest and largest eigenvalue of q on a large finite dimensional space G(D)
basis = []
for s in "+-":
    for cc in np.linspace(0.35, 3.0, 24):
        for ph in (1, 1j):
            h = {"+": np.zeros_like(k, complex), "-": np.zeros_like(k, complex)}; h[s] = ph * bump(cc, 0.3); basis.append(h)
Fs = [np.concatenate([np.sqrt(wy) * g for g in D.G(h)]) for h in basis]
Hs = [np.concatenate([h["+"], h["-"]]) * np.sqrt(D.dk / np.pi) for h in basis]
A = np.array([[np.real(np.vdot(a, b)) for b in Fs] for a in Fs]); B = np.array([[np.real(np.vdot(a, b)) for b in Hs] for a in Hs])
import scipy.linalg as sl
ev = sl.eigh(A - B, B, eigvals_only=True)
print("dim", len(ev), "eigenvalues of q relative to ||L.||^2: min %.4f max %.4f ; number > 1e-3: %d, < -1e-3: %d" % (ev[0], ev[-1], (ev > 1e-3).sum(), (ev < -1e-3).sum()))
print(np.round(ev[:12], 4), np.round(ev[-12:], 4))
