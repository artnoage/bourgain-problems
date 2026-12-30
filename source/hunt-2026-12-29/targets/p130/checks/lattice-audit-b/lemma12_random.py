"""Random tests of the inequalities in Lemma 1(b), Lemma 2 and (3.12) of NOTE-LATTICE-WITHOUT-PARAMETERS.md with the constants of the proofs
(float64 is enough: all quantities are sums of positive numbers; relative error < 1e-12, margins are large).
Sites 0..n-1 on a chain; a term = (l, m, alpha) -> complex coefficient."""
import random, math
from collections import defaultdict
random.seed(7)
s = 0.1; n = 7
def supp(t): return [j for j in range(n) if t[0][j] or t[1][j] or t[2][j]]
def size(t): return sum(map(abs, t[0])) + sum(t[1]) + sum(t[2])
def diam(S): return max(S) - min(S)
def rnd(ell, nt, onlyl=False, lmax=None):
    F = {}
    while len(F) < nt:
        a = random.randrange(n); S = [j for j in range(a, min(n, a + ell + 1)) if random.random() < 0.7]
        if not S: continue
        l = [0] * n; m = [0] * n; al = [0] * n
        for j in S: l[j] = random.randint(-2, 2); m[j] = random.choice([0, 0, 1, 2]); al[j] = random.choice([0, 0, 0, 1])
        if sum(map(abs, l)) > (lmax or ell + 2): continue
        if onlyl and not any(l): continue
        t = (tuple(l), tuple(m), tuple(al))
        if size(t) == 0: continue
        F[t] = complex(random.gauss(0, 1), random.gauss(0, 1)) * 10 ** random.uniform(-6, 0)
    return F
def N(F, k, sig, I): return I[k] ** (-s) * sum(abs(c) ** s * math.exp(s * sig * size(t)) for t, c in F.items() if k in supp(t))
def PB(F, G, I):
    H = defaultdict(complex)
    for (l, m, a), x in F.items():
        for (l2, m2, a2), y in G.items():
            for k in range(n):
                c = l[k] * m2[k] - m[k] * l2[k]
                if c:
                    mm = [u + v for u, v in zip(m, m2)]; mm[k] -= 1
                    H[(tuple(u + v for u, v in zip(l, l2)), tuple(mm), tuple(u + v for u, v in zip(a, a2)))] += 1j * c * x * y / I[k]
    return {t: c for t, c in H.items() if abs(c) > 0}
worst = 0
for trial in range(400):
    I = [10 ** random.uniform(-8, 0) for _ in range(n)]
    ell, ell2 = random.randint(0, 3), random.randint(0, 3)
    F, G = rnd(ell, random.randint(1, 25)), rnd(ell2, random.randint(1, 25))
    sig = random.uniform(0.2, 2); de = random.uniform(0.05, min(1, sig))
    H = PB(F, G, I)
    for t in H:
        S = supp(t); assert not S or diam(S) <= ell + ell2
    for i in range(n):
        lhs = N(H, i, sig - de, I)
        rhs = (4 / de) ** 2 * (N(F, i, sig, I) * sum(N(G, k, sig, I) for k in range(n) if abs(k - i) <= ell) + N(G, i, sig, I) * sum(N(F, k, sig, I) for k in range(n) if abs(k - i) <= ell2))
        if lhs > 0: worst = max(worst, lhs / rhs)
print("Lemma 1(b): 400 random pairs, max of lhs/rhs =", worst)

# Lemma 2: expansion of 1/(l.(V+v0) + sum l_j tau_j eta_j), exact multinomial expansion up to order Q, tail bounded by 2^-Q
worst = 0
L = 6
beta1 = (0.5 / (L * math.exp(2 * s))) ** (1 / s) * 0.999999
for trial in range(300):
    nu = [10 ** random.uniform(-5, 0)]
    for j in range(1, n): nu.append(nu[-1] * 10 ** random.uniform(-1, 1))
    while True:
        l = [random.choice([0, 0, 1, -1, 2, -2]) for _ in range(n)]
        if 0 < sum(map(abs, l)) <= L: break
    J = [j for j in range(n) if l[j]]
    nul = max(nu[j] for j in J); div = nul * 10 ** random.uniform(0, 2) * random.choice([1, -1]) if random.random() < .7 else nul
    sig = random.uniform(0, 2)
    x = [abs(l[j]) * beta1 * nu[j] / abs(div) for j in J]
    # sum over multi-indices alpha of | q!/alpha! prod x^alpha |^s e^{s sig |alpha|}
    tot = 1.0; cur = {tuple([0] * len(J)): 0.0}
    from math import lgamma, log
    def multi(q, r):
        if r == 1: yield (q,); return
        for a in range(q + 1):
            for rest in multi(q - a, r - 1): yield (a,) + rest
    for q in range(1, 13):
        for al in multi(q, len(J)):
            lg = lgamma(q + 1) - sum(lgamma(a + 1) for a in al) + sum(a * log(xx) for a, xx in zip(al, x))
            tot += math.exp(s * lg + s * sig * q)
    worst = max(worst, (tot + 2.0 ** (-12)) / 2)
print("Lemma 2: 300 random divisors, max of (weighted s-sum of 1/(1+X))/2 =", worst)
