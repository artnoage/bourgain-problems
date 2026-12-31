"""Density of states = sum of 1/|velocity| over two classes with opposite signs (acceleration one).
Consequences that can be tested: (1) mean of |a_k| over the eigenvalues of a long box = 2|Sigma|;
(2) near a typical e the velocities form exactly two groups, one of each sign, and
#eigenvalues in [e-d,e+d]/(N*2d) is close to 1/|a_+| + 1/|a_-|  (up to the gaps inside the window).
Double precision; evidence only."""
import numpy as np
from scipy.linalg import eigh_tridiagonal

GOLD = (np.sqrt(5.0)-1)/2


def box(vf, dvf, w, N, x):
    ph = x + np.arange(N)*w
    d = vf(ph)
    E, V = eigh_tridiagonal(d, np.ones(N-1))
    a = (V**2 * dvf(ph)[:, None]).sum(axis=0)
    edge = (V[:15]**2).sum(axis=0) + (V[-15:]**2).sum(axis=0)
    c = np.argmax(abs(V), axis=0)
    return E, a, c, edge


def spectrum_measure(vf, p, q, nx=400):
    """|union over x of sigma(p/q,x)|: for each band index the eigenvalues of the periodic problem
    (theta=0 and theta=1/2) as functions of x."""
    lo = np.full(q, np.inf)
    hi = np.full(q, -np.inf)
    ints = []
    for x in (np.arange(nx)+0.5)/nx/q:
        ph = x + np.arange(q)*p/q
        for s in (1.0, -1.0):
            H = np.diag(vf(ph)) + np.diag(np.ones(q-1), 1) + np.diag(np.ones(q-1), -1)
            H[0, -1] += s
            H[-1, 0] += s
            E = np.linalg.eigvalsh(H)
            lo = np.minimum(lo, E)
            hi = np.maximum(hi, E)
    iv = sorted(zip(lo, hi))
    tot, ce = 0.0, -np.inf
    for l, h in iv:
        if h > ce:
            tot += h - max(l, ce)
            ce = h
    return tot


def fib(n):
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a+b
    return a, b


