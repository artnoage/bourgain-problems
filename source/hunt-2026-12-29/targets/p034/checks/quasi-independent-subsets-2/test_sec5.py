"""Exact tests of Lemmas 5.1 and 5.2 in Z = F_p^n, p = 2, 3 (5 in floating point for 5.1).

A' is given by the family of images (repetitions allowed), all nonzero.
All expectations are computed by enumerating all subsets S of A' (exact rationals where possible).
"""
import random
import sys
from fractions import Fraction as Fr
from itertools import product, combinations
from math import log, exp, cos, pi, factorial, ceil, e as E_

EPS = 1e-10


def add(u, v, p):
    return tuple((x + y) % p for x, y in zip(u, v))


def mul(c, v, p):
    return tuple(c * x % p for x in v)


def span(vs, p, n):
    S = {tuple([0] * n)}
    for v in vs:
        if v not in S:
            S = {add(u, mul(c, v, p), p) for u in S for c in range(p)}
    return frozenset(S)


class Fam:
    def __init__(self, vs, p, n):
        self.vs, self.p, self.n, self.N = vs, p, n, len(vs)
        N = self.N
        self.sp = [None] * (1 << N)
        self.cl = [0] * (1 << N)
        self.sp[0] = span([], p, n)
        memo = {}
        for S in range(1, 1 << N):
            low = S & (-S)
            i = low.bit_length() - 1
            T = self.sp[S ^ low]
            if vs[i] in T:
                self.sp[S] = T
            else:
                key = (T, vs[i])
                if key not in memo:
                    memo[key] = frozenset(add(u, mul(c, vs[i], p), p) for u in T for c in range(p))
                self.sp[S] = memo[key]
        for S in range(1 << N):
            m = 0
            for i in range(N):
                if vs[i] in self.sp[S]:
                    m |= 1 << i
            self.cl[S] = m
        self.pc = [bin(S).count("1") for S in range(1 << N)]

    def E(self, q, f):
        """E f(S), S contains each element with probability q (Fraction or float)"""
        N = self.N
        w = [q ** k * (1 - q) ** (N - k) for k in range(N + 1)]
        return sum(w[self.pc[S]] * f(S) for S in range(1 << N))


def test51(F, rng, stats):
    p, n, N = F.p, F.n, F.N
    ys = list(product(range(p), repeat=n))
    # Re a(y)
    if p == 2:
        val = {0: Fr(1), 1: Fr(-1)}
    elif p == 3:
        val = {0: Fr(1), 1: Fr(-1, 2), 2: Fr(-1, 2)}
    else:
        val = {k: cos(2 * pi * k / p) for k in range(p)}
    re = [[val[sum(a * b for a, b in zip(v, y)) % p] for v in F.vs] for y in ys]
    # rho(S)
    rho = [0] * (1 << N)
    for row in re:
        pr = [1] * (1 << N)
        for S in range(1, 1 << N):
            low = S & (-S)
            i = low.bit_length() - 1
            pr[S] = pr[S ^ low] * (1 + row[i])
        for S in range(1 << N):
            rho[S] += pr[S]
    rho = [r / len(ys) if p > 3 else Fr(r, len(ys)) for r in rho]
    for S in range(1 << N):
        assert rho[S] >= 1 - (EPS if p > 3 else 0)
        for i in range(N):
            if not S >> i & 1:
                r2 = rho[S | 1 << i]
                tol = EPS if p > 3 else 0
                assert rho[S] <= r2 + tol and r2 <= 2 * rho[S] + tol  # (A.1)
                if not F.cl[S] >> i & 1:
                    assert abs(r2 - rho[S]) <= tol  # h_a(S)=0
    c = [F.pc[F.cl[S]] for S in range(1 << N)]
    for _ in range(6):
        t = Fr(rng.randint(1, 100), 200)
        q2 = 2 * t
        w = [t ** k * (1 - t) ** (N - k) for k in range(N + 1)]
        w2 = [q2 ** k * (1 - q2) ** (N - k) for k in range(N + 1)]
        R = sum(w[F.pc[S]] * rho[S] for S in range(1 << N))
        # R(t) directly
        Rd = 0
        dR = 0
        for row in re:
            pr = 1
            for x in row:
                pr *= 1 + t * x
            Rd += pr
            for i in range(N):
                pr = row[i]
                for k in range(N):
                    if k != i:
                        pr *= 1 + t * row[k]
                dR += pr
        Rd = Rd / len(ys)
        dR = dR / len(ys)
        assert abs(float(R - Rd)) < 1e-9
        lhs = sum(w[F.pc[S]] * rho[S] * c[S] for S in range(1 << N)) / R
        rhs = sum(w2[F.pc[S]] * c[S] for S in range(1 << N))
        assert float(dR / R) <= float(lhs) + EPS
        assert float(lhs) <= float(rhs) + EPS
        # domination for each a separately
        for i in range(N):
            l1 = sum(w[F.pc[S]] * rho[S] for S in range(1 << N) if F.cl[S] >> i & 1) / R
            r1 = sum(w2[F.pc[S]] for S in range(1 << N) if F.cl[S] >> i & 1)
            assert float(l1) <= float(r1) + EPS
        # Lemma 5.1 with tau = t
        tau = float(t)
        L = log(sum(exp(tau * float(sum(row))) for row in re) / len(ys))
        RHS = tau * tau * N / 2 + tau * float(rhs)
        assert L <= RHS + EPS
        stats["5.1 max ratio"] = max(stats.get("5.1 max ratio", 0), L / RHS)
        stats["5.1"] = stats.get("5.1", 0) + 1


def subspaces_all(p, n):
    seen = {span([], p, n)}
    stack = list(seen)
    vecs = list(product(range(p), repeat=n))
    while stack:
        U = stack.pop()
        for v in vecs:
            if v not in U:
                U2 = frozenset(add(u, mul(c, v, p), p) for u in U for c in range(p))
                if U2 not in seen:
                    seen.add(U2)
                    stack.append(U2)
    return seen


_subs = {}


def test52(F, rng, stats):
    p, n, N = F.p, F.n, F.N
    full = (1 << N) - 1
    # letters
    B = [0] * (1 << N)
    for S in range(1 << N):
        b = 0
        for i in range(N):
            if S >> i & 1 and F.cl[S ^ (1 << i)] >> i & 1:
                b |= 1 << i
        B[S] = b
    # (A.3), sharp form: int_0^{K'} E (D_a(u)-1)^+ du <= K'
    for a in range(N):
        tot = Fr(0)
        for S in range(1 << N):
            if S >> a & 1:
                continue
            if F.cl[S] >> a & 1:
                D = 0
            else:
                D = F.pc[F.cl[S | 1 << a] & ~F.cl[S]]
                assert D >= 1
            if D > 1:
                k = F.pc[S]
                tot += (D - 1) * Fr(factorial(k) * factorial(N - 1 - k), factorial(N))
        assert tot <= 1
        stats["A3 max"] = max(stats.get("A3 max", 0), float(tot))
    if (p, n) not in _subs:
        _subs[(p, n)] = subspaces_all(p, n)
    # smallest K' >= 1 with (b)
    K = 1.0
    for U in _subs[(p, n)]:
        if len(U) > 1:
            K = max(K, sum(1 for v in F.vs if v in U) / log(len(U)))
    s = rng.choice([1.0, 0.7, 0.4]) / (8 * log(p))
    c = [F.pc[F.cl[S]] for S in range(1 << N)]
    ECs = F.E(s / K, lambda S: c[S])
    rho = min(1.0, ECs / N)
    assert rho > 0
    H = 16 / rho * log(p)
    assert K >= 2 * s and H * K >= 2

    # data for each S: L, L_H, L', L_b
    def data(S, HK):
        L = S & ~B[S]
        LH = 0
        deg = {}
        for i in range(N):
            if L >> i & 1:
                d = F.pc[F.cl[S] & ~F.cl[S ^ (1 << i)]]
                deg[i] = d
                if d > HK:
                    LH |= 1 << i
        return L, LH, deg

    # Since H K' > |A'| in small examples, step (ii) would be empty. Use also smaller thresholds h
    # for (A.4): int_s^{2s} E|L_h(u)| du <= (2s/K)|A'| * (2/H) with H = h/K, h >= 2.
    grid = 40
    for h in (2.0, 3.0, H * K):
        Hh = h / K
        integ = 0.0
        for g in range(grid):
            u = s + s * (g + 0.5) / grid
            integ += s / grid * F.E(u / K, lambda S: F.pc[data(S, h)[1]] if S else 0)
        assert integ <= (2 * s / K) * N * (2 / Hh) + 1e-6
        stats["A4 ratio"] = max(stats.get("A4 ratio", 0), integ / ((2 * s / K) * N * (2 / Hh)))
    # choose u with (A.4)
    us = [s + s * g / 10 for g in range(11)]
    HK = H * K
    u = None
    for x in us:
        if F.E(x / K, lambda S: F.pc[data(S, HK)[1]] if S else 0) <= 4 * N / HK + EPS:
            u = x
            break
    assert u is not None
    q = u / K
    ECu = F.E(q, lambda S: c[S])
    # (A.2)
    EB = F.E(q, lambda S: F.pc[B[S]])
    assert EB <= q * ECu + EPS
    # (iii)
    def capY(S):
        L, LH, deg = data(S, HK)
        return F.pc[F.cl[B[S] | LH]]
    EY = F.E(q, capY)
    assert EY <= 0.25 * ECu + rho / 4 * N + EPS
    k = int(max(2, ceil(8 * s * H / rho - 1e-12)))

    def Lb(S):
        """L_b for b in cl(S), by the definition with closures; checked against linear algebra"""
        L, LH, deg = data(S, HK)
        res = {}
        for b in range(N):
            if F.cl[S] >> b & 1:
                m = 0
                for i in range(N):
                    if L >> i & 1 and not F.cl[S ^ (1 << i)] >> b & 1:
                        m |= 1 << i
                res[b] = m
        return L, LH, deg, res

    def counts(S):
        L, LH, deg, res = Lb(S)
        Lp = L & ~LH
        c1 = sum(1 for m in res.values() if m & Lp)
        tot = sum(F.pc[m & Lp] for m in res.values())
        assert tot == sum(deg[i] for i in deg if Lp >> i & 1)
        assert tot <= HK * F.pc[S] + EPS
        c2 = sum(1 for m in res.values() if 1 <= F.pc[m & Lp] <= k)
        c3 = sum(F.pc[m & Lp] / k * (1 - 1 / k) ** (F.pc[m & Lp] - 1) for m in res.values()
                 if m & Lp)
        return c1, c2, c3

    memo = {S: counts(S) for S in range(1 << N)}
    E1 = F.E(q, lambda S: memo[S][0])
    E2 = F.E(q, lambda S: memo[S][1])
    E3 = F.E(q, lambda S: memo[S][2])
    assert E1 >= 0.5 * ECu - EPS
    assert E2 >= rho / 4 * N - EPS
    rho1 = rho / (8 * E_ * k)
    assert E3 >= 2 * rho1 * N - EPS
    c1 = rho1 / (2 * s)
    # find a realisation of (S, X_0) with the required property (exists by the mean value argument)
    found = False
    order = list(range(1 << N))
    rng.shuffle(order)
    for S in order:
        L, LH, deg, res = Lb(S)
        Lp = [i for i in range(N) if (L & ~LH) >> i & 1]
        # linear algebra check of the coefficients
        spB = F.sp[B[S]]
        for b, m in res.items():
            ls = [i for i in range(N) if L >> i & 1]
            sols = []
            for co in product(range(p), repeat=len(ls)):
                v = F.vs[b]
                for ci, i in zip(co, ls):
                    v = add(v, mul((-ci) % p, F.vs[i], p), p)
                if v in spB:
                    sols.append(co)
            assert len(sols) == 1
            assert m == sum(1 << i for ci, i in zip(sols[0], ls) if ci)
            res[b] = (m, dict(zip(ls, sols[0])))
        for r in range(len(Lp) + 1):
            for X0 in combinations(Lp, r):
                mX = sum(1 << i for i in X0)
                deg1 = {x: [] for x in X0}
                for b, (m, co) in res.items():
                    if F.pc[m & mX] == 1:
                        x = [i for i in X0 if m >> i & 1][0]
                        deg1[x].append(b)
                if sum(len(v) for v in deg1.values()) - c1 * K * F.pc[S] >= rho1 * N:
                    found = True
                    X1 = [x for x in X0 if len(deg1[x]) >= c1 * K]
                    m1 = len(X1)
                    assert m1 >= 1 and m1 >= rho1 * N / HK - EPS
                    rest = [i for i in range(N) if (L >> i & 1) and i not in X0]
                    Vp = span([F.vs[i] for i in range(N) if B[S] >> i & 1] +
                              [F.vs[i] for i in rest], p, n)
                    # X_0 independent modulo V'
                    U = Vp
                    for x in X0:
                        assert F.vs[x] not in U
                        U = frozenset(add(w, mul(cc, F.vs[x], p), p) for w in U for cc in range(p))
                    for x in X1:
                        best = 0
                        for nn in range(1, p):
                            cs = [b for b in range(N)
                                  if add(F.vs[b], mul(-nn % p, F.vs[x], p), p) in Vp]
                            good = [b for b in deg1[x] if res[b][1][x] == nn]
                            assert set(good) <= set(cs)
                            best = max(best, len(cs))
                        assert best >= c1 * K / (p - 1) - EPS
                    break
            if found:
                break
        if found:
            break
    assert found
    stats["5.2"] = stats.get("5.2", 0) + 1


def main(seed, count):
    rng = random.Random(seed)
    stats = {}
    for it in range(count):
        p = rng.choice([2, 2, 3, 3, 5])
        n = rng.randint(1, {2: 5, 3: 3, 5: 2}[p])
        N = rng.randint(1, 9)
        pool = [v for v in product(range(p), repeat=n) if any(v)]
        vs = [rng.choice(pool) for _ in range(N)]
        F = Fam(vs, p, n)
        test51(F, rng, stats)
        if p <= 3:
            test52(F, rng, stats)
    print(seed, stats)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
