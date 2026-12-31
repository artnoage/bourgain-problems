# Tests of Lemma 4.2 (b), (c), (e) and formula (4.1).
import itertools, random, math
from fractions import Fraction as F
import mpmath as mp
random.seed(12345)

# --- formula (4.1) by random integers
for _ in range(20000):
    g1, g2, R1, R2 = (random.randint(-10**6, 10**6) for _ in range(4))
    g3 = g1+g2+R1
    assert g1**2+g2**2-g3**2+R2 == -2*(g1+R1)*(g2+R1)+R1**2+R2
    a, b, c = (random.randint(-10**6, 10**6) for _ in range(3)); d = a+b-c
    assert a*a+b*b-c*c-d*d == -2*(c-a)*(c-b)
print("(4.1) and quartic factorisation ok")

# --- (b): exhaustive over near legs (|n|<Q), q legs in total, at most 3 far legs, X >= 12 q^2 Q^2
def near_sets(Q, r):
    """all possible (R1,R2, multiset) of r near legs with signs, no cancellation (no mode with both signs)"""
    modes = range(-(Q-1), Q)
    legs = [(n, s) for n in modes for s in (1, -1)]
    out = set()
    for ms in itertools.combinations_with_replacement(legs, r):
        st = set(ms)
        if any((n, -s) in st for (n, s) in st): continue
        out.add((sum(s for n, s in ms), sum(s*n for n, s in ms), sum(s*n*n for n, s in ms)))
    return out
worst = None
for Q in (1, 2, 3, 4):
    for q in (4, 6, 8):
        for far in (1, 2, 3):
            if Q >= 3 and q == 8: continue
            ns = near_sets(Q, q-far)
            Xmin = 12*q*q*Q*Q
            for (s0, R1, R2) in ns:
                for signs in itertools.product((1, -1), repeat=far):
                    if s0+sum(signs) != 0: continue
                    # choose far legs f_1..f_far with sum s f = -R1
                    if far == 1:
                        f = -R1*signs[0]
                        assert abs(f) < Xmin
                        continue
                    cand = []
                    if far == 2:
                        for f1 in list(range(-Xmin-40, -Xmin+41))+list(range(Xmin-40, Xmin+41)):
                            f2 = (-R1-signs[0]*f1)*signs[1]
                            cand.append((f1, f2))
                    else:
                        rng = [Xmin, Xmin+1, Xmin+7, -Xmin, -Xmin-1, -Xmin-5]
                        for f1 in rng:
                            for f2 in list(range(-12, 13))+[Xmin//2, -Xmin//2, Xmin//2+1]+[f1+j for j in range(-6, 7)]+[-f1+j for j in range(-6, 7)]:
                                f3 = (-R1-signs[0]*f1-signs[1]*f2)*signs[2]
                                cand.append((f1, f2, f3))
                    for fs in cand:
                        if any(abs(f) < Q for f in fs): continue
                        X = max(abs(f) for f in fs)
                        if X < Xmin: continue
                        d = {}
                        good = True
                        for f, s in zip(fs, signs):
                            if d.get(f, s) != s: good = False
                            d[f] = s
                        if not good: continue
                        val = abs(sum(s*f*f for f, s in zip(fs, signs))+R2)
                        r = F(val, X)
                        if worst is None or r < worst[0]: worst = (r, Q, q, fs, signs, R1, R2)
                        assert val >= X, (Q, q, fs, signs, R1, R2)
print("(b) ok; smallest |k.n^2|/X found:", float(worst[0]), worst)
