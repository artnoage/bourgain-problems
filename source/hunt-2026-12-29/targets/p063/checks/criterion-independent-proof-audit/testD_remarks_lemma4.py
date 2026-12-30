"""
Test D.
D1  beta constant = v on E (alpha = y + v): exact check of m_S(z,s) = 1_S(v) 1_S(v+z) |E cap (E+z-s)| and of
    sup_z |m_S(z,s) - m_S(z,0)| <= (number of components of E) * |s|, hence (G) is true with delta = c / #components.
D2  localisation used in Remark 3: for |s| <= 1 only S cap [-2R-1, 2R+1] matters (sharper than the 4R+1 of the text),
    because beta(y) + z = alpha(y) - y' + s.  Exact.
D3  Remark 2 (weights): discrete exact check of (5),(6),(7), of the duality chain and of the bounds ||tau||_2^2, 2||tau||_2^2.
D4  the L^1 estimate of Remark 3:  sum_z |m_S - m_S'| <= C0 |E| |S sym S'| + C0 |S'| nu(S sym S').  Discrete, exact.
D5  Lemma 4 on a small window: theta(s) over ALL pairs of subsets of J, a lower bound for the bilinear norm by alternating
    maximisation, against the bound 4*(theta*log K + 2*C1/K) of my second derivation and against (11).
"""
import itertools
import math
import random
from fractions import Fraction as Fr

import numpy as np

from testB_continuum import Model, contains, inter, meas, norm, random_model, random_set, rnd, shift

random.seed(5)


def D1(trials):
    for _ in range(trials):
        v = rnd(-1, 1)
        comps = norm([(a, a + Fr(random.randint(1, 10), 12)) for a in (rnd(-2, 2) for _ in range(random.randint(1, 4)))])
        M = Model([(a, b, Fr(0), v) for a, b in comps])
        S = random_set()
        if random.random() < 0.7:
            S = norm(S + [(v, v + Fr(1, 24))])
        for _k in range(10):
            z, s = rnd(-3, 3, 48), rnd(-1, 1, 48)
            rho = lambda t: meas(inter(M.E, shift(M.E, t)))
            val = rho(z - s) if contains(S, v) and contains(S, v + z) else Fr(0)
            assert M.m(S, z, s) == val
            assert abs(M.m(S, z, s) - M.m(S, z, Fr(0))) <= len(M.E) * abs(s)
    return trials


def D2(trials):
    for _ in range(trials):
        M = random_model()
        R = 0
        for e, f, k, b in M.p:
            for y in (e, f):
                R = max(R, math.ceil(abs(y)), math.ceil(abs((1 + k) * y + b)))
        S = []
        for _k in range(8):
            a = rnd(-4 * R - 3, 4 * R + 3)
            S.append((a, a + Fr(random.randint(1, 30), 12)))
        S = norm(S)
        Sc = inter(S, [(Fr(-2 * R - 1), Fr(2 * R + 1) + Fr(1, 10 ** 9))])
        for _k in range(8):
            z, s = rnd(-2 * R - 1, 2 * R + 1, 48), rnd(-1, 1, 48)
            assert M.m(S, z, s) == M.m(Sc, z, s)
    return trials


def D34(trials):
    sgn = lambda t: (t > 0) - (t < 0)
    for _ in range(trials):
        r = random.randint(1, 6)
        E = sorted(random.sample(range(-r, r + 1), random.randint(1, 2 * r + 1)))
        pool = [random.randint(-5, 5) for _ in range(random.randint(1, 8))]
        beta = {y: random.choice(pool) for y in E}
        tau = {y: random.choice([-3, -2, -1, 1, 2, 3]) for y in E}
        n2 = sum(t * t for t in tau.values())
        mult = {}
        for y in E:
            mult[y + beta[y]] = mult.get(y + beta[y], 0) + 1
        C0 = max(mult.values())
        rng = range(-12, 13)
        W = range(-55, 56)
        A = {u for u in rng if random.random() < 0.5} or {0}
        g = {u: random.randint(-3, 3) for u in rng}

        def F(X, w, x):
            y = w - x
            return tau[y] if y in tau and w + beta[y] in X else 0

        def m(S, z, t):
            return sum(tau[y] * tau[y - z + t] for y in E if (y - z + t) in tau and beta[y] + z in S and beta[y - z + t] in S)

        for x in range(-25, 26):
            assert sum(tau[y] * ((x + y + beta[y]) in A) * g.get(x + y, 0) for y in E) == sum(F(A, w, x) * g[w] for w in rng)
        for _k in range(6):
            w, wp, t = random.randint(-12, 12), random.randint(-12, 12), random.randint(-6, 6)
            S, z = {a - wp for a in A}, w - wp
            assert sum(F(A, w, x) * F(A, wp, x - t) for x in W) == m(S, z, t)
            D = sum((F(A, w, x - t) - F(A, w, x)) * (F(A, wp, x - t) - F(A, wp, x)) for x in W)
            assert D == 2 * m(S, z, 0) - m(S, z, t) - m(S, z, -t)
            assert abs(m(S, z, t)) <= n2 and abs(m(S, z, t) - m(S, z, 0)) <= 2 * n2
            assert sum(F(A, w, x) ** 2 for x in W) <= n2
        s, c = random.randint(-4, 4), Fr(random.randint(1, 6), 2)
        S = A
        diff = {z: m(S, z, s) - m(S, z, 0) for z in range(-40, 41)}
        Z = [z for z in diff if abs(diff[z]) > c]
        u = {x: sum(tau[y] * ((x + y + beta[y]) in S) * (sgn(diff.get(x + y, 0)) if abs(diff.get(x + y, 0)) > c else 0) for y in E) for x in range(-70, 71)}
        X = range(-60, 61)
        I0 = sum(abs(diff[z]) for z in Z)
        I3 = sum((u[x + s] - u[x]) * F(S, 0, x) for x in X)
        assert I0 == I3 and c * len(Z) <= I0
        assert I3 ** 2 <= n2 * sum((u[x - s] - u[x]) ** 2 for x in X)

        # D4, unweighted
        mu = lambda Q, z, t: sum(1 for y in E if (y - z + t) in tau and beta[y] + z in Q and beta[y - z + t] in Q)
        S2 = {u for u in rng if (u in A) != (random.random() < 0.2)}
        sd = A ^ S2
        nu = sum(1 for y in E if beta[y] in sd)
        assert sum(abs(mu(A, z, s) - mu(S2, z, s)) for z in range(-40, 41)) <= C0 * len(E) * len(sd) + C0 * len(S2) * nu
    return trials


def D5(trials, nJ=6):
    rng = np.random.default_rng(3)
    worst_ratio, worst_vs_bound, worst_vs_11 = 0, 0, 0
    for _ in range(trials):
        r = random.randint(1, 4)
        E = sorted(random.sample(range(-r, r + 1), random.randint(1, 2 * r + 1)))
        pool = [random.randint(-4, 4) for _ in range(random.randint(1, 6))]
        beta = {y: random.choice(pool) for y in E}
        mult = {}
        for y in E:
            mult[y + beta[y]] = mult.get(y + beta[y], 0) + 1
        C0 = max(mult.values())
        C1 = math.sqrt(C0 * len(E))
        s = random.randint(1, 3)
        X = range(-20, 27)
        # tensor K[x,i,j] : D_sT(f,g)(x) = sum K f_i g_j
        K = np.zeros((len(X), nJ, nJ))
        for ix, x in enumerate(X):
            for y in E:
                for sg, xx in ((1, x - s), (-1, x)):
                    i, j = xx + y + beta[y], xx + y
                    if 0 <= i < nJ and 0 <= j < nJ:
                        K[ix, i, j] += sg
        if not K.any():
            continue
        subs = np.array(list(itertools.product([0, 1], repeat=nJ))[1:], dtype=float)
        KA = np.einsum("xij,ai->axj", K, subs)
        KAB = np.einsum("axj,bj->abx", KA, subs)
        nrm = np.sqrt((KAB ** 2).sum(-1))
        sz = subs.sum(1)
        theta = (nrm / np.sqrt(np.outer(sz, sz))).max()
        assert (nrm <= 2 * C1 * np.minimum.outer(sz, sz) + 1e-9).all()
        best = 0
        for _k in range(6):
            f, g = rng.normal(size=nJ), rng.normal(size=nJ)
            f, g = f / np.linalg.norm(f), g / np.linalg.norm(g)
            for _it in range(40):
                f = np.linalg.svd(np.einsum("xij,j->xi", K, g), full_matrices=False)[2][0]
                U, S_, V = np.linalg.svd(np.einsum("xij,i->xj", K, f), full_matrices=False)
                g = V[0]
            best = max(best, S_[0])
        bound = min(4 * (theta * math.log(k) + 2 * C1 / k) for k in np.geomspace(1, 1e4, 400))
        b11 = min(64 * (2 * M + 1) * theta + 256 * C1 * 2.0 ** -M for M in range(0, 30))
        assert best <= bound + 1e-9 and best <= b11 + 1e-9
        worst_ratio = max(worst_ratio, best / theta)
        worst_vs_bound = max(worst_vs_bound, best / bound)
        worst_vs_11 = max(worst_vs_11, best / b11)
    return worst_ratio, worst_vs_bound, worst_vs_11


if __name__ == "__main__":
    print("D1 constant beta, exact:", D1(3000))
    print("D2 localisation to [-2R-1,2R+1], exact:", D2(3000))
    print("D3/D4 weights and L1 estimate, exact:", D34(3000))
    print("D5 max of (bilinear norm)/theta, /(my bound), /(bound (11)):", D5(300))
