"""
Brute force for Section 4.
(R1),(R2): random points and random sets in Z^d, d = 1,2, for finite A (they are claimed for A small, dep. on l).
Lemma 8  : the explicit inequality in the proof, tested on random sparse series in 4 modes (exact finite sums), with
           sets replaced by the exact supports ("common element of R_l" = common support of a monomial).
"""
import math, random
import numpy as np

random.seed(3)


def test_R(d, M, C0, logA, ell, trials=4000):
    ok1 = ok1b = ok2 = 0
    cnt = 0
    w = lambda z: max(1, max(abs(c) for c in z))
    la = lambda z: -logA + M * math.log(w(z))                      # log 1/a_z   (logA = log A < 0)
    vr = lambda z: C0 * la(z)
    dist = lambda z, y: max(abs(p - q) for p, q in zip(z, y))

    def inR(S, el):
        diam = max(dist(p, q) for p in S for q in S)
        return all(diam <= el * vr(p) for p in S)

    def rset(center, el):
        while True:
            r = int(el * vr(center) * random.random())
            S = {center} | {tuple(c + random.randint(-r, r) for c in center) for _ in range(random.randint(0, 3))}
            if inR(S, el):
                return S
    for _ in range(trials):
        sc = 10 ** random.uniform(0, 6)
        k = tuple(int(random.uniform(-sc, sc)) for _ in range(d))
        S = rset(k, ell)
        T = set(S)
        for _ in range(random.randint(1, 12)):
            T |= rset(random.choice(sorted(S)), ell)
        assert inR(T, 10 * ell), ("R2 fails", S, T)
        for p in S:
            for q in S:
                assert -la(p) <= M * math.log(1 + ell * vr(q)) - la(q) + 1e-9, "R1a"
                assert vr(p) <= 2 * vr(q) + 1e-9, "R1b"
    return True


for d in (1, 2):
    for M in (1.0, 5.0, 15.0):
        for ell in (1, 4):
            C0 = 60.0
            logA = -60.0 * max(1, M / 5) - 12 * M
            print("d=%d M=%g ell=%d log A=%.0f : R1, R2 ok %s" % (d, M, ell, logA, test_R(d, M, C0, logA, ell)))

s = 0.1


def rs(n, nt, lmax, mmax):
    F = {}
    for _ in range(nt):
        sup = random.sample(range(n), random.randint(1, 3))
        l, m, al = [0] * n, [0] * n, [0] * n
        for j in sup:
            l[j] = random.randint(-lmax, lmax)
            m[j] = random.randint(0, mmax)
            al[j] = random.randint(0, 2)
        if any(l) or any(m) or any(al):
            F[(tuple(l), tuple(m), tuple(al))] = 10 ** random.uniform(-3, 3) * random.choice([1, -1, 1j, -1j])
    return F


def supp(t):
    l, m, al = t
    return {j for j in range(len(l)) if l[j] or m[j] or al[j]}


deg = lambda t: sum(abs(v) for v in t[0]) + sum(t[1]) + sum(t[2])
nq = lambda F, k, sg: sum(abs(c) ** s * math.exp(s * sg * deg(t)) for t, c in F.items() if k in supp(t))
worst = 0
for tr in range(3000):
    n = 4
    F, G = rs(n, random.randint(1, 6), 3, 3), rs(n, random.randint(1, 6), 3, 3)
    h = [10 ** random.uniform(-3, 0) for _ in range(n)]
    dl = random.choice([1.0, 0.5, 0.2, 0.05])
    sg = random.uniform(dl, 2)
    BR = {}
    for t, f in F.items():
        for u, g in G.items():
            for j in range(n):
                c = t[0][j] * u[1][j] - t[1][j] * u[0][j]
                if c:
                    key = (tuple(a + b for a, b in zip(t[0], u[0])),
                           tuple(a + b - (i == j) for i, (a, b) in enumerate(zip(t[1], u[1]))),
                           tuple(a + b for a, b in zip(t[2], u[2])))
                    BR[key] = BR.get(key, 0) + 1j * c * f * g / h[j]
    for k in range(n):
        lhs = nq(BR, k, sg - dl)
        r1 = sum(h[j] ** -s * nq(G, j, sg) for j in range(n) if any(k in supp(t) and j in supp(t) for t in F))
        r2 = sum(h[j] ** -s * nq(F, j, sg) for j in range(n) if any(k in supp(t) and j in supp(t) for t in G))
        rhs = (4 / dl) ** 2 * (nq(F, k, sg) * r1 + nq(G, k, sg) * r2)
        if rhs > 0:
            worst = max(worst, lhs / rhs)
        else:
            assert lhs == 0
print("Lemma 8, explicit inequality: max lhs/rhs = %.4f (<= 1)" % worst)
