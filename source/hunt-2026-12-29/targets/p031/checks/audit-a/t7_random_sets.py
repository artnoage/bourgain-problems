"""Lemma 9 for sets without structure, exact integers.  T=S random in {0..X}^2, phi=1_T, alpha=1.
 - fraction of triples (t1,t2,t3) with t1-t2+t3 in S (only the trivial ones: (2|T|^2-|T|)/|T|^3)
 - a monotone chain a_1..a_m in T with NO alternating sum (s>=3) in S, checked exactly over all 2^{m-1} alternating sums
   => ||phi||_* >= m c/(1+c^2)^{m/2}, c=1/sqrt(m)   (Lemma 8 + (4.1)), value of the test function verified on random points of the torus.
 - structured comparison: a box; there every chain has alternating sums in S.
So for bounded ||phi||_* the hypothesis of Lemma 9 forces many alternating sums, for random sets the norm grows."""
import random, math, cmath, bisect
random.seed(17)

def longest_monotone(T):
    best = []
    for sgn in (1, -1):
        pts = sorted(T, key=lambda t: (t[0], sgn * t[1]))
        tails, tidx, prev = [], [], [None] * len(pts)
        for i, p in enumerate(pts):
            v = sgn * p[1]; j = bisect.bisect_right(tails, v)
            if j == len(tails): tails.append(v); tidx.append(i)
            else: tails[j] = v; tidx[j] = i
            prev[i] = tidx[j - 1] if j else None
        ch = []; i = tidx[-1]
        while i is not None: ch.append(pts[i]); i = prev[i]
        ch.reverse()
        if len(ch) > len(best): best = ch
    return best

def alt_sums(ch):
    """multiset of alternating sums with s>=3 odd, as list (cube parametrisation), plus check (4.2)"""
    m = len(ch); out = [((0, 0), 0, 0)]             # (sum, inside?, steps)
    for a in ch:
        new = []
        for (v, ins, st) in out:
            new.append((v, ins, st))
            if ins: new.append(((v[0] - a[0], v[1] - a[1]), 0, st + 1))
            else: new.append(((v[0] + a[0], v[1] + a[1]), 1, st + 1))
        out = new
    return [(v, st) for (v, ins, st) in out if ins and st >= 3]

for size in (30, 100, 300, 1000, 3000, 10000):
    X = 10 ** 12
    T = list({(random.randrange(X), random.randrange(X)) for _ in range(size)}); S = set(T)
    if size <= 300:
        cnt = sum(1 for a in T for b in T for c in T if (a[0] - b[0] + c[0], a[1] - b[1] + c[1]) in S)
        frac = f"{cnt/len(T)**3:.5f} (trivial: {(2*len(T)**2-len(T))/len(T)**3:.5f})"
    else: frac = "-"
    ch = longest_monotone(T); full = len(ch)
    if len(ch) > 18: ch = [ch[i] for i in sorted(random.sample(range(len(ch)), 18))]
    al = alt_sums(ch); m = len(ch)
    assert len(al) == 2 ** (m - 1) - m
    assert all(v[0] >= 0 and v[1] >= 0 for v, _ in al)                              # (4.2)
    free = not any(v in S for v, _ in al)
    c = 1 / math.sqrt(m); bound = m * c / (1 + c * c) ** (m / 2)
    mx = 0
    for _ in range(200):
        x = (random.random() * 2 * math.pi, random.random() * 2 * math.pi); f, g = 0, 1
        for a in ch:
            z = cmath.exp(1j * ((a[0] * x[0] + a[1] * x[1]) % (2 * math.pi))); f, g = f + c * z * g, g - c * z.conjugate() * f
        mx = max(mx, abs(f))
    assert mx <= (1 + c * c) ** (m / 2) + 1e-9
    print(f"random |T|={len(T):6d}: triples in S: {frac};  longest monotone chain {full}, used m={m}, free={free} => ||phi||_* >= {bound:.3f}; whole chain (if free) would give {full/math.sqrt(full)/(1+1/full)**(full/2):.3f}")
for k in (4, 8, 16):
    T = [(x, y) for x in range(k) for y in range(k)]; S = set(T)
    ns = 0
    for _ in range(300):
        smp = [random.choice(T) for _ in range(60)]
        ch = longest_monotone(smp)[:12]
        ns += any(v in S for v, _ in alt_sums(ch))
    print(f"box {k}x{k}: random chains with an alternating sum (s>=3) in S: {ns}/300")
