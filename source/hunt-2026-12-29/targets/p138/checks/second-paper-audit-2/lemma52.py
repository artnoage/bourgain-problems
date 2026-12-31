"""Random and extremal tests of Lemma 5.2 (b), (c) with the true theta = 1/100 and huge integers.
We construct k in K with q legs, at most three far legs, |n_1| >= max(12 q^2 Q^2, 2^{(1+theta)/theta^2}).
Also (e): the vector d; and Lemma 5.2(b) for |k|=4."""
import random
from mpmath import mp, mpf, exp, power
mp.dps = 7000
random.seed(1)
th = mpf(1) / 100
lam0 = mpf(50)
Q = int(power(mpf('5.5') * mpf('1.01') * lam0 - lam0, 100))   # i = 0
def G(n): return exp(2 * lam0 + 2 * power(mpf(abs(n)), th)) if n != 0 else exp(2 * lam0)
Xmin_theta = 2**10110
worst = {1: mpf(0), 2: mpf(0), 3: mpf(0)}
worstb = {1: mpf(10)**10, 2: mpf(10)**10, 3: mpf(10)**10}
cnt = {1: 0, 2: 0, 3: 0}
def rnd_near():
    m = random.choice([5, 1000, 10**20, Q // 2, Q - 1])
    return random.randint(-m, m)

def test(near, far, case):
    legs = near + far            # (sign, n)
    s0 = sum(s for s, n in legs); s1 = sum(s * n for s, n in legs)
    assert s0 == 0 and s1 == 0
    plus = {n for s, n in legs if s > 0}; minus = {n for s, n in legs if s < 0}
    if plus & minus: return
    q = len(legs)
    X = max(abs(n) for s, n in legs)
    assert X >= max(12 * q * q * Q * Q, Xmin_theta), (X.bit_length(), Q.bit_length())
    T = abs(sum(s * n * n for s, n in legs))
    assert T >= X, ('(b) fails', case)
    S = abs(sum(s * G(n) for s, n in legs))
    ratio = S / (power(mpf(X), th - 2) * T * G(X))
    ratio14 = S / (power(mpf(1 + X), th - 2) * T * G(X))
    assert ratio <= 7 and ratio14 <= 14, ('(c) fails', case, mp.nstr(ratio, 8))
    if ratio > worst[case]: worst[case] = ratio
    tb = mpf(T) / X
    if tb < worstb[case]: worstb[case] = tb
    cnt[case] += 1

def signs(m, tot):
    # m near legs with signs summing to tot
    if (m - tot) % 2: return None
    p = (m + tot) // 2
    if p < 0 or p > m: return None
    s = [1] * p + [-1] * (m - p); random.shuffle(s); return s

base = max(12 * 40 * 40 * Q * Q, Xmin_theta)
for trial in range(700):
    case = random.choice([1, 2, 3, 3, 3])
    m = random.choice([1, 2, 3, 4, 5, 6, 9, 12, 20])
    scale = random.choice([1, 2, 10**5, 10**100])
    A = random.randint(base * scale, 2 * base * scale)
    if case == 1:
        nf = random.choice([2, 3]); s = random.choice([1, -1])
        ss = signs(m, -s * nf)
        if ss is None: continue
        near = [(x, rnd_near()) for x in ss]
        R1 = sum(x * n for x, n in near)
        far = [A] if nf == 2 else [A, random.choice([-1, 1]) * random.randint(Q, 2 * base * scale)]
        last = -s * R1 - sum(far)
        far = far + [last]
        if min(abs(n) for n in far) < Q or max(abs(n) for n in far) < base: continue
        test(near, [(s, n) for n in far], 1)
    elif case == 2:
        ss = signs(m, 0)
        if ss is None: continue
        near = [(x, rnd_near()) for x in ss]
        R1 = sum(x * n for x, n in near)
        if R1 == 0: continue
        f1 = random.choice([1, -1]) * A
        f2 = f1 + R1                       # f1 - f2 = -R1
        if min(abs(f1), abs(f2)) < Q: continue
        test(near, [(1, f1), (-1, f2)], 2)
    else:
        ss = signs(m, -1)
        if ss is None: continue
        near = [(x, rnd_near()) for x in ss]
        R1 = sum(x * n for x, n in near)
        g1 = random.choice([1, -1]) * A
        typ = random.choice(['small', 'edge', 'edge2', 'big'])
        if typ == 'small': g2 = random.choice([1, -1]) * random.randint(Q, 50 * Q)
        elif typ == 'edge': g2 = random.choice([1, -1]) * int(power(mpf(A), 1 - th) * mpf(random.uniform(0.2, 3)))
        elif typ == 'edge2': g2 = random.choice([1, -1]) * int(power(mpf(A), mpf(random.uniform(0.9, 1))))
        else: g2 = random.choice([1, -1]) * random.randint(base, 2 * base * scale)
        g3 = g1 + g2 + R1
        if min(abs(g1), abs(g2), abs(g3)) < Q or g3 in (g1, g2): continue
        if max(abs(g1), abs(g2), abs(g3)) < base: continue
        test(near, [(1, g1), (1, g2), (-1, g3)], 3)
print('tests', cnt)
print('worst value of |sum k_n/a_n| / (X^{theta-2} T G(X)) (bound 7):', {c: mp.nstr(v, 8) for c, v in worst.items()})
print('min T/X (bound 1):', {c: mp.nstr(v, 8) for c, v in worstb.items()})
