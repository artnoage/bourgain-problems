# Lemma 4.2(e): random test of the construction of e (exact integers). "low" = |n| < Lo (a cut), at most five legs above the cut.
import random
random.seed(2)
def make(q_low, q_high, Lo, Hi):
    """random k with sum k=0, sum k n=0, |k| even, at most 5 legs with |n|>=Lo"""
    for _ in range(2000):
        k = {}
        for _ in range(q_low):
            n = random.randint(-Lo + 1, Lo - 1); k[n] = k.get(n, 0) + random.choice([-1, 1])
        for _ in range(q_high):
            n = random.choice([-1, 1]) * random.randint(Lo, Hi); k[n] = k.get(n, 0) + random.choice([-1, 1])
        k = {n: c for n, c in k.items() if c}
        # repair the two constraints with low legs only
        s = sum(k.values()); m = sum(n * c for n, c in k.items())
        # add x*e_p + y*e_{p+1} with x+y=-s, p x+(p+1) y = -m  => y = -m+p s, x=-s-y ; choose p so that y small
        p = None
        for cand in range(-Lo + 2, Lo - 2):
            y = -m + cand * s; x = -s - y
            if abs(y) <= 6 and abs(x) <= 6: p = cand; break
        if p is None: continue
        k[p] = k.get(p, 0) + x; k[p + 1] = k.get(p + 1, 0) + y
        k = {n: c for n, c in k.items() if c}
        if sum(k.values()) or sum(n * c for n, c in k.items()): continue
        if sum(abs(c) for n, c in k.items() if abs(n) >= Lo) > 5: continue
        if sum(abs(c) for c in k.values()) < 6: continue
        return k
    return None
cnt = 0; ns = 0; wk = we = 0.0; bad = 0
for _ in range(20000):
    k = make(random.randint(2, 14), random.randint(0, 5), 60, 90)
    if not k: continue
    q = sum(abs(c) for c in k.values())
    low = {n: c for n, c in k.items() if abs(n) < 60}
    s = sum(low.values()); cnt += 1
    if not low or abs(s) > 5: bad += 1; continue
    e = dict(low)
    if s:
        ns += 1
        n0 = 1
        while n0 in k: n0 += 1
        if n0 > q + 1 or n0 >= 60: bad += 1
        e[n0] = -s
    l2 = sum(c * c for c in low.values()) ** .5
    ke = sum(k.get(n, 0) * c for n, c in e.items())
    if sum(e.values()) or ke != sum(c * c for c in low.values()) or any(abs(n) >= 60 for n in e): bad += 1
    a = sum(c * c for c in k.values()) ** .5 / l2; b = sum(c * c for c in e.values()) ** .5 / l2
    wk = max(wk, a); we = max(we, b)
    if a > 6 or b > 6 or sum(abs(c) for c in e.values()) > q + 5: bad += 1
print('vectors k tested %d (with s!=0: %d), violations %d; max |k|_2/|k_low|_2 = %.3f, max |e|_2/|k_low|_2 = %.3f (bound 6)' % (cnt, ns, bad, wk, we))
