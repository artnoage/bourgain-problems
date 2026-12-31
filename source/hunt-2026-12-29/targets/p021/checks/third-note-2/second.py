# Numerical test of the short factorisation (second derivation) on
#   Tf = 1/2 f(phi) + 1/4 f + 1/4 (f * Cantor measure),  phi(z) = z (z-a)/(1-conj(a) z)
# target atom: phi(zeta), c0 = 1/2.   b(g) = sum_{0<=l<=2k} V_l z^l int g conj(phi)^{nl} P_w dm ,  a(f) = F_N f(z^n)
import numpy as np
from math import comb
def cantor_hat(n):            # mu = law of 2 pi * sum 2 eps_j 3^{-j}, hat(n)=E e^{i n x}, with x in [0,2pi)
    x = 2*np.pi*n
    p = 1.0+0j
    for j in range(1,60):
        t = x*2*3.0**(-j)
        p *= 0.5*(1+np.exp(1j*t))
    return p
def dlvp(k):                  # V_l for |l|<=2k
    return {l: 1.0 if abs(l)<=k else (2*k-abs(l))/k for l in range(-2*k,2*k+1)}
def run(k, N, d, n, a=0.4+0.3j, th0=1.1, M=2**20):
    t = 2*np.pi*np.arange(M)/M
    z = np.exp(1j*t)
    phi = z*(z-a)/(1-np.conj(a)*z)
    phi/= abs(phi)
    z0 = np.exp(1j*th0); eta0 = z0*(z0-a)/(1-np.conj(a)*z0)
    w = (1-d)*z0
    P = (1-abs(w)**2)/abs(1-np.conj(w)*z)**2 / M      # Poisson weights
    phiw = w*(w-a)/(1-np.conj(a)*w)
    F = lambda x: ((1+np.conj(eta0)*x)/2)**N
    V = dlvp(k)
    B = np.zeros((2*k+1,k+1),complex)
    for j in range(k+1):
        # Cantor part by Fourier series of F_N z^{nj}
        co = np.zeros(M,complex)
        for m in range(N+1):
            c = comb(N,m)*2.0**(-N)*np.conj(eta0)**m
            co[(m+n*j)%M] += c*cantor_hat(m+n*j)
        cant = np.fft.ifft(co)*M
        Tz = 0.5*F(phi)*phi**(n*j)+0.25*F(z)*z**(n*j)+0.25*cant
        for l in range(2*k+1):
            B[l,j] = V[l]*np.sum(Tz*np.conj(phi)**(n*l)*P)
    I = np.zeros_like(B)
    for j in range(k+1): I[j,j]=0.5
    err = abs(B-I)
    # upper bound of the norm of b: int |V(x conj(phi)^n)| P_w dm + sum_{l<0} V_l |phi(w)|^{n|l|}
    nb = 0
    for x in np.exp(2j*np.pi*np.arange(16)/16):
        s = sum(V[l]*(x*np.conj(phi)**n)**l for l in range(-2*k,2*k+1))
        nb = max(nb, np.sum(abs(s)*P))
    neg = sum(V[l]*abs(phiw)**(n*l) for l in range(1,2*k+1))
    print(f"k={k} N={N} 1-|w|={d} n={n}: max entry error {err.max():.2e}, column sums of errors {err.sum(0).max():.2e}, |b| <= {nb:.4f}+{neg:.1e},  |F(z0)|={abs(F(z0)):.1e}")
run(2, 100, 1e-3, 3000)
run(2, 100, 1e-4, 30000)
run(4, 200, 1e-4, 30000)
run(4, 400, 3e-5, 60000, M=2**21)
