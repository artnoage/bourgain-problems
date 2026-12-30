"""Exact integer check of the substitution used in the 'r-trick' (Lemma 5.5(b) of INDEPENDENT-PROOF-OTHER-SLOPES.md)."""
import random, itertools
random.seed(1)
K = 3            # block length
N0 = 4           # functions supported in [-N0,N0]
M = [-1, 0, 1]   # range of the short variable m
phi = {}
for w in itertools.product((0, 1), repeat=3):
    phi[w] = {n: random.randint(-3, 3) for n in range(-N0, N0 + 1)}
f = lambda w, n: phi[w].get(n, 0)

lhs = 0
R = range(-2 * N0 - 2, 2 * N0 + 3)
for n in range(-N0, N0 + 1):
    for m in M:
        for k in R:
            for l in R:
                p = 1
                for w in itertools.product((0, 1), repeat=3):
                    p *= f(w, n + w[0] * m + w[1] * k + w[2] * l)
                    if p == 0:
                        break
                lhs += p

ind = lambda c: 1 if c else 0
rhs = 0
for i2 in range(-2, K + 2):          # i'' = i+m
    def F1(j, i):
        return f((0, 0, 0), j * K + i) * f((1, 0, 0), j * K + i2) * ind(0 <= i < K) * ind((i2 - i) in M)
    def G1(a2, b2, a3, b3):
        return f((0, 1, 1), -a2 * K + b3) * f((1, 1, 0), a3 * K + i2 - b2 + b3) * ind(0 <= -b2 + b3 < K)
    def G2(a1, b1, a3, b3):
        return f((0, 1, 0), a3 * K + b1 + 2 * b3) * f((1, 0, 1), a1 * K + i2 - b1 - b3) * ind(0 <= -b1 - b3 < K)
    def G3(a1, b1, a2, b2):
        return f((0, 0, 1), a1 * K + b2) * f((1, 1, 1), -a2 * K + i2 - b1 - b2)
    # enumerate through (j,i,k1,k2,l1,l2) <-> (a,b); also verify that the map is a bijection by using the inverse
    for i in range(0, K):
        for k2 in range(0, K):
            for l2 in range(0, K):
                b3 = i + k2 + l2
                b2 = i + l2
                b1 = i - b2 - b3
                assert -b2 + b3 == k2 and -b1 - b3 == l2 and b1 + b2 + b3 == i
                assert 0 <= b3 < 3 * K and 0 <= b2 < 2 * K and -5 * K < b1 < K
                for a1 in range(-6, 7):
                    for a2 in range(-6, 7):
                        g3 = G3(a1, b1, a2, b2)
                        if g3 == 0:
                            continue
                        for a3 in range(-6, 7):
                            j = a1 + a2 + a3
                            x = F1(j, i)
                            if x:
                                rhs += x * G1(a2, b2, a3, b3) * G2(a1, b1, a3, b3) * g3
print("lhs", lhs, "rhs", rhs, "equal", lhs == rhs)
