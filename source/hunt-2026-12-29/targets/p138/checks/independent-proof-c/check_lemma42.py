"""Lemma 4.2 (b),(c),(e): exact / high precision tests."""
import random, itertools
from collections import Counter
from mpmath import mp, mpf, exp, power
random.seed(7)

# (b): |k|=4 exhaustive: |k.n^2| >= 2
mn = 10**9
for a in range(-12, 13):
    for b in range(a, 13):
        for c in range(-12, 13):
            d = a + b - c
            if c in (a, b): continue
            v = abs(a*a + b*b - c*c - d*d); mn = min(mn, v)
print("|k|=4, box 12: min |k.n^2| =", mn)

# (b): at most three far legs, |near| < Q : |k.n^2| >= X once X >= 12 q^2 Q^2.  Exhaustive in the near data (R1,R2) for
# small Q,q by enumerating near multisets; far legs near the critical configurations.
def near_pairs(q, Q):
    """all (R1,R2,s) for q' near legs with signs"""
    S = {(0, 0, 0, 0)}
    out = set(S)
    for _ in range(q):
        S = {(R1 + sg*n, R2 + sg*n*n, s + sg, c + 1) for (R1, R2, s, c) in S for n in range(-Q+1, Q) for sg in (1, -1)}
        out |= S
    return out
bad = 0; cnt = 0; ratio = 10**9
for Q in (2, 3):
    for (R1, R2, s, c) in near_pairs(4, Q):
        # two far legs of opposite sign: s=0 needed
        q = c + 2; X0 = 12*q*q*Q*Q
        if s == 0 and R1 != 0:
            for X in (X0, X0 + 1, X0 + 57):
                for f1 in (X, -X):
                    f2 = f1 + R1         # +f1 - f2 + R1 = 0
                    M = max(abs(f1), abs(f2)); v = abs(f1*f1 - f2*f2 + R2); cnt += 1
                    if M >= X0 and v < M: bad += 1
                    if M >= X0: ratio = min(ratio, v / M)
        q = c + 3; X0 = 12*q*q*Q*Q
        if s == -1:                      # g1 + g2 - g3 + near = 0, signs +1+1-1-1 = 0
            for g1 in (X0, X0 + 3, -X0, 2*X0):
                for g2 in list(range(-4*Q*c - 3, 4*Q*c + 4)) + [g1 // 2, -g1 // 2, -g1, -g1 + 1, -g1 - 1, g1]:
                    g3 = g1 + g2 + R1
                    if g3 in (g1, g2): continue          # cancellation in k is excluded
                    M = max(abs(g1), abs(g2), abs(g3)); v = abs(g1*g1 + g2*g2 - g3*g3 + R2); cnt += 1
                    if M >= X0 and v < M: bad += 1
                    if M >= X0: ratio = min(ratio, v / M)
print("(b): tests", cnt, "violations", bad, "min |k.n^2|/X =", ratio)

# (c) at theta=0.01 with sizes for which the asymptotic conditions of the proof hold: Q = 10^165, X >= 10^700
mp.dps = 2600
theta = mpf(1) / 100
def G(n): return exp(2 * power(abs(mpf(n)), theta)) if n else mpf(1)
worst = {}
def test(k, tag, Qexp, qmax):
    global worst
    assert sum(k.values()) == 0 and sum(n*c for n, c in k.items()) == 0
    X = max(abs(n) for n, c in k.items() if c)
    lhs = abs(sum(c * G(n) for n, c in k.items() if c))
    kn2 = abs(sum(c * n * n for n, c in k.items()))
    assert kn2 >= X
    r = lhs / (power(X, theta - 2) * kn2 * G(X))
    worst[tag] = max(worst.get(tag, mpf(0)), r)
Q = 10**165
for trial in range(700):
    e = random.randint(700, 900)
    X = random.randint(10**e, 10**(e + 1))
    nn = random.randint(1, 5)
    def rn():
        z = random.choice([1, 10, 10**5, 10**80, Q - 1]); return random.randint(-z, z)
    # two far legs opposite sign
    near = [(rn(), random.choice([1, -1])) for _ in range(nn)]
    s = sum(x[1] for x in near)
    while s != 0:
        sg = -1 if s > 0 else 1; near.append((rn(), sg)); s += sg
    R1 = sum(a*b for a, b in near)
    if R1:
        f1 = random.choice([X, -X]); f2 = f1 + R1
        k = Counter(); k[f1] += 1; k[f2] -= 1
        for n, c in near: k[n] += c
        test(k, "two far, opposite", 165, 12)
    # three far legs
    near = [(rn(), random.choice([1, -1])) for _ in range(nn)]
    s = sum(x[1] for x in near)
    while s != -1:
        sg = -1 if s > -1 else 1; near.append((rn(), sg)); s += sg
    R1 = sum(a*b for a, b in near)
    g1 = random.choice([X, -X])
    g2c = [Q + random.randint(0, 5), -Q - 1, random.randint(-10**random.randint(166, e), 10**random.randint(166, e)), g1 + 1, -g1, -g1 - R1 + 1, -g1 // 2, g1 // 2, -g1 - R1 - 1, 10**(e-1)]
    for g2 in g2c:
        g3 = g1 + g2 + R1
        if g3 in (g1, g2) or abs(g2) < Q or abs(g3) < Q: continue
        k = Counter(); k[g1] += 1; k[g2] += 1; k[g3] -= 1
        for n, c in near: k[n] += c
        test(k, "three far", 165, 12)
print("(c): max of |sum k_n/a_n| / ( X^(theta-2) |k.n^2| / a_{n1} ), must be <= p_i ~ 10^700:", {a: mp.nstr(b, 8) for a, b in worst.items()})

# (e): properties of e
def test_e(k, low, Nmax):
    kl = {n: c for n, c in k.items() if abs(n) <= low and c}
    s = sum(kl.values())
    supp = {n for n, c in k.items() if c}
    if s == 0: ee = dict(kl)
    else:
        n0 = 1
        while n0 in supp: n0 += 1
        assert n0 <= sum(abs(c) for c in k.values()) + 1
        ee = dict(kl); ee[n0] = ee.get(n0, 0) - s
    assert sum(ee.values()) == 0
    l2 = lambda d: sum(c*c for c in d.values())
    assert sum(k.get(n, 0) * c for n, c in ee.items()) == l2(kl)
    assert l2(k) <= 36 * l2(kl) and l2(ee) <= 36 * l2(kl)
c = 0
for _ in range(200000):
    low = 50; k = Counter()
    for _ in range(random.randint(1, 12)): k[random.randint(-low, low)] += random.choice([1, -1])
    for _ in range(random.randint(0, 5)): k[random.choice([-1, 1]) * random.randint(low + 1, 10**6)] += random.choice([1, -1])
    if sum(abs(v) for n, v in k.items() if abs(n) > low) > 5 or not any(v for n, v in k.items() if abs(n) <= low): continue
    # restore sum k_n = 0 with low legs
    s = sum(k.values())
    while s: k[random.randint(-low, low)] -= (1 if s > 0 else -1); s = sum(k.values())
    if not any(v for n, v in k.items() if abs(n) <= low): continue
    test_e(k, low, 10**6); c += 1
print("(e): tests passed:", c)
