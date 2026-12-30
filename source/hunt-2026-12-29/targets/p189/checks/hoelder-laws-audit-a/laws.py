"""Laws of the potential: samplers and exact concentration functions S(r)=sup_a rho([a,a+r])."""
import numpy as np
from math import erf, sqrt, atan, pi, log


def cantor_fn(x, lam=1.0 / 3.0, depth=60):
    """Distribution function of the uniform measure on the Cantor set with ratio lam<=1/3.
    For lam<=1/3 one has S(r)=C(r) (first order recursion, see AUDIT.md)."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    val, w = 0.0, 0.5
    for _ in range(depth):
        if x < lam:
            x = x / lam
        elif x <= 1 - lam:
            return val + w
        else:
            val += w
            x = (x - (1 - lam)) / lam
        w *= 0.5
        if x <= 0:
            return val
        if x >= 1:
            return val + 2 * w
    return val


def sample_cantor(rng, shape, lam=1.0 / 3.0):
    digits = 64
    out = np.zeros(shape)
    f = (1 - lam)
    for _ in range(digits):
        out += f * rng.integers(0, 2, size=shape)
        f *= lam
    return out


class Law:
    def __init__(self, name, sampler, S, alpha, C):
        self.name, self.sample, self.S, self.alpha, self.C = name, sampler, S, alpha, C


def phi(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


CANTOR3 = Law("Cantor 1/3 (alpha=0.631)", lambda g, s: sample_cantor(g, s, 1 / 3),
              lambda r: cantor_fn(r, 1 / 3), log(2) / log(3), 1.0)
CANTOR8 = Law("Cantor 1/8 (alpha=1/3)", lambda g, s: sample_cantor(g, s, 1 / 8),
              lambda r: cantor_fn(r, 1 / 8), log(2) / log(8), None)
GAUSS = Law("Gauss N(0,1)", lambda g, s: g.standard_normal(s),
            lambda r: 2 * phi(r / 2) - 1, 1.0, 1 / sqrt(2 * pi))
CAUCHY = Law("Cauchy", lambda g, s: g.standard_cauchy(s),
             lambda r: (2 / pi) * atan(r / 2), 1.0, 1 / pi)
SQUARE = Law("U^2 (density 1/(2 sqrt v))", lambda g, s: g.random(s) ** 2,
             lambda r: min(1.0, sqrt(r)), 0.5, 1.0)


def _atom_sampler(g, s, p=0.01):
    v = g.standard_normal(s)
    v[g.random(s) < p] = 0.0
    return v


ATOM = Law("0.01 delta_0 + 0.99 Gauss", _atom_sampler,
           lambda r: 0.01 + 0.99 * (2 * phi(r / 2) - 1), None, None)


def lattice(shape):
    """Adjacency matrix of a box in Z^D (nearest neighbours) and list of points."""
    pts = [tuple(p) for p in np.ndindex(*shape)]
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    A = np.zeros((n, n))
    for p in pts:
        for k in range(len(shape)):
            q = list(p)
            q[k] += 1
            q = tuple(q)
            if q in idx:
                A[idx[p], idx[q]] = A[idx[q], idx[p]] = 1
    return A, np.array(pts)
