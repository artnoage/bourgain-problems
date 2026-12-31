"""Resonant model (resonant_model.c, N=3, M=2): distance of the 400 initial data from the six-wave resonances.

For every seed the initial data are generated again with the generator of resonant_model.c.  For every vector
k = e_T - e_T' (T, T' two different triples of the same class) the divisor is k.I(0), I_j = |w_j(0)|^2, and first order
perturbation theory predicts for the relative change of |w_j| at most
    |k_j| * (2 eps/3) * m_T m_T' * |w_T w_T'| / ( |k.I(0)| * I_j ),
as long as this is small in comparison with eps^(1/2).  This is compared with the integrations in res/.
Evidence only, no part of a proof.
"""
import cmath
import glob
import math
from itertools import combinations_with_replacement

N, M = 3, 2
D = 2 * N + 1
MASK = (1 << 64) - 1


class Rng:
    def __init__(self, s):
        self.st = 88172645463325252 ^ ((0x9E3779B97F4A7C15 * (s + 1)) & MASK)
        for _ in range(30):
            self.unif()

    def unif(self):
        st = self.st
        st ^= (st << 13) & MASK
        st ^= st >> 7
        st ^= (st << 17) & MASK
        self.st = st
        return ((st >> 11) + 0.5) / 9007199254740992.0

    def gauss(self):
        # C leaves the order of the two calls to the declaration: first the modulus, then the angle
        r = math.sqrt(-math.log(self.unif()))
        p = 2 * math.pi * self.unif()
        return cmath.rect(r, p)


def data(seed):
    g = Rng(seed)
    while True:
        w = [g.gauss() * max(1, abs(j - N)) ** (-M - 0.5) for j in range(D)]
        m = sum(abs(z) ** 2 for z in w)
        if 0.5 <= m <= 3:
            return w


classes = {}
for t in combinations_with_replacement(range(-N, N + 1), 3):
    classes.setdefault((sum(t), sum(x * x for x in t)), []).append(t)


def mult(t):
    return {1: 1, 2: 3, 3: 6}[len(set(t))]


pairs = []
for c in classes.values():
    for a in range(len(c)):
        for b in range(a + 1, len(c)):
            k = [0] * D
            for x in c[a]:
                k[x + N] += 1
            for x in c[b]:
                k[x + N] -= 1
            pairs.append((c[a], c[b], k))
print("pairs of triples with the same sum and the same sum of squares:", len(pairs))
print("different vectors k up to the sign:", len({min(tuple(k), tuple(-x for x in k)) for _, _, k in pairs}))


def predict(w):
    """largest predicted relative change divided by eps, its divisor, and the vector k"""
    act = [abs(z) ** 2 for z in w]
    best = (0.0, None, None)
    for t, u, k in pairs:
        div = sum(a * b for a, b in zip(k, act))
        amp = (2 / 3) * mult(t) * mult(u)
        for x in t + u:
            amp *= abs(w[x + N])
        for j in range(D):
            if k[j]:
                v = abs(k[j]) * amp / (abs(div) * act[j])
                if v > best[0]:
                    best = (v, div, tuple(k))
    return best


pred = {s: predict(data(s)) for s in range(400)}
for e in ("1e-3", "1e-4", "1e-5", "1e-6"):
    eps = float(e)
    osc = {}
    for f in glob.glob(f"res/N3M2_{e}_*.txt"):
        for line in open(f):
            p = line.split()
            if len(p) == 4:
                osc[int(p[0])] = float(p[1])
    small = [s for s in osc if pred[s][0] * eps < 0.1 * eps ** 0.5]
    q = sorted(osc[s] / (pred[s][0] * eps) for s in small)
    print(f"eps={e}: samples with prediction < 0.1 eps^(1/2): {len(small)}; measured/predicted: "
          f"min {q[0]:.2f}, median {q[len(q)//2]:.2f}, max {q[-1]:.2f}")
    big = [s for s in osc if osc[s] > eps ** 0.5]
    print(f"          measured > eps^(1/2): {len(big)}; the prediction is > 0.5 eps^(1/2) for "
          f"{sum(pred[s][0] * eps > 0.5 * eps ** 0.5 for s in big)} of them")
rank = sorted(range(400), key=lambda s: -pred[s][0])
print("the six samples with the largest prediction (seed, prediction/eps, k.I(0), k for the modes -3..3):")
for s in rank[:6]:
    print(f"  {s:4d}  {pred[s][0]:10.1f}  {pred[s][1]:+.2e}  {pred[s][2]}")
