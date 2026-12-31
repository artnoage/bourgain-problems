"""Sanity check of statement (B) in simple situations (floating point, FFT grid): f_i = 1_{A_i}, A_i disjoint, functions of Bourgain's Lemma 5:
   f_i outer, |f_i| = e on A_i, 1 elsewhere; phi_i = (1-f_i)/3; g_i outer with |g_i| = 1-|phi_i|; psi_i = g_i f_i.
Prints max over the circle of |phi_i|+|psi_i|, of (1/n) sum_i |1-psi_i| and the relative error sum int f_i|1/3-phi_i| / sum int f_i.
Third family: one-sided multiscale sets near a point with many more scales than functions: there the simple functions FAIL
(all phases add up at the same point), which is why Bourgain needs Lemmas 6-8.
"""
import numpy as np
N = 2**15
def outer(logmod):
    c = np.fft.fft(logmod)/N
    h = np.zeros(N, dtype=complex); h[0] = c[0]; h[1:N//2] = 2*c[1:N//2]
    return np.exp(np.fft.ifft(h)*N)
def test(sets, eps=0.05):
    n = len(sets); S = np.zeros(N); mx = 0; num = 0; den = 0
    for A in sets:
        f = outer(np.where(A, np.log(eps), 0.0)); phi = (1-f)/3
        g = outer(np.log(1-np.minimum(np.abs(phi), 0.9999))); psi = g*f
        mx = max(mx, (np.abs(phi)+np.abs(psi)).max()); S += np.abs(1-psi)
        num += np.abs(phi-1/3)[A].sum(); den += A.sum()
    return mx, S.max()/n, S.mean()/n, num/den
rng = np.random.default_rng(3)
t = np.arange(N)
print('family, n: max|phi|+|psi|, max (1/n)sum|1-psi|, mean, relative error')
for n in (8, 32, 128, 512):
    arcs = [(t*n//N) == i for i in range(n)]
    print('arcs       ', n, ['%.4f' % x for x in test(arcs)])
for n in (8, 32, 128, 512):
    lab = rng.integers(n, size=N//16).repeat(16)
    print('random     ', n, ['%.4f' % x for x in test([lab == i for i in range(n)])])
x = (t+0.5)/N
sc = np.floor(-np.log2(x)); frac = x*2**(sc+1)-1          # x in [2^-(sc+1), 2^-sc)
for n in (2, 3, 4, 8):
    print('multiscale ', n, ['%.4f' % x for x in test([(np.floor(frac*n) == i) & (x < 0.5) for i in range(n)])], '(scales ~ %d)' % int(np.log2(N)))
