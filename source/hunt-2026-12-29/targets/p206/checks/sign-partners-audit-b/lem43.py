"""Lemma 4.3 as an exact algorithm (Fractions): dyadic isotropic approximation, following the proof literally."""
from fractions import Fraction as Fr
import math, random

def odd_part(n):
    n = abs(n)
    while n % 2 == 0: n //= 2
    return n

def is_dyadic(x):
    d = Fr(x).denominator
    return d & (d - 1) == 0

def lemma43(x, y, delta):
    """x, y lists of Fractions in [-1,1] with sum x y = 0 exactly; returns dyadic lists"""
    K = len(x)
    assert sum(a * b for a, b in zip(x, y)) == 0
    X = [a * (1 - delta / 2) for a in x]; Y = [b * (1 - delta / 2) for b in y]
    i = max(1, math.ceil(math.log2(float(8 * K / delta))))
    while True:
        s = 2 ** i
        rnd = lambda v, m=1: Fr(m * round(v * s / m), s)           # nearest element of m Z/2^i
        if all(a * b == 0 for a, b in zip(X, Y)):
            xo = [rnd(a) if a != 0 else Fr(0) for a in X]; yo = [rnd(b) if b != 0 else Fr(0) for b in Y]
        else:
            k1 = max(range(K), key=lambda k: abs(X[k]) if X[k] * Y[k] != 0 else -1)
            i1 = 1                                                    # coarse, so that m1 stays small
            while True:
                m1 = round(X[k1] * 2 ** i1)
                if m1 % 2 == 0: m1 += 1 if X[k1] * 2 ** i1 > m1 else -1
                if m1 != 0 and abs(Fr(m1, 2 ** i1) - X[k1]) <= delta * abs(X[k1]) / 16: break
                i1 += 1
            xo = [Fr(0)] * K; yo = [Fr(0)] * K
            xo[k1] = Fr(m1, 2 ** i1)
            for k in range(K):
                if k == k1: continue
                xo[k] = rnd(X[k], abs(m1)) if X[k] != 0 else Fr(0)
                yo[k] = rnd(Y[k]) if Y[k] != 0 else Fr(0)
            yo[k1] = -sum(xo[k] * yo[k] for k in range(K) if k != k1) / xo[k1]
        ok = all(abs(a - b) <= delta for a, b in zip(x, xo)) and all(abs(a - b) <= delta for a, b in zip(y, yo))
        ok &= all(abs(a) <= 1 for a in xo + yo)
        if ok: break
        i += 1
        assert i < 200
    assert all(is_dyadic(a) for a in xo + yo)
    assert sum(a * b for a, b in zip(xo, yo)) == 0
    for k in range(K):
        if x[k] == 0 and y[k] == 0: assert xo[k] == 0 and yo[k] == 0
    sigma = max(int(math.log2(Fr(a).denominator)) for a in xo + yo)
    return xo, yo, sigma

if __name__ == "__main__":
    random.seed(5)
    for trial in range(400):
        K = 2 ** random.randrange(0, 4)
        while True:
            x = [Fr(random.randrange(-30, 31), 31) if random.random() < .8 else Fr(0) for _ in range(K)]
            y = [Fr(random.randrange(-30, 31), 31) if random.random() < .8 else Fr(0) for _ in range(K)]
            nz = [k for k in range(K) if x[k] != 0]
            if not nz: break
            k = nz[0]
            y[k] = -sum(x[j] * y[j] for j in range(K) if j != k) / x[k]
            if abs(y[k]) <= 1: break
        # extreme cases: values +-1
        if trial % 5 == 0 and K >= 2:
            x = [Fr(1)] * K; y = [Fr((-1) ** k) for k in range(K)]
        delta = Fr(1, random.choice([3, 10, 100, 1000]))
        xo, yo, s = lemma43(x, y, delta)
    print("Lemma 4.3: 400 random exact instances ok (|K| = 1,2,4,8; delta down to 1/1000)")
