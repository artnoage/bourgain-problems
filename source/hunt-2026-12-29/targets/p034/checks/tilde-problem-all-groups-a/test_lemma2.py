"""Test of Lemma 2 (splitting lemma) in exact rational arithmetic.

For a discrete Y with atoms y_1<...<y_m the alternatives of Lemma 2 hold for (a,w) iff
 first:  P(Y<=a-w)>=1/2, P(Y>=a+w)>0 and 1-P(Y<=a-w) <= 2 P(Y>=a+w)     (beta := max(1-p_-, tiny))
 second: mirror image.
W* = sup of the w for which a splitting exists = max (y_j-y_i)/2 over admissible pairs i<j.
Lemma 2 says: every w < sigma/sqrt(24) admits a splitting, i.e. 24 W*^2 >= sigma^2.
"""
import random
from fractions import Fraction as Fr


def wstar(ys, ps):
    m = len(ys)
    cum = []
    s = Fr(0)
    for p in ps:
        s += p
        cum.append(s)
    assert s == 1
    best = Fr(0)
    for i in range(m):
        pm = cum[i]                     # P(Y<=y_i)
        for j in range(i + 1, m):
            pp = 1 - cum[j - 1]         # P(Y>=y_j)
            # first alternative, a=(y_i+y_j)/2, w=(y_j-y_i)/2
            ok1 = pm >= Fr(1, 2) and pp > 0 and 1 - pm <= 2 * pp
            ok2 = pp >= Fr(1, 2) and pm > 0 and 1 - pp <= 2 * pm
            if ok1 or ok2:
                best = max(best, Fr(ys[j] - ys[i]) / 2)
    return best


def var(ys, ps):
    m1 = sum(p * y for y, p in zip(ys, ps))
    m2 = sum(p * y * y for y, p in zip(ys, ps))
    return m2 - m1 * m1


def check(ys, ps):
    v = var(ys, ps)
    if v == 0:
        return None
    w = wstar(ys, ps)
    assert 24 * w * w >= v, (ys, ps, w, v)
    return float(v / (w * w))


random.seed(1)
worst = 0
cnt = 0
for trial in range(200000):
    m = random.randint(2, 9)
    ys = sorted(random.sample(range(-60, 61), m))
    mode = random.random()
    if mode < .4:
        ws = [random.randint(1, 20) for _ in range(m)]
    elif mode < .7:
        ws = [2 ** random.randint(0, 12) for _ in range(m)]
    else:   # unimodal geometric-like
        c = random.randrange(m)
        ws = [max(1, int(2 ** (12 - abs(i - c) * random.choice([1, 1, 1.05, 1.2])))) for i in range(m)]
    t = sum(ws)
    ps = [Fr(w, t) for w in ws]
    r = check([Fr(y) for y in ys], ps)
    if r is not None:
        cnt += 1
        worst = max(worst, r)
print("random distributions checked:", cnt, " largest sigma^2/W*^2 =", worst, " (Lemma 2 needs <= 24)")

# two-sided geometric distributions, slightly less than halving tails, atoms at distance 2 (so W*=1 if only
# neighbours can be separated)
worst = 0
for L in range(1, 40):
    for num in (Fr(1, 2), Fr(1, 2) - Fr(1, 10 ** 6), Fr(49, 100), Fr(45, 100)):
        for gap0 in (Fr(0), Fr(1), Fr(2)):
            # tails P(Y>=2j+gap)= (1/2) num^{j}, symmetric
            tail = [Fr(1, 2) * num ** j for j in range(L + 1)] + [Fr(0)]
            probs = [tail[j] - tail[j + 1] for j in range(L + 1)]
            pos = [gap0 / 2 + 2 * j for j in range(L + 1)]
            if gap0 == 0:
                ys = [-p for p in reversed(pos[1:])] + pos
                ps = list(reversed(probs[1:])) + [2 * probs[0]] + probs[1:]
            else:
                ys = [-p for p in reversed(pos)] + pos
                ps = list(reversed(probs)) + probs
            r = check(ys, ps)
            if r:
                worst = max(worst, r)
print("geometric distributions: largest sigma^2/W*^2 =", worst)

# hill climbing for the extremal ratio (floats, then exact check of the best)
best = (0, None)
for restart in range(60):
    m = random.randint(4, 14)
    ys = [Fr(random.randint(-1000, 1000), 100) for _ in range(m)]
    ys = sorted(set(ys))
    m = len(ys)
    ws = [random.randint(1, 1000) for _ in range(m)]
    cur = 0
    for it in range(3000):
        y2, w2 = list(ys), list(ws)
        k = random.randrange(m)
        if random.random() < .5:
            y2[k] += Fr(random.randint(-100, 100), 100)
        else:
            w2[k] = max(1, int(w2[k] * random.choice([.5, .8, .95, 1.05, 1.25, 2]) + random.randint(-1, 1)))
        if len(set(y2)) < m:
            continue
        z = sorted(zip(y2, w2))
        y2 = [a for a, b in z]
        w2 = [b for a, b in z]
        t = sum(w2)
        r = check(y2, [Fr(w, t) for w in w2])
        if r and r >= cur:
            cur, ys, ws = r, y2, w2
    if cur > best[0]:
        best = (cur, (ys, ws))
print("hill climbing: largest sigma^2/W*^2 =", best[0])
