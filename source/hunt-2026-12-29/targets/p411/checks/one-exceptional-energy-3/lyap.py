"""Lyapunov exponents L(e,y) of h_{v,w}(x) by long products of transfer matrices
(double precision, renormalised), averaged over several phases.
Numerical evidence only."""
import numpy as np

GOLD = (np.sqrt(5.0) - 1) / 2


def lyap(v, e, y, w=GOLD, n=20000, nph=64, burn=200, seed=1):
    """e: scalar or 1-d array (complex allowed), y: height. v: vectorised holomorphic function."""
    e = np.atleast_1d(np.asarray(e, dtype=complex))
    rng = np.random.default_rng(seed)
    x0 = (np.arange(nph) + rng.random()) / nph
    a = np.ones((e.size, nph), dtype=complex)
    b = np.zeros((e.size, nph), dtype=complex) + 0.3
    s = np.zeros((e.size, nph))
    for k in range(-burn, n):
        z = x0 + k * w
        z = z - np.floor(z) + 1j * y
        vv = v(z)
        a, b = (e[:, None] - vv[None, :]) * a - b, a
        m = np.maximum(abs(a), abs(b))
        a /= m
        b /= m
        if k >= 0:
            s += np.log(m)
    return (s / n).mean(axis=1), (s / n).std(axis=1) / np.sqrt(nph)


def box_spectrum(v, w=GOLD, N=400, x=0.1234):
    """eigenvalues (and centres) of the box operator; eigenvectors concentrated at the
    edges are marked."""
    d = np.real(v(x + np.arange(N) * w + 0j))
    H = np.diag(d) + np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)
    E, V = np.linalg.eigh(H)
    centre = (V**2 * np.arange(N)[:, None]).sum(axis=0)
    edge = (V[:10] ** 2).sum(axis=0) + (V[-10:] ** 2).sum(axis=0)
    return E, V, centre, edge
