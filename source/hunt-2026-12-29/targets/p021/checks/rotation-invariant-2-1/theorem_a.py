# Theorem A and its proof on the spaces X^psi of [R, Section 2.1]: E(n)_{ij} = D_i(n) E_j(n), a rank-one idempotent.
# psi(n) = sum_{l>=1} (1 - cos(2 pi n 2^-l)): psi(2^m) = psi(1) for all m, so the entries do not tend to 0.
# n mod 2^l is treated exactly (binary digits of the integer n); then double precision.
import numpy as np
I = 60   # rows/columns 0..I-1; the tails are of the size 2^{-I/2}
P = 2.0**np.arange(I)

def psi(n):
    n = abs(n); L = n.bit_length()+60
    b = np.frombuffer(bin(n)[2:].zfill(L).encode(), dtype=np.uint8)[::-1]-48     # binary digits, lowest first
    f = 0.0; s = 0.0
    out = np.empty(L)
    for l in range(L):
        f = (b[l]+f)/2; out[l] = f                                              # f = (n mod 2^{l+1})/2^{l+1}
    return float((2*np.sin(np.pi*out)**2).sum())

def DE(y):
    s = 1/(1+y/P)
    D = np.concatenate([[1.0], np.sqrt(P[1:])*(1-s[1:])])
    E = np.concatenate([[s[0]], s[:-1]/np.sqrt(P[1:])])
    return D, E

p1 = psi(1)
print('psi(1) = %.12f' % p1, ' psi(2^m), m=1,7,40:', [round(psi(2**m), 12) for m in (1, 7, 40)])
D, E = DE(p1); print('trace: sum E_j D_j - 1 = %.1e' % (D@E-1))
print('norm of E(n) = sup r_i for psi = 10^-3..10^9:', [round((D*E.sum()).max(), 4) for D, E in (DE(10.0**e) for e in range(-3, 10, 2))])
print('\n  k     q   i    min_l r_i(n\'+lN)   max_l |(E(n\'+lN)v)_i - v_i|   |psi(n\')-(2q+1)psi(1)|   n\'<N')
gap = 45
for k in (2, 5, 10, 20, 40):
    q = 4*k*k+5; y = (2*q+1)*p1
    D, E = DE(y); m = int(np.argmax(D)); v = D/D[m]                              # F_q v = v, ||v|| = 1, v_m = 1
    ex = [gap*(a+1) for a in range(2*q+1)]
    n = 1 << ex[-1]
    for a in range(q): n += (1 << ex[2*a+1])-(1 << ex[2*a])                      # n' of the form (3.7)
    t = ex[-1]+gap; s = t+gap; N = (1 << s)-(1 << t)
    mn, dev = 9.0, 0.0
    for l in range(1, k+1):
        DD, EE = DE(psi(n+l*N)); mn = min(mn, DD[m]*EE.sum()); dev = max(dev, abs(DD[m]*(EE@v)-v[m]))
    print('%3d %5d %3d     %.4f              %.4f                        %.1e                 %s' % (k, q, m, mn, dev, abs(psi(n)-y), 0 <= n < N))

# (3.5) and (3.6): F_q = D(y)E(y)^T with y = (2q+1)psi(1); (q+1)||F_{q+1}-F_q|| stays bounded and does not tend to 0, and ||F_q|| >= 1 for all q
def nd(q):
    D1, E1 = DE((2*q+1)*p1); D2, E2 = DE((2*q+3)*p1)
    return np.abs(np.outer(D2, E2)-np.outer(D1, E1)).sum(axis=1).max(), np.abs(np.outer(D1, E1)).sum(axis=1).max(), np.abs(np.outer(D1, E1)@np.outer(D1, E1)-np.outer(D1, E1)).max()
qs = [0, 1, 2, 5, 10, 100, 1000, 10000, 100000]
r = [nd(q) for q in qs]
print('\nq                       :', qs)
print('(q+1)||F_{q+1}-F_q||    :', [round((q+1)*a[0], 4) for q, a in zip(qs, r)])
print('||F_q|| (must be >= 1)  :', [round(float(a[1]), 4) for a in r], ' max |F_q^2-F_q| = %.1e' % max(a[2] for a in r))
