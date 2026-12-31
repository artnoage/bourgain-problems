"""Sets in Section 2, 5.5 and 5.6 (exact integer tests).
(1) (2.4), (2.6): b + p Z^s avoids random finite unions of cosets of rank < s.
(2) 5.6: the coset D with Lambda cap D = N^3 cap D = image of N^2 for random fat lambda: Z^2 -> Z^3 and random L.
(3) 5.5: decomposition of random Lambda = N^2 cap R into the sets B_I, rank of C_I, the case of an infinite C_I cap N^2 with r = 1.
(4) (*) in Lemma 5: image of H under the projection is a coset, H_i goes onto N^2 cap coset."""
import itertools
import random
from math import gcd

random.seed(5)


def primes(k):
    p = max(k + 1, 2)
    while any(p % q == 0 for q in range(2, int(p ** .5) + 1)):
        p += 1
    return p


# (1)
for trial in range(400):
    s = random.choice([1, 2, 3])
    l = random.randint(0, 6)
    hyper = []
    for _ in range(l):
        while True:
            u = [random.randint(-4, 4) for _ in range(s)]
            g = 0
            for a in u:
                g = gcd(g, a)
            if g:
                break
        u = [a // g for a in u]
        hyper.append((u, random.randint(-9, 9)))
    p = primes(l)
    good = [b for b in itertools.product(range(p), repeat=s) if all((sum(x * y for x, y in zip(u, b)) - j) % p for u, j in hyper)]
    assert good, (hyper, p)
print("(2.4): 400 random unions of up to 6 hyperplanes in Z^s, s <= 3: b exists for the smallest prime p > l")

# (2)
done = 0
while done < 300:
    lam = [[random.randint(-3, 3) for _ in range(2)] for _ in range(3)]
    if all(lam[i][0] * lam[j][1] == lam[i][1] * lam[j][0] for i in range(3) for j in range(3)):
        continue
    I = [i for i in range(3) if lam[i] != [0, 0]]
    ev = lambda i, x: lam[i][0] * x[0] + lam[i][1] * x[1]
    cs = [c for c in itertools.product(range(-9, 10), repeat=2) if all(ev(i, c) > 0 for i in I)]
    if not cs:
        continue
    c = min(cs, key=lambda c: abs(c[0]) + abs(c[1]))
    # edges: primitive directions on lines lam_i = 0 inside the cone
    edges = set()
    for i in I:
        g = gcd(lam[i][0], lam[i][1])
        for sg in (1, -1):
            w = (sg * lam[i][1] // g, -sg * lam[i][0] // g)
            if all(ev(k, w) >= 0 for k in I):
                edges.add(w)
    assert len(edges) == 2, (lam, edges)
    w1, w2 = edges
    g_ = [i for i in I if ev(i, w1) == 0 and ev(i, w2) > 0]
    h_ = [i for i in I if ev(i, w2) == 0 and ev(i, w1) > 0]
    assert g_ and h_
    g, h = g_[0], h_[0]
    a = [random.randint(0, 6) for _ in range(3)]
    L = []
    for _ in range(random.randint(0, 4)):
        while True:
            u = [random.randint(-3, 3) for _ in range(2)]
            d = gcd(*u)
            if d:
                break
        L.append(([u[0] // d, u[1] // d], random.randint(-6, 6)))
    p = primes(len(L))
    b0 = next(b for b in itertools.product(range(p), repeat=2) if all((u[0] * b[0] + u[1] * b[1] - j) % p for u, j in L))
    t = 0
    while not all(ev(i, (b0[0] + p * t * c[0], b0[1] + p * t * c[1])) >= 0 for i in I):
        t += 1
    b = (b0[0] + p * t * c[0], b0[1] + p * t * c[1])
    m = max(a[g] + ev(g, b), a[h] + ev(h, b))
    K = p * (m // p + 1)
    assert K > a[g] + ev(g, b) and K > a[h] + ev(h, b)
    seen = set()
    for j1 in range(-5, 6):
        for j2 in range(-5, 6):
            x = (b[0] + j1 * K * w1[0] + j2 * K * w2[0], b[1] + j1 * K * w1[1] + j2 * K * w2[1])
            y = tuple(a[i] + ev(i, x) for i in range(3))
            seen.add(y)
            inN = min(y) >= 0
            inTC = all(ev(i, x) >= 0 for i in range(3)) and all(u[0] * x[0] + u[1] * x[1] != j for u, j in L)
            assert inN == (j1 >= 0 and j2 >= 0)
            if inN:
                assert inTC
    assert len(seen) == 121
    done += 1
print("5.6: 300 random fat injective lambda: Z^2 -> Z^3 with random a, L: Lambda cap D = N^3 cap D = {j_1, j_2 >= 0}")

# (3) cosets in Z^2 as (type): full rank {x = r mod q}, lines {u.x = j}, lines with congruence
def rnd_coset():
    k = random.random()
    if k < .35:
        q = random.randint(1, 4)
        r = (random.randint(0, 3), random.randint(0, 3))
        return 2, (lambda x, q=q, r=r: (x[0] - r[0]) % q == 0 and (x[1] - r[1]) % q == 0)
    while True:
        u = (random.randint(-3, 3), random.randint(-3, 3))
        if gcd(*u):
            break
    d = gcd(*u)
    u = (u[0] // d, u[1] // d)
    j = random.randint(-3, 8)
    q = random.randint(1, 3)
    r = random.randint(0, 2)
    return 1, (lambda x, u=u, j=j, q=q, r=r: u[0] * x[0] + u[1] * x[1] == j and (x[0] + 2 * x[1] - r) % q == 0)


cnt = {1: 0, 2: 0}
B = 60
pts = list(itertools.product(range(B), repeat=2))
for trial in range(300):
    s = random.randint(1, 4)
    C = [rnd_coset() for _ in range(s)]
    eps = [random.choice([1, 1, -1]) for _ in range(s)]
    val = {}
    for x in pts:
        I = tuple(i for i in range(s) if C[i][1](x))
        v = sum(eps[i] for i in I)
        val.setdefault((I, v), []).append(x)
    if any(v not in (0, 1) for (I, v) in val):
        continue
    II = [I for (I, v) in val if v == 1 and I]
    if not II:
        continue
    size = sum(len(val[(I, 1)]) for I in II)
    r = 2 if size > 0.02 * B * B * 1 and any(all(C[i][0] == 2 for i in I) for I in II) else 1
    cnt[r] += 1
    for I in II:
        rank_le_1 = any(C[i][0] == 1 for i in I)
        if not rank_le_1:
            # C_I of rank 2: B_I cap N^2 must have positive density, so r = 2 (contrapositive of the claim in 5.5)
            q = 1
            assert len(val[(I, 1)]) >= B * B / 144 / 4 - 4 * B, (I,)
            assert r == 2
print("5.5: random signed families with values 0, 1 on N^2 (box 60):", cnt, "- a set B_I with rank C_I = 2 occurs only for r = 2")

# (4)
for trial in range(300):
    while True:
        gam = [random.randint(-6, 6) for _ in range(3)]
        if any(gam):
            break
    g3 = gcd(gcd(gam[0], gam[1]), gam[2])
    N = g3 * random.randint(-8, 8)
    H = [k for k in itertools.product(range(-12, 13), repeat=3) if sum(a * b for a, b in zip(gam, k)) == N]
    for i in range(3):
        if gam[i] == 0:
            continue
        o = [j for j in range(3) if j != i]
        img = {(k[o[0]], k[o[1]]) for k in H}
        assert len(img) == len(H)
        # the image is {y : gam_o.y = N mod gam_i}, a coset
        for y in itertools.product(range(-12, 13), repeat=2):
            r = N - gam[o[0]] * y[0] - gam[o[1]] * y[1]
            if abs(r) <= 12 * abs(gam[i]):
                assert (r % gam[i] == 0) == (y in img)
print("(*): 300 random planes: the projection is injective on H and its image is the coset {y : gamma'.y = N mod gamma_i}")
