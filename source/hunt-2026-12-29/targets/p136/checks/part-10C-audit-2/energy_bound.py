"""Numerical look at (61.3): |dJ_p(u)[-i g(x,|u|^2) u]| <= C(|u|_{p-1}) (1 + |u|_p^2), for p = 2 and 3.
The densities are those of hierarchy_exact.py (exact). Fields: |u|_{p-1} <= 2, with high modes up to n = 60, so |u|_p is large.
A test, not a proof: the printed ratios must stay bounded when |u|_p grows."""
import numpy as np
from hierarchy_exact_lib import J_density, partial
rng = np.random.default_rng(5)
NX = 2048
x = np.arange(NX)/NX
k = np.fft.fftfreq(NX, 1/NX)
def der(f, j): return np.fft.ifft((2j*np.pi*k)**j*np.fft.fft(f))
def nrm(f, s):
    c = np.fft.fft(f)/NX
    return np.sqrt(np.sum(np.maximum(1, np.abs(k))**(2*s)*np.abs(c)**2))
def ev(p, du, dw):
    r = np.zeros(NX, complex)
    for (a, b), v in p.items():
        t = np.full(NX, v, complex)
        for j in a: t *= du[j]
        for j in b: t *= dw[j]
        r += t
    return r
g = lambda s: 3*np.cos(2*np.pi*x) + np.sin(4*np.pi*x)*s - s**2*np.cos(6*np.pi*x)
for p in (2, 3):
    J = J_density(p)                                 # reduced density including |d^p u|^2
    best = {}
    for trial in range(400):
        nmax = int(rng.integers(3, 61))
        ns = rng.integers(-nmax, nmax+1, size=int(rng.integers(1, 6)))
        c = rng.normal(size=len(ns)) + 1j*rng.normal(size=len(ns))
        u = sum(ci*np.maximum(1, abs(n))**(-(p-1.0))*np.exp(2j*np.pi*n*x) for ci, n in zip(c, ns))
        u = u*rng.uniform(0.2, 2.0)/nrm(u, p-1)
        v = -1j*g(np.abs(u)**2)*u
        du = [der(u, j) for j in range(p+1)]; dv = [der(v, j) for j in range(p+1)]
        dw = [f.conj() for f in du]; dvb = [f.conj() for f in dv]
        tot = 0
        for j in range(p+1):
            tot += np.mean(ev(partial(J, 0, j), du, dw)*dv[j]) + np.mean(ev(partial(J, 1, j), du, dw)*dvb[j])
        assert abs(tot.imag) < 1e-6*(1+abs(tot))
        r = abs(tot.real)/(1+nrm(u, p)**2)
        b = int(np.log2(1+nrm(u, p)))
        best[b] = max(best.get(b, 0), r)
    print('p =', p, ' largest ratio by size of |u|_p (2^b <= 1+|u|_p < 2^(b+1)):', {2**b: round(r, 2) for b, r in sorted(best.items())})
