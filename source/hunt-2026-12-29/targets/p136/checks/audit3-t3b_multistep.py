"""Lemma 5.1, examples with many steps: J0 = (random vector orthogonal to s0 integer vectors) + tiny perturbation,
   integer vectors taken unimodular / nearly parallel, so that some |k_j'| are small.  Exact rationals."""
import random
from fractions import Fraction as Fr
exec(open('t3_lemma51.py').read().split("cnt = 0; hist = {}")[0])
random.seed(11)
hist = {}; minprod = {}
def null_vector(vs, d):
    # random rational vector orthogonal to vs
    x = [Fr(random.randint(1, 9)) for _ in range(d)]
    B = []
    for v in vs:
        w = [Fr(t) for t in v]
        for b in B:
            c = dot(w, b) / dot(b, b); w = [p - c * q for p, q in zip(w, b)]
        if dot(w, w) != 0: B.append(w)
    for b in B:
        c = dot(x, b) / dot(b, b); x = [p - c * q for p, q in zip(x, b)]
    return x
n = 0
while n < 150:
    d = random.choice([3, 4, 5, 5]); r = random.choice([1, 2]) if d < 5 else random.choice([1, 1, 2]); K = random.choice([1, 2, 3])
    ks = ints(d, 2 * r)
    s0 = random.randint(1, d - 1)
    vs = [random.choice(ks) for _ in range(s0)]
    x = null_vector(vs, d)
    if dot(x, x) == 0: continue
    eta = Fr(1, 10 ** random.randint(4, 9))
    A = set(range(d)) if random.random() < .5 else set(random.sample(range(d), d - 1))
    J0 = [a + eta * Fr(random.randint(-5, 5)) for a in x]
    J0 = [a if i in A else eta * random.randint(0, 3) for i, a in enumerate(J0)]
    d02 = sum(J0[i] ** 2 for i in range(d) if i not in A) + eta ** 2 * random.choice([1, 100])
    s, prod = run(J0, A, r, K, d02)
    hist[s] = hist.get(s, 0) + 1
    minprod[s] = min(prod, minprod.get(s, prod))
    n += 1
print("150 multi-step examples passed; histogram of steps", dict(sorted(hist.items())), " smallest Gram determinant per number of steps", {k: int(v) for k, v in sorted(minprod.items())})
