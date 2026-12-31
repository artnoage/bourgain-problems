"""Tests for Section 2 (auditor's own code).
A. exact finite model of Lemma 2.1: E=F_q^{D0}, "v(g) in V up to eps" replaced by v(g) in V, exact weights;
   worst case of (b) over all T_V.
B. metric part of Lemma 2.1: D0=2, real widths eps_l=eps_*^{M^{l-D0}}, exact rational slopes with 4096-bit scales.
C. Lemma 2.2 and the norm of Ad(h) (mpmath)."""
import itertools
import random
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np

rng = random.Random(11)


# ---------------- A
def span_set(vecs, q, D):
    S = {tuple([0] * D)}
    for v in vecs:
        if v in S:
            continue
        S = {tuple((a + t * b) % q for a, b in zip(s, v)) for s in S for t in range(q)}
    return frozenset(S)


def all_subspaces(q, D):
    vecs = [v for v in itertools.product(range(q), repeat=D) if any(v)]
    lev = {0: {frozenset([tuple([0] * D)])}}
    for l in range(1, D + 1):
        lev[l] = set()
        for U in lev[l - 1]:
            for v in vecs:
                if v not in U:
                    lev[l].add(frozenset(tuple((a + t * b) % q for a, b in zip(s, v)) for s in U for t in range(q)))
    return lev


def experiment(q, D, j, lev, theta, spread, order):
    """measure on Gr(j): weights 2^-k; returns (bad mass, bound sum #L_l theta_{l-1}, unassigned mass, #L)"""
    Gr = list(lev[j])
    G = rng.sample(Gr, min(len(Gr), rng.randint(3, 40)))
    w = [Fr(1, 2 ** rng.randint(0, spread)) for _ in G]
    tot = sum(w)
    w = [x / tot for x in w]
    th = {l: theta ** (3 ** (D - l)) for l in range(0, D + 1)}
    assigned = {}
    chosen = []
    for l in range(1, D + 1):
        cand = list(lev[l])
        if order == "random":
            rng.shuffle(cand)
        while True:
            best = None
            for U in cand:
                m = sum((w[i] for i, g in enumerate(G) if i not in assigned and g <= U), Fr(0))
                if m >= th[l] and m > 0:
                    if order == "random":
                        best = (m, U)
                        break
                    if best is None or m < best[0]:     # smallest admissible: adversarial choice
                        best = (m, U)
            if best is None:
                break
            chosen.append((l, best[1]))
            for i, g in enumerate(G):
                if i not in assigned and g <= best[1]:
                    assigned[i] = len(chosen) - 1
    un = sum((w[i] for i in range(len(G)) if i not in assigned), Fr(0))
    bad = Fr(0)
    bound = Fr(0)
    for k, (l, U) in enumerate(chosen):
        if l >= 2:
            bound += th[l - 1]
        mem = [i for i in assigned if assigned[i] == k]
        hyp = [H for H in lev[l - 1] if H <= U]
        bad += max(sum((w[i] for i in mem if G[i] <= H), Fr(0)) for H in hyp)
        # members must not lie in chosen smaller spaces
        assert all(not any(G[i] <= U2 for (l2, U2) in chosen[:k]) for i in mem)
    return bad, bound, un, len(chosen), sum(th[l] ** 2 for l in range(2, D + 1)), th


def testA():
    n = 0
    worst = 0
    for q, D in ((2, 3), (3, 3), (2, 4)):
        lev = all_subspaces(q, D)
        for j in (1, 2):
            for theta in (Fr(1, 2), Fr(1, 3), Fr(1, 6)):
                for spread in (1, 4, 12, 40, 90):
                    for order in ("random", "min"):
                        for _ in range(3 if D == 4 else 12):
                            bad, bound, un, k, s2, th = experiment(q, D, j, lev, theta, spread, order)
                            assert un < th[D]
                            assert bad <= bound <= s2
                            assert k <= sum(1 / th[l] for l in range(1, D + 1))
                            n += 1
                            worst = max(worst, float(bad / s2))
    print("A. finite model: %d experiments, bad mass <= sum #L_l theta_{l-1} <= sum theta_l^2 in all; largest bad/bound %.3f" % (n, worst))


# ---------------- B : D0=2, M=8.  E=R^2, v(g)=R(1,t_g), t_g rational.
def testB():
    E = 4096
    M, D0 = 8, 2
    e2, e1, e0 = Fr(1, 2 ** E), Fr(1, 2 ** (E // 8)), Fr(1, 2 ** (E // 64))
    eo = Fr(1, 2 ** (E // 512))
    cnt = 0
    for trial in range(300):
        # multi-scale clusters: centre + offsets of size 2^-k with k random between 0 and 4200
        n = rng.randint(3, 25)
        t = []
        c = Fr(rng.randint(-100, 100), 101)
        for _ in range(n):
            k = rng.choice([0, 1, 5, 9, 30, 60, 70, 200, 500, 511, 513, 600, 2000, 4095, 4097, 4200])
            t.append(c + Fr(rng.randint(-7, 7), 8) / 2 ** k)
        w = [Fr(1, 2 ** rng.randint(0, 20)) for _ in t]
        s = sum(w)
        w = [x / s for x in w]
        theta = Fr(1, rng.randint(2, 6))
        th = {2: theta, 1: theta ** 3}
        # l=1: a line R(1,x): distance of the unit vector (1,t)/|(1,t)| is |t-x|/(|(1,t)||(1,x)|)
        assigned = {}
        lines = []

        def inG(tt, x, eps):
            return (tt - x) ** 2 <= eps ** 2 * (1 + tt ** 2) * (1 + x ** 2)
        while True:
            ok = None
            for i in range(n):          # candidate centres: the points themselves and midpoints
                for x in [t[i]] + [(t[i] + t[k]) / 2 for k in range(n)]:
                    mem = [k for k in range(n) if k not in assigned and inG(t[k], x, e1)]
                    if mem and sum(w[k] for k in mem) >= th[1]:
                        ok = (x, mem)
                        break
                if ok:
                    break
            if not ok:
                break
            for k in ok[1]:
                assigned[k] = len(lines)
            lines.append(ok[0])
        rest = [k for k in range(n) if k not in assigned]
        full = sum(w[k] for k in rest) >= th[2]
        # condition (b) for the spaces of dimension 1: T=projection to the orthogonal complement of R(1,z)
        for a, x in enumerate(lines):
            mem = [k for k in range(n) if assigned.get(k) == a]
            for z in [t[k] for k in mem] + [x, x + Fr(1, 2 ** 300), x + Fr(1, 2 ** 5000)]:
                good = [k for k in mem if inG(t[k], z, e2)]
                if good:
                    assert inG(x, z, eo)      # then |T w|<=eps0 for the unit vector w of R(1,x)
                    cnt += 1
        # for the plane: if the members of A lie eps_*-close to a line, their mass is < theta_1 (up to candidates)
        if full:
            for z in [t[k] for k in rest]:
                m = sum(w[k] for k in rest if inG(t[k], z, e2))
                assert m < th[1]
                cnt += 1
    print("B. metric model D0=2 with the true widths: %d conditions checked" % cnt)


# ---------------- C
def testC():
    mp.mp.dps = 120
    nr = np.random.default_rng(1)

    def rotm(d):
        Q, R = np.linalg.qr(nr.normal(size=(d, d)))
        return mp.matrix(Q.tolist())

    def orth(Q):
        # re-orthonormalise in high precision
        d = Q.rows
        cols = []
        for j in range(d):
            v = [Q[i, j] for i in range(d)]
            for _ in range(2):
                for u in cols:
                    s = sum(a * b for a, b in zip(u, v))
                    v = [a - s * b for a, b in zip(v, u)]
            nn = mp.sqrt(sum(a * a for a in v))
            cols.append([a / nn for a in v])
        M = mp.matrix(d, d)
        for j in range(d):
            for i in range(d):
                M[i, j] = cols[j][i]
        return M

    def T(c, d):
        M = mp.eye(d + 2)
        n2 = sum(a * a for a in c)
        for i in range(d):
            M[i, d + 1] = c[i]
            M[d, i] = 2 * c[i]
        M[d, d + 1] = n2
        return M

    def word(p, q, lam, O, d):
        JJ = mp.eye(d + 2)
        JJ[d, d] = JJ[d + 1, d + 1] = 0
        JJ[d, d + 1] = JJ[d + 1, d] = 1
        D = mp.eye(d + 2)
        for i in range(d):
            for j in range(d):
                D[i, j] = O[i, j]
        D[d, d], D[d + 1, d + 1] = lam, 1 / lam
        return T(p, d) * D * JJ * T([-a for a in q], d)

    def normAd(M):
        A = np.array([[float(M[i, j]) for j in range(M.cols)] for i in range(M.rows)])
        return A

    d, p = 5, 2
    worst_ratio, best = 0, None
    print("C. norm of Ad(h) for h with lambda=10^-k: |Ad(h)|*lambda and |h~|^2*lambda^2 (naive bound)")
    pairs = list(itertools.combinations(range(d + 2), 2))
    for k in (2, 4, 8, 16):
        lam = mp.mpf(10) ** (-k)
        pp, qq = [list(map(mp.mpf, x)) for x in nr.uniform(-.5, .5, size=(2, d)).tolist()]
        O = orth(rotm(d))
        H = word(pp, qq, lam, O, d)
        mx = mp.mpf(0)
        fro = mp.mpf(0)
        for (i, j) in pairs:
            for (a, b) in pairs:
                m = H[i, a] * H[j, b] - H[i, b] * H[j, a]
                fro += m * m
        hh = sum(H[i, a] ** 2 for i in range(d + 2) for a in range(d + 2))
        print("   k=%2d  |Ad(h)|_F*lam = %s   |h~|_F^2*lam^2 = %s" % (k, mp.nstr(mp.sqrt(fro) * lam, 5), mp.nstr(hh * lam ** 2, 5)))
    # Lemma 2.2
    okc = 0
    for trial in range(40):
        lam1, lam2 = [mp.mpf(10) ** (-20) * mp.mpf(float(x)) for x in nr.uniform(.5, 2, size=2)]
        ph, qh, p2, q2 = [list(map(mp.mpf, x)) for x in nr.uniform(-.5, .5, size=(4, d)).tolist()]
        # theta: force one of the distances to be small
        th = mp.mpf(10) ** (-2)
        q2 = [a + th * b for a, b in zip(qh, [mp.mpf(1)] + [mp.mpf(0)] * (d - 1))]
        if trial % 2:
            p2 = [a + th * b for a, b in zip(ph, [mp.mpf(0)] * (d - 1) + [mp.mpf(1)])]
        H, H2 = word(ph, qh, lam1, orth(rotm(d)), d), word(p2, q2, lam2, orth(rotm(d)), d)

        def inv(H):
            G = mp.zeros(d + 2)
            for i in range(d):
                G[i, i] = -2
            G[d, d + 1] = G[d + 1, d] = 1
            Gi = mp.zeros(d + 2)
            for i in range(d):
                Gi[i, i] = mp.mpf(-1) / 2
            Gi[d, d + 1] = Gi[d + 1, d] = 1
            return Gi * H.T * G
        g = H * inv(H2)
        gi = H2 * inv(H)

        def fix(g):
            v = mp.matrix([mp.mpf(str(x)) for x in nr.normal(size=d + 2)])
            for _ in range(12):
                v = g * v
                m = max(abs(v[i]) for i in range(d + 2))
                v = v / m
            w = g * v
            i = max(range(d + 2), key=lambda i: abs(v[i]))
            return [v[i] / v[d + 1] for i in range(d)], abs(w[i] / v[i])
        P, l1 = fix(g)
        Q, l2 = fix(gi)
        dP = mp.sqrt(sum((a - b) ** 2 for a, b in zip(P, ph)))
        dQ = mp.sqrt(sum((a - b) ** 2 for a, b in zip(Q, p2)))
        t = 1 / l1
        assert abs(l1 / l2 - 1) < mp.mpf(10) ** (-20)
        assert dP < 100 * lam1 / th and dQ < 100 * lam2 / th
        assert lam1 * lam2 / 1000 < t < 1000 * lam1 * lam2 / th ** 4
        okc += 1
    print("   Lemma 2.2: %d random pairs (lambda~1e-20, theta=1e-2): loxodromic, |P-p_h|,|Q-p_h'| <= C lambda/theta, c lambda^2 <= t <= C lambda^2/theta^4" % okc)


testA()
testB()
testC()
