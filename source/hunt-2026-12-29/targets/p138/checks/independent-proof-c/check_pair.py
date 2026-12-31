# Second derivation of Lemmas 8.1/8.2: existence of a two-mode direction e_p - e_q.
# Claim: K(l,n) = 1 if l=n, 1/max(<l>,<n>) otherwise. Let e be the vector of Lemma 4.2(e), C_K a bound for the l^2 norm of K.
# Then some p,q in supp e satisfy  sum_l |k_l| (K(l,p)+K(l,q)) <= 36 C_K (k_p-k_q),  and k_p-k_q >= 1.
# The test uses exact rationals for the combinatorial identities and floats only for C_K (upper bound by Schur, computed below).
from fractions import Fraction as Fr
import random, math
import numpy as np
random.seed(5)

def jap(n): return 1 + abs(n)

# Schur bound for the off-diagonal kernel with weights <n>^{-1/2}: sup_l <l>^{1/2} sum_{n != l} <n>^{-1/2}/max(<l>,<n>)
def schur(l, M=200000):
    n = np.arange(-M, M + 1); j = 1.0 + np.abs(n)
    s = np.sum(j ** -0.5 / np.maximum(j, jap(l))) - jap(l) ** -0.5 / jap(l)
    tail = 2 * 2 * (M + 1) ** -0.5           # sum_{|n|>M} <n>^{-3/2} <= 2*int
    return jap(l) ** 0.5 * (s + tail)
CK = 1 + max(schur(l) for l in list(range(0, 60)) + [100, 300, 1000, 3000, 10000])
print("C_K <= %.3f (Schur, diagonal included)" % CK)

def make_e(klow, supp, N):
    s = sum(klow.values())
    e = dict(klow)
    if s != 0:
        n0 = 1
        while n0 in supp: n0 += 1
        if n0 > N: return None
        e[n0] = e.get(n0, 0) - s
    return {n: v for n, v in e.items() if v}

def test(k, Lmax, N):
    """k: dict n->k_n, low modes are |n|<=Lmax"""
    klow = {n: v for n, v in k.items() if abs(n) <= Lmax}
    if not klow: return None
    if sum(abs(v) for n, v in k.items() if abs(n) > Lmax) > 5: return None
    e = make_e(klow, set(k), N)
    if e is None or not e: return None
    assert sum(e.values()) == 0
    ke = sum(k.get(n, 0) * v for n, v in e.items()); assert ke == sum(v * v for v in klow.values())
    P = [n for n in e if e[n] > 0]; Q = [n for n in e if e[n] < 0]; S = sum(e[n] for n in P)
    col = {n: sum(Fr(abs(v), 1) * (1 if l == n else Fr(1, max(jap(l), jap(n)))) for l, v in k.items()) for n in e}
    # exact averaging identities
    a1 = sum(Fr(e[p] * -e[q], S * S) * (k.get(p, 0) - k.get(q, 0)) for p in P for q in Q); assert a1 == Fr(ke, S)
    a2 = sum(Fr(e[p] * -e[q], S * S) * (col[p] + col[q]) for p in P for q in Q); assert a2 == sum(abs(v) * col[n] for n, v in e.items()) / S
    best = None
    for p in P:
        for q in Q:
            d = k.get(p, 0) - k.get(q, 0)
            if d >= 1:
                r = float((col[p] + col[q]) / d)
                if best is None or r < best: best = r
    assert best is not None
    return best

def rand_k(R, legs, far):
    """random k in Z with sum k=0, sum n k=0"""
    for _ in range(1000):
        k = {}
        for _ in range(legs):
            n = random.randint(-R, R); k[n] = k.get(n, 0) + random.choice([-1, 1])
        for _ in range(far):
            n = random.choice([-1, 1]) * random.randint(5 * R, 9 * R); k[n] = k.get(n, 0) + random.choice([-1, 1])
        s = sum(k.values()); m = sum(n * v for n, v in k.items())
        # repair with two unit adjustments at modes a, a+1:  x+y=-s, a x+(a+1) y=-m
        a = random.randint(-R, R - 1); y = -m + a * s; x = -s - y
        if abs(x) + abs(y) > 40 * max(1, legs): continue
        k[a] = k.get(a, 0) + x; k[a + 1] = k.get(a + 1, 0) + y
        k = {n: v for n, v in k.items() if v}
        if sum(abs(v) for v in k.values()) >= 6: return k
    return None

worst = 0; cnt = 0
for R in (3, 6, 12, 40):
    for legs in (4, 8, 20):
        for far in (0, 2, 3):
            for _ in range(150):
                k = rand_k(R, legs, far)
                if k is None: continue
                r = test(k, R, 10 ** 9)
                if r is not None: worst = max(worst, r); cnt += 1
print("random k: %d tests, worst best-pair ratio %.3f (bound 36 C_K = %.1f)" % (cnt, worst, 36 * CK))
# adversarial: +1 on the outer half, negative spread over the inner half (all modes of Lambda in supp k)
for N in (8, 16, 32, 64, 128, 256):
    k = {n: (1 if abs(n) > N // 2 else -1) for n in range(-N, N + 1)}
    s = sum(k.values()); k[0] -= s; k = {n: v for n, v in k.items() if v}
    assert sum(k.values()) == 0 and sum(n * v for n, v in k.items()) == 0
    print("  shell k, N=%d: |k|=%d best-pair ratio %.3f" % (N, sum(map(abs, k.values())), test(k, N, N)))
for N in (8, 16, 32, 64, 128, 256):   # alternating
    k = {n: (-1) ** abs(n) for n in range(-N, N + 1)}; k[0] -= sum(k.values()); k = {n: v for n, v in k.items() if v}
    print("  alternating k, N=%d: best-pair ratio %.3f" % (N, test(k, N, N)))
