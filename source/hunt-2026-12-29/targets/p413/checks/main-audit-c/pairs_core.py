"""Numerical test of (P)_M near the exact resonance (evidence only).

lambda = 20, omega = golden mean, normalized potentials v1 (odd, type II), v2 (odd).
A. global: x = t, y = T x + j omega + z*(a+b t), E = Ehat*z.  M-modes are computed as eigenpairs on [-M/4,M/4] with boundary residual
   <= exp(-M^0.65).  Statistic: fraction of t with  min |e + s e' - E| < eps * o_{s,M}(x,y,E).   It should not depend on z as z -> 0.
B. critical regime: a pair of sites with a tiny gap; z = (0.01 ... 100)*gap; t in a window around the avoided crossing;
   ratio  min_{i,j} |e_i(x) - e_j(x+z dhat) - z Ehat| / z.
"""
import numpy as np

lam = 20.0
om = (np.sqrt(5)-1)/2
tp = 2*np.pi
rng = np.random.default_rng(7)
s_ = np.sqrt(5/12)
A = {1: 2.5*s_-2*s_**3, 2: 3*np.sqrt(3)/4}


def v(kind, x):
    return (np.sin(tp*x)+0.5*np.sin((3 if kind == 1 else 2)*tp*x))/A[kind]


def ham(kind, x, lo, hi):
    n = np.arange(lo, hi+1)
    x = np.atleast_1d(x)
    m = np.zeros((len(x), len(n), len(n)))
    i = np.arange(len(n))
    m[:, i, i] = v(kind, x[:, None]+n*om)
    m[:, i[:-1], i[1:]] = 1/lam
    m[:, i[1:], i[:-1]] = 1/lam
    return m


