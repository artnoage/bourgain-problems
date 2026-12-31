#!/usr/bin/env python3
"""(1) The MPS test function with spectrum in [min Lambda, infinity): sup norm <= 1, Re F^(n) >= (a/2) 4^-j on the j-th block from the top.
   (2) LP value of ||1_Lambda||_* = sup{ Re sum_{k in Lambda} f^(k) : f in A(D), ||f|| <= 1 } for small Lambda (approximation, not a proof)."""
import numpy as np, math, random
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def mps(Lam, eps=0.25, M=None):
    L = sorted(Lam, reverse=True)
    if M is None: M = 1 << int(math.ceil(math.log2(64*(max(L)+1))))
    t = 2*np.pi*np.arange(M)/M
    a = 1-math.exp(-eps)
    blocks = []; i = 0; j = 0
    while i+4**j <= len(L):
        blocks.append(L[i:i+4**j]); i += 4**j; j += 1
    F = np.zeros(M, complex)
    for j, S in enumerate(blocks):
        f = np.zeros(M, complex)
        for n in S: f += np.exp(1j*n*t)
        f /= 4**j
        c = np.fft.fft(np.abs(f))/M         # Fourier coefficients of |f|
        h = c.copy(); h[1:M//2] *= 2; h[M//2:] = 0   # analytic completion
        h = np.fft.ifft(h)*M
        F = F*np.exp(-eps*h)+a*f
    c = np.fft.fft(F)/M
    neg = np.abs(c[M//2:]).max()
    ratios = [min(c[n].real for n in S)/(a/2*4.0**(-j)) for j, S in enumerate(blocks)]
    return np.abs(F).max(), neg, min(ratios), sum(c[n].real for n in L), len(blocks)

def lpnorm(Lam, K, M, P=16):
    # maximize Re sum c_k over Lam, |sum c_k w^k| <= 1 on M points (P-gon), k = 0..K ; slight over-estimate of the true value
    w = 2*np.pi*np.arange(M)/M
    A = []
    k = np.arange(K+1)
    E = np.exp(1j*np.outer(w, k))
    for p in range(P):
        u = np.exp(-2j*np.pi*p/P)
        A.append(np.hstack([(u*E).real, -(u*E).imag]))
    A = np.vstack(A); b = np.full(A.shape[0], math.cos(math.pi/P))   # inscribed polygon -> inner approximation on the grid
    c = np.zeros(2*(K+1)); 
    for l in Lam: c[l] = -1
    r = linprog(c, A_ub=A, b_ub=b, bounds=(None, None), method='highs')
    return -r.fun

if __name__ == "__main__":
    random.seed(3)
    for name, Lam in [("0..340", range(341)), ("random 341 of 0..5000", random.sample(range(5000), 341)),
                      ("squares", [i*i for i in range(85)]), ("Sidon-like 2^k", [2**k for k in range(14)])]:
        s, neg, r, tot, nb = mps(list(Lam))
        print(f"{name:24s}: sup|F| = {s:.6f}, max negative coeff = {neg:.1e}, min ratio Re F^(n)/((a/2)4^-j) = {r:.3f}, sum over Lambda = {tot:.3f} ({nb} blocks)")
    print("LP values (grid approximation):")
    for n in (1, 2, 4, 8, 16, 32):
        K = 3*n+20; 
        v1 = lpnorm(range(n), K, 6*K); 
        Lr = random.sample(range(2*n+4), n); v2 = lpnorm(Lr, K, 6*K)
        G = sum((math.comb(2*k, k)/4**k)**2 for k in range(n))
        print(f"  n={n:2d}: Lambda={{0..n-1}}: {v1:.4f} (Landau constant G_(n-1) = {G:.4f});  random Lambda in [0,2n+4): {v2:.4f}")
