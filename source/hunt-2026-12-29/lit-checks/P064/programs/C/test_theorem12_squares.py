"""Test B: Theorem 1.2 of hexagon:2612.12324v1 for P(n)=n^2 at small N (sanity check, no proof).

E_{N,U}^theta f(x) = sum_k d_k e(k theta) f(x+k),
d_k = psi(n/N)/N at k=n^2   minus   (1/L) W(k/L) * s_U(k),
W(s) = psi(sqrt s)/(2 sqrt s),   s_U(k) = sum_{R<=U dyadic} sum_{R<=q<2R} sum_{(a,q)=1} Gamma(a/q) e(-k a/q).
(The kernel form is the one of Section 6.3; the periodisation error is separately tested below.)
We print the average over x in J of sup_theta |E f(x)| and of sup_theta |T f(x)|, divided by L^{-1/2}||f||_2.
"""
import numpy as np, sys
from math import gcd
from test_major_arcs import psi, gauss, zeta, Phi_table, phi_eval

rng = np.random.default_rng(64)

def singular(U, K):
    """s_U(k) for k=0..K-1."""
    s = np.zeros(K, dtype=complex)
    k = np.arange(K)
    R = 1
    while R <= U + 1e-9:
        for q in range(R, 2 * R):
            row = np.zeros(q, dtype=complex)
            for a in range(q):
                if gcd(a, q) == 1:
                    g = gauss(a, q)
                    if abs(g) > 1e-13:
                        row += g * np.exp(-2j * np.pi * ((a * np.arange(q)) % q) / q)
            s += row[k % q]
        R *= 2
    return s

def kernels(N, U):
    L = N * N
    K = 4 * L
    T = np.zeros(K, dtype=complex)
    n = np.arange(1, 2 * N)
    T[n * n] = psi(n / N) / N
    k = np.arange(1, K)
    r = np.sqrt(k / L)
    W = np.zeros(K)
    W[1:] = psi(r) / (2 * r) / L
    return T, T - W * singular(U, K)

def inputs(N):
    L = N * N
    X = np.arange(5 * L)
    g = (np.sqrt(5) - 1) / 2
    sq = np.zeros(5 * L); sq[(np.arange(int(np.sqrt(5 * L - 1)) + 1)) ** 2] = 1.0
    return {
        'one': np.ones(5 * L),
        'random +-1': rng.choice([-1.0, 1.0], 5 * L),
        'e(g x^2)': np.exp(2j * np.pi * ((g * (X.astype(float) % 1e9) ** 2) % 1.0)),
        'e(x^2/7)': np.exp(2j * np.pi * ((X * X) % 7) / 7),
        'e(x^2/L^{1.5})': np.exp(2j * np.pi * (X.astype(float) ** 2) / L ** 1.5),
        'x mod 5 =0': (X % 5 == 0).astype(float),
        '1_squares': sq,
    }

def run(N, samples):
    L = N * N
    G = 32 * L
    Tk, Ek = kernels(N, N ** 0.5)
    J = np.sort(rng.choice(L, min(samples, L), replace=False))
    for name, f in inputs(N).items():
        nrm = np.sqrt((np.abs(f) ** 2).sum() / L)
        a = b = 0.0
        for x in J:
            seg = f[x:x + 4 * L]
            b += np.abs(np.fft.fft(Tk * seg, G)).max()
            a += np.abs(np.fft.fft(Ek * seg, G)).max()
        print('N=%4d %-16s mean sup|T|=%.4f  mean sup|E_{sqrt N}|=%.4f  ratio to L^{-1/2}||f||: %.4f' %
              (N, name, b / len(J), a / len(J), a / len(J) / nrm), flush=True)

def kernel_check():
    """(1/L) W(k/L) against int zeta(100 R^2 u) Phi(L u) e(-k u) du, one centre, R=1,2."""
    tab = Phi_table(None, lambda t: psi(t))
    for N in (128, 256, 512):
        L = N * N
        for R in (1, 2):
            M = 1 << 21
            u = (np.arange(-M // 2, M // 2)) / M
            m = np.abs(u) < 1 / (100 * R * R)
            val = np.zeros(M, dtype=complex)
            val[m] = zeta(100 * R * R * u[m]) * phi_eval(tab, L * u[m])
            c = np.fft.fft(np.fft.ifftshift(val)) / M
            k = np.arange(1, 4 * L)
            r = np.sqrt(k / L)
            print('kernel check N=%d R=%d: L*max|difference|=%.2e (L*max kernel=%.2f)' %
                  (N, R, L * np.abs(c[k] - psi(r) / (2 * r) / L).max(), L * np.abs(c).max()), flush=True)

if __name__ == '__main__':
    kernel_check()
    for N, s in ((16, 256), (32, 300), (64, 200), (128, 60), (256, 16)):
        run(N, s)
