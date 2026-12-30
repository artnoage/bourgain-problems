"""Random tests for the weight lemmas: Omega<=3|mu| (Lemma 4.7), claim in Lemma 4.8,
(B.2), (B.3), Lemma B.1, the exponent bound for E in Lemma B.2, number of classes nu_a(c)."""
import math
import random
from collections import defaultdict
from itertools import product

random.seed(12345)


def rand_mu(maxsite, maxterms):
    """random (l,m) as dict; biased towards near-cancelling momenta"""
    l = defaultdict(int)
    m = defaultdict(int)
    nt = random.randint(1, maxterms)
    sites = []
    for _ in range(nt):
        r = random.random()
        if r < 0.4:
            j = random.randint(1, 6)
        elif r < 0.8:
            j = int(math.exp(random.uniform(0, math.log(maxsite))))
        else:
            j = random.choice(sites) + random.randint(-3, 3) if sites else random.randint(1, maxsite)
        j = max(1, min(maxsite, j))
        sites.append(j)
        if random.random() < 0.8:
            l[j] += random.choice([-1, 1])
        else:
            m[j] += 1
    if random.random() < 0.5:  # add a compensating mode
        p = sum(j * v for j, v in l.items())
        if p != 0:
            j = abs(p) + random.randint(-2, 2)
            if j >= 1:
                l[j] += -1 if p > 0 else 1
    l = {j: v for j, v in l.items() if v != 0}
    m = {j: v for j, v in m.items() if v != 0}
    return l, m


def d_of(l, m):
    d = defaultdict(int)
    for j, v in l.items():
        d[j] += abs(v)
    for j, v in m.items():
        d[j] += 2 * v
    return d


# --- Lemma 4.7 / 4.8 : Omega <= 3|mu| ; Omega <= (J_n/J_{n-1})^{-(a-2)} for a>=3 ; beta claim ---
worst = 0
worst_a = -1e9
worst48 = 0
cnt = 0
for it in range(400000):
    l, m = rand_mu(5000, 7)
    d = d_of(l, m)
    if not d:
        continue
    size = sum(d.values())
    p = sum(j * v for j, v in l.items())
    J0 = math.exp(random.uniform(0, 6))  # J_{n-1}
    J1 = J0 * math.exp(random.uniform(0, 4))  # J_n
    phi = lambda j: min(max(1.0, j / J0), J1 / J0)
    prod_phi = math.prod(phi(j) ** dj for j, dj in d.items())
    last = (1 + abs(p) / J1) / (1 + abs(p) / J0)
    a = sum(dj for j, dj in d.items() if j > J1)
    for k in d:
        Om = phi(k) ** 2 / prod_phi * last
        worst = max(worst, Om / size)
        if a >= 3:
            worst_a = max(worst_a, math.log(Om) + (a - 2) * math.log(J1 / J0))
        # Lemma 4.8 (exponent D=1): beta_k^2 <= 2|mu| (1+|p|/J_{n-1}) prod beta_j^{d_j}
        b = lambda j: max(1.0, j / J0)
        worst48 = max(worst48, b(k) ** 2 / (2 * size * (1 + abs(p) / J0) * math.prod(b(j) ** dj for j, dj in d.items())))
        cnt += 1
print("rows tested:", cnt)
print("max Omega/|mu| = %.4f (claim <=3)" % worst)
print("max log Omega + (a-2) log(J_n/J_{n-1}) for a>=3 = %.3e (claim <=0)" % worst_a)
print("max quotient in the claim of Lemma 4.8 = %.4f (claim <=1)" % worst48)


# --- (B.2), (B.3), Lemma B.1 ---
def hG(theta):
    return (lambda x: x**theta), 2 - 2**theta, "G theta=%.3f" % theta


def hL(sig):
    return (lambda x: math.log(math.exp(2 * sig) + x) ** sig), 0.5, "L sigma=%.3f" % sig


fams = [hG(t) for t in (0.05, 0.3, 0.5, 0.8, 0.97)] + [hL(s) for s in (1.01, 1.5, 2.0, 3.0, 5.0)]
for h, eta, name in fams:
    w2 = -1e9
    w3 = -1e9
    for it in range(60000):
        y = math.exp(random.uniform(0, 14))
        x = y * math.exp(random.choice([0, random.uniform(0, 6)]))
        w2 = max(w2, (h(x + y) - h(x) - (1 - eta) * h(y)) / h(y))
        q = random.randint(1, 6)
        xs = sorted([math.exp(random.uniform(0, 10)) for _ in range(q)], reverse=True)
        w3 = max(w3, (h(sum(xs)) - h(xs[0]) - (1 - eta) * sum(h(t) for t in xs[1:])) / h(xs[0]))
    wB1 = 1e9
    wB1a = 1e9
    for it in range(60000):
        l, m = rand_mu(20000, 7)
        d = d_of(l, m)
        if not d:
            continue
        p = abs(sum(j * v for j, v in l.items()))
        hb = h(p) if p else 0.0
        Jn = math.exp(random.uniform(0, 9))
        a = sum(dj for j, dj in d.items() if j > Jn)
        S = sum(dj * h(j) for j, dj in d.items()) + hb
        for k in d:
            D = S - 2 * h(k)
            wB1 = min(wB1, D / h(k))
            if a >= 3:
                wB1a = min(wB1a, (D - eta * (a - 2) * h(Jn)) / h(k))
    # sharp cases for the case d_k = 1 : k = sum of the others
    for it in range(20000):
        xs = [random.randint(1, 3000) for _ in range(random.randint(1, 5))]
        k = sum(xs)
        D = sum(h(t) for t in xs) - h(k)
        wB1 = min(wB1, D / h(k))
    print("%-16s max (B.2) %.3e  max (B.3) %.3e  min Delta/h(k) %.3e  min (Delta-eta(a-2)h(J_n))/h(k), a>=3: %.3e" % (name, w2, w3, wB1, wB1a))

# --- Lemma B.2 : bound for the exponent E ---
print("Lemma B.2: max of E - [-(r-2b)(h(n1)-h(k)) + r hbar(p) - (r eta - b) sum_{i>=3} h(n_i)] (claim <=0)")
for h, eta, name in fams:
    w = -1e9
    for it in range(60000):
        q = random.choice([4, 6, 8])
        ns = [max(1, int(math.exp(random.uniform(0, 8)))) for _ in range(q)]
        eps = [random.choice([-1, 1]) for _ in range(q)]
        if random.random() < 0.6:  # n1 = near sum of others
            s = sum(e * n for e, n in zip(eps[1:], ns[1:]))
            ns[0] = max(1, abs(s) + random.randint(0, 3))
            eps[0] = -1 if s > 0 else 1
        p = abs(sum(e * n for e, n in zip(eps, ns)))
        ns.sort(reverse=True)
        k = random.choice(ns)
        r = math.exp(random.uniform(-3, 3))
        b = random.uniform(0, 0.25) * r * eta
        hb = h(p) if p else 0.0
        E = r * (h(k) - sum(h(n) for n in ns[1:])) + b * (sum(h(n) for n in ns) - 2 * h(k))
        bound = -(r - 2 * b) * (h(ns[0]) - h(k)) + r * hb - (r * eta - b) * sum(h(n) for n in ns[2:])
        w = max(w, (E - bound) / r)
    print("   %-16s %.3e" % (name, w))

# --- number of level-(n+1) classes in a level-n class (a<=2 : <= J_{n+1}+1) , exhaustive small case ---
print("number of classes of level n+1 inside one class of level n, high part of l with |.|_1 = a <= 2, modes <= N")
for J1, J2, N in [(3, 8, 40), (5, 12, 60)]:
    cl = defaultdict(set)
    highs = [()]
    js = range(J1 + 1, N + 1)
    highs += [((j, s),) for j in js for s in (1, -1)]
    highs += [((j, s), (i, t)) for j in js for i in js if i >= j for s in (1, -1) for t in (1, -1) if not (i == j and s != t)]
    for hp in highs:
        v = defaultdict(int)
        for j, s in hp:
            v[j] += s
        v = {j: s for j, s in v.items() if s}
        c = (sum(v.values()), sum(j * s for j, s in v.items()))
        low2 = tuple(sorted((j, s) for j, s in v.items() if j <= J2))
        rest = (sum(s for j, s in v.items() if j > J2), sum(j * s for j, s in v.items() if j > J2))
        cl[c].add((low2, rest))
    print("   J_n=%d J_{n+1}=%d N=%d: max nu(c) = %d  (bound J_{n+1}+1 = %d)" % (J1, J2, N, max(len(s) for s in cl.values()), J2 + 1))
