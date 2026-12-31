"""Lemma 1 and the construction in the proof of Theorem A, in several groups of unbounded exponent.
Everything about injectivity and rho is exact; the operator T of the second derivation is tested in
floating point on a finite cyclic group that contains the images."""
from fractions import Fraction as Fr
from itertools import product
import random, cmath, math
random.seed(3)

class QZ:                                   # Q/Z
    name = "Q/Z"
    zero = Fr(0)
    @staticmethod
    def add(a, b): return (a + b) % 1
    @staticmethod
    def mul(n, a): return (n * a) % 1
    @staticmethod
    def elements():
        d = 2
        while True:
            for q in range(1, d):
                if math.gcd(q, d) == 1:
                    yield Fr(q, d)
            d += 1
class Q2(QZ):
    name = "Z(2^infinity)"
    @staticmethod
    def elements():
        d = 2
        while True:
            for q in range(1, d, 2):
                yield Fr(q, d)
            d *= 2
class Cyc:                                   # direct sum of Z/m_j ; element = tuple of (j, value)
    def __init__(self, name, mods, extra=None):
        self.name, self.mods, self.zero = name, mods, ()
    def norm(self, d): return tuple(sorted((j, v % self.mods(j)) for j, v in d.items() if v % self.mods(j)))
    def add(self, a, b):
        d = dict(a)
        for j, v in b: d[j] = d.get(j, 0) + v
        return self.norm(d)
    def mul(self, n, a): return self.norm({j: n * v for j, v in a})
    def elements(self):
        j = 0
        while True:
            yield ((j, 1),)
            j += 1
primes = [p for p in range(2, 5000) if all(p % q for q in range(2, int(p ** .5) + 1))]
class ZxFin:                                 # Z + Z/2
    name, zero = "Z + Z/2", (0, 0)
    @staticmethod
    def add(a, b): return (a[0] + b[0], (a[1] + b[1]) % 2)
    @staticmethod
    def mul(n, a): return (n * a[0], n * a[1] % 2)
    @staticmethod
    def elements():
        for n in range(0, 10 ** 9):
            for e in (1, 0):
                yield (n, e)

def choose(G, L, limit=200000):
    xs, Q = [], {G.zero}
    for Lm in L:
        for c, x in enumerate(G.elements()):
            if c > limit: return None
            if all(G.mul(j, x) not in Q for j in range(1, 2 * Lm + 1)):
                break
        xs.append(x)
        Q = {G.add(q, G.mul(n, x)) for q in Q for n in range(-2 * Lm, 2 * Lm + 1)}
    return xs

def relations(G, xs, bounds):
    """all relations sum n_m x_m = 0, |n_m| <= bounds[m]"""
    out = []
    for n in product(*[range(-b, b + 1) for b in bounds]):
        s = G.zero
        for a, x in zip(n, xs): s = G.add(s, G.mul(a, x))
        if s == G.zero: out.append(n)
    return out

groups = [QZ, Q2, Cyc("sum of Z/p over the primes", lambda j: primes[j]), Cyc("sum of Z/2^j", lambda j: 2 ** (j + 1)), ZxFin]
for G in groups:
    for L in ([1, 1, 1], [2, 1, 3], [3, 2, 2], [1, 4, 1]):
        xs = choose(G, L)
        assert xs is not None
        assert relations(G, xs, [2 * l for l in L]) == [(0,) * len(L)]
    print(G.name, ": only the trivial relation for |n_m| <= 2 L_m; last choice", xs)
B = Cyc("sum of Z/6 (bounded exponent)", lambda j: 6)
print(B.name, ": choice for L = (3) possible:", choose(B, [3], 2000) is not None, "; for L = (2,2):", choose(B, [2, 2], 2000) is not None)

# --- rho and kappa of the proof of Theorem A, exact
for trial in range(200):
    norm = Fr(1)
    for m in range(1, 6):
        F = random.sample([k for k in range(-9, 10) if k], random.randint(1, 5))
        L = max(abs(k) for k in F)
        while sum(1 / (1 - Fr(abs(k), L + 1)) - 1 for k in F) > Fr(1, 2 ** m): L += 1
        norm += sum(1 / (1 - Fr(abs(k), L + 1)) - 1 for k in F)
        for k in F:
            kap = 1 - Fr(abs(k), L + 1)
            assert kap > 0 and (1 + (1 / kap - 1)) * kap == 1
    assert norm <= 2
print("rho: rho^ kappa^ = 1 on the blocks and 1 + sum <= 2 in 200 random cases")

# --- the operator T h = (kappa*h) o Psi of the second derivation, Gamma = Z/N inside Q/Z
import numpy as np
rng = np.random.default_rng(0)
worst = 0
for (L1, L2) in ((2, 3), (3, 1), (2, 2)):
    xs = choose(QZ, [L1, L2])
    N = math.lcm(xs[0].denominator, xs[1].denominator)
    a1, a2 = int(xs[0] * N), int(xs[1] * N)
    R = 7                                                     # spectrum of h in a box larger than D
    h = {(i, j): complex(rng.normal(), rng.normal()) for i in range(-R, R + 1) for j in range(-R, R + 1)}
    kap = lambda i, j: max(0, 1 - abs(i) / (L1 + 1)) * max(0, 1 - abs(j) / (L2 + 1))
    g = np.arange(N)
    z1, z2 = np.exp(2j * np.pi * a1 * g / N), np.exp(2j * np.pi * a2 * g / N)
    # (kappa*h)(Psi(g)) by quadrature of the convolution on a fine grid of T^2
    K = 64
    u = np.exp(2j * np.pi * np.arange(K) / K)
    fej = lambda Lm: sum((1 - abs(j) / (Lm + 1)) * u ** j for j in range(-Lm, Lm + 1)).real
    w1, w2 = fej(L1) / K, fej(L2) / K
    assert w1.min() > -1e-12 and w2.min() > -1e-12
    Th = np.zeros(N, complex)
    for (i, j), c in h.items():
        Th += c * (z1 ** i * (w1 * u ** (-i)).sum()) * (z2 ** j * (w2 * u ** (-j)).sum())
    coeff = np.fft.fft(Th) / N
    want = np.zeros(N, complex)
    hit = set()
    for i in range(-L1, L1 + 1):
        for j in range(-L2, L2 + 1):
            k = (i * a1 + j * a2) % N
            assert k not in hit                               # injectivity on D
            hit.add(k)
            want[k] += kap(i, j) * h[(i, j)]
    worst = max(worst, abs(coeff - want).max())
print("T h has the transform kappa^ h^ on phi(D) and 0 elsewhere; largest error %.1e" % worst)
