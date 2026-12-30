"""
(h): follow Hamiltonians with monomials of the critical kinds over two levels, with the TRUE parameters
s = 1/1000, c' = 1/1000, m_0 = 2*10^7, J_{-1} = 2^5000, J_0 = 2^20000, J_1 = 2^80000, J_2 = 2^320000.
Sites are exact integers (up to 330000 bits), coefficients are positive numbers in log2 (worst case: no cancellations,
every good divisor is replaced by its bound 3/chi_n).  Norms are computed from the definitions (4.6), class by class.

Checked at each level:
  (i)   ||[[E_i]]'|| <= ||hat e_i|| for the first substeps (partial sums of the Lie series up to second order);
        the majorant is computed with the bound 128/(s delta^3) ||f|| for ||P_delta(f)|| of Lemma 4.5
  (ii)  norms of level n+1 of rho^{-1} Q' : |m|>=2 and a>=3 parts, against eps_{n+1}/4   (4.17)
  (iii) norm of level n+1 of a bad class: loss factor <= 3*2^{0.105 m_n}
"""
import random, math, sys, time
from collections import defaultdict

s = 1e-3
cp = 1e-3
m0 = 2 * 10 ** 7
D = 4 / (15 * s * cp)
LE = math.log2(math.e)


def mn(n):
    return 4 ** n * m0


def lJ(n):
    return cp * mn(n) if n >= 0 else cp * m0 / 4


def sig(n):
    x = 1.0
    for i in range(n):
        x -= 804 * 2.0 ** (-i - 13)
    return x


def dl(n):
    return 2.0 ** (-n - 13)


class Sites:
    def __init__(self):
        self.j = []
        self.lg = []
        self.idx = {}

    def add(self, j):
        if j in self.idx:
            return self.idx[j]
        self.idx[j] = len(self.j)
        self.j.append(j)
        b = j.bit_length()
        if b > 60:
            self.lg.append((b - 60) + math.log2(j >> (b - 60)))
        else:
            self.lg.append(math.log2(j))
        return len(self.j) - 1


def lsum(xs):
    if not xs:
        return -math.inf
    M = max(xs)
    if M == -math.inf:
        return M
    return M + math.log2(sum(2.0 ** (x - M) for x in xs if x > M - 200))


class Ctx:
    def __init__(self, S, M):
        self.S = S
        self.M = M  # I_j = j^{-M}

    def lI(self, a):
        return -self.M * self.S.lg[a]

    def lbeta(self, n, a):
        return D * max(0.0, self.S.lg[a] - lJ(n - 1))

    def p(self, mu):
        return sum(self.S.j[a] * l for a, l, m in mu)

    def low(self, n, a):
        return self.S.lg[a] <= lJ(n)

    def cls(self, n, mu):
        lo = tuple((a, l) for a, l, m in mu if l and self.low(n, a))
        q = sum(l for a, l, m in mu if not self.low(n, a))
        P = sum(self.S.j[a] * l for a, l, m in mu if not self.low(n, a))
        return (lo, q, P)

    def lg_g(self, n, mu):
        P = abs(self.p(mu))
        if P == 0:
            return 0.0
        b = P.bit_length()
        x = (b - 60 + math.log2(P >> (b - 60))) if b > 60 else math.log2(P)
        x -= lJ(n - 1)
        # log2(1+2^x)
        t = x + math.log2(1 + 2.0 ** (-x)) if x > 0 else (math.log2(1 + 2.0 ** x) if x > -60 else 0.0)
        return s * D * t

    def anum(self, n, mu):
        return sum(abs(l) + 2 * m for a, l, m in mu if not self.low(n, a))

    def term(self, n, mu, c, k, sg, version):
        """log2 of the summand of (4.6) for row k (site id)"""
        lIk = self.lI(k)
        W = max(0.0, max((lIk - self.lI(a)) / 2 for a, l, m in mu))
        w = sum((abs(l) + 2 * m) * (sg * LE + self.lbeta(n, a)) for a, l, m in mu)
        kap = self.S.lg[k] if version == 0 else 0.0
        return s * (kap - lIk - 2 * self.lbeta(n, k) + W + c + w)

    def norm(self, n, H, sg, version, classes=False):
        """class function (log2) and its g_n-norm (log2)"""
        rows = defaultdict(lambda: defaultdict(list))
        gg = {}
        for mu, c in H.items():
            if not mu:
                continue
            cc = self.cls(n, mu)
            if cc not in gg:
                gg[cc] = self.lg_g(n, mu)
            for a, l, m in mu:
                rows[cc][a].append(self.term(n, mu, c, a, sg, version))
        f = {cc: max(lsum(v) for v in r.values()) for cc, r in rows.items()}
        tot = lsum([f[cc] + gg[cc] for cc in f])
        if classes:
            return tot, f, gg
        return tot

    def norm2(self, n, H, sg):
        return lsum([self.norm(n, H, sg, 0), self.norm(n, H, sg, 1)])


def mk(d):
    """dict a -> [l,m] to tuple"""
    return tuple(sorted((a, x[0], x[1]) for a, x in d.items() if x[0] or x[1]))


def mulmono(mu, nu, lvs):
    """product of e_mu e_nu as list (monomial, log2 coeff), formula (4.2)"""
    d = {a: [l, m] for a, l, m in mu}
    cs = []
    for a, l, m in nu:
        if a in d:
            l0, m0_ = d[a]
            c = (abs(l0) + abs(l) - abs(l0 + l)) // 2
            d[a] = [l0 + l, m0_ + m]
            if c:
                cs.append((a, c))
        else:
            d[a] = [l, m]
    res = [(dict((a, list(x)) for a, x in d.items()), 0.0)]
    for a, c in cs:
        new = []
        for dd, co in res:
            for q in range(c + 1):
                e = dict((b, list(x)) for b, x in dd.items())
                e[a][1] += q
                new.append((e, co + math.log2(math.comb(c, q)) + q * lvs))
        res = new
    return [(mk(dd), co) for dd, co in res]


def absbr(ctx, G, F, lvs, cut=None):
    """|{G,F}| : sum over factors x' of G with the absolute vector field of F. positive coefficients, log2"""
    out = {}

    def put(mu, c):
        if not mu:
            return
        o = out.get(mu)
        out[mu] = c if o is None else lsum([o, c])

    for mu, g in G.items():
        dm = {a: (l, m) for a, l, m in mu}
        for nu, f in F.items():
            for a, l2, m2 in nu:
                if a not in dm:
                    continue
                l1, m1 = dm[a]
                lI = ctx.lI(a)
                # {e_mu,e_nu}_a = i/I_a * (m1 * (y -> -l2)... ) : use canonical form
                # d_theta mu * d_y nu - d_y mu * d_theta nu for the (theta,y)-form: here with monomials:
                # {y, e_nu} = -i/I l2 e_nu ; factor y of mu
                rest = lambda dl_, dm_: tuple((b, x - (dl_ if b == a else 0), y - (dm_ if b == a else 0)) for b, x, y in mu)
                if m1 and l2:
                    r = tuple(t for t in rest(0, 1) if t[1] or t[2])
                    for x, co in mulmono(r, nu, lvs):
                        put(x, g + f + co - lI + math.log2(m1 * abs(l2)))
                if l1:
                    sg = 1 if l1 > 0 else -1
                    r = tuple(t for t in rest(sg, 0) if t[1] or t[2])
                    # {z^{sg}, e_nu}: m2 z^{sg} e_{l2,m2-1} + vs*|l2| (if sign(l2) = -sg) e_{l2+sg, m2}
                    if m2:
                        nn = tuple((b, x, y - (1 if b == a else 0)) for b, x, y in nu)
                        nn = tuple(t for t in nn if t[1] or t[2])
                        for x1, c1 in mulmono(((a, sg, 0),), nn, lvs):
                            for x, co in mulmono(r, x1, lvs):
                                put(x, g + f + c1 + co - lI + math.log2(abs(l1) * m2))
                    if l2 * sg < 0:
                        nn = tuple((b, x + (sg if b == a else 0), y) for b, x, y in nu)
                        nn = tuple(t for t in nn if t[1] or t[2])
                        for x, co in mulmono(r, nn, lvs):
                            put(x, g + f + co + lvs - lI + math.log2(abs(l1) * abs(l2)))
    return out


def addH(*Hs):
    out = {}
    for H, shift in Hs:
        for mu, c in H.items():
            o = out.get(mu)
            out[mu] = c + shift if o is None else lsum([o, c + shift])
    return out


def typeR(ctx, n, mu):
    return sum(m for a, l, m in mu) <= 1 and ctx.anum(n, mu) <= 2


def initial(ctx, rng, n, kinds, eps_log):
    """random critical monomials, normalised to the norm 2^{eps_log} of level n, sigma_n"""
    S = ctx.S
    H = {}

    def rnd(lo, hi):
        """random integer with log2 in (lo,hi)"""
        e = rng.uniform(lo, hi)
        k = int(e)
        return max(1, (1 << k) + rng.getrandbits(max(1, k)))

    Jm, J0, J1, J2 = lJ(n - 1), lJ(n), lJ(n + 1), lJ(n + 2)
    lowj = lambda: S.add(rng.choice([1, 2, 3, 5, rng.randint(1, 50), rnd(5, Jm), rnd(Jm, J0)]))
    zones = [(J0, J1), (J0, J0 + 3), (J1 - 3, J1), (J1, J1 + 3), (J1, J2), (J2, J2 + 1000)]

    def put(d):
        mu = mk(d)
        if mu:
            H[mu] = 0.0
            H[tuple((a, -l, m) for a, l, m in mu)] = 0.0

    def addl(d, a, l=0, m=0):
        x = d.setdefault(a, [0, 0])
        x[0] += l
        x[1] += m

    for kd in kinds:
        d = {}
        if kd == "pair":  # low part + e_a - e_{a+p}, several a with the same p
            base = {}
            for _ in range(rng.randint(1, 3)):
                addl(base, lowj(), rng.choice([-2, -1, 1, 2]))
            p = rng.choice([1, 2, 7, sum(S.j[a] * x[0] for a, x in base.items())])
            for _ in range(rng.randint(2, 5)):
                a = rnd(*rng.choice(zones))
                if a + p < 1 or p == 0:
                    continue
                d = {b: list(x) for b, x in base.items()}
                addl(d, S.add(a), 1)
                addl(d, S.add(a + p), -1)
                put(d)
        elif kd == "one":  # one high mode, others low
            for _ in range(rng.randint(1, 4)):
                addl(d, lowj(), rng.choice([-2, -1, 1, 2, 3]))
            addl(d, S.add(rnd(*rng.choice(zones))), 1)
            put(d)
        elif kd == "onecomp":  # one high mode with momentum compensated by r factors at a low site i
            r = rng.choice([2, 3, 10, 1000])
            i = rnd(*rng.choice([(Jm, J0), (J0 - 4, J0)]))
            addl(d, S.add(i), r)
            addl(d, S.add(r * i + rng.choice([-1, 0, 1])), -1)
            put(d)
        elif kd == "three":  # three or more high modes
            a = rnd(*rng.choice(zones[:4]))
            q = rng.choice([1, 2, 3])
            addl(d, S.add(a), q)
            addl(d, S.add(q * a + rng.choice([-1, 0, 1, 5])), -1)
            addl(d, S.add(rnd(*rng.choice(zones[:4]))), 0, rng.choice([0, 0, 1]))
            if rng.random() < 0.5:
                addl(d, lowj(), rng.choice([-1, 1]))
            put(d)
        elif kd == "yy":
            addl(d, S.add(rnd(*rng.choice(zones))), 0, 1)
            addl(d, rng.choice([lowj(), S.add(rnd(*rng.choice(zones)))]), 0, 1)
            if rng.random() < 0.3:
                addl(d, lowj(), 1)
            put(d)
        elif kd == "y":
            addl(d, S.add(rnd(*rng.choice(zones))), 0, 1)
            addl(d, lowj(), rng.choice([0, 1, -2]))
            put(d)
        elif kd == "low":
            for _ in range(rng.randint(1, 4)):
                addl(d, lowj(), rng.choice([-2, -1, 1, 2, 3]))
            put(d)
    # normalise: every monomial gets the same g-weighted share
    nn = len(H)
    out = {}
    for mu in H:
        best = max(ctx.term(n, mu, 0.0, a, sig(n), v) for a, l, m in mu for v in (0, 1)) + ctx.lg_g(n, mu)
        out[mu] = (eps_log - math.log2(2 * nn) - best) / s
    return out


def level(ctx, rng, n, H, substeps=2, bad=lambda c: False, verbose=True, maxterms=4000):
    m = mn(n)
    eps = 1 - m / 100
    eps1 = 1 - mn(n + 1) / 100
    lvs = -m / 30 / s
    chi = -3.9 * m
    d = dl(n)
    sg = sig(n)
    R = {mu: c for mu, c in H.items() if typeR(ctx, n, mu)}
    Qq = {mu: c for mu, c in H.items() if not typeR(ctx, n, mu)}
    rn, qn = ctx.norm2(n, R, sg), ctx.norm2(n, Qq, sg)
    assert rn <= eps + 1e-6 and qn <= eps + 1e-6, (rn, qn, eps)
    good = lambda mu: any(l for a, l, mm in mu) and typeR(ctx, n, mu) and not bad(ctx.cls(n, mu))
    Y = {mu: c for mu, c in R.items() if good(mu)}
    Tt = dict(H)
    yhat = rn
    ehat = []
    parts = [(H, 0.0)]
    cur = sg
    for i in range(substeps):
        if not Y:
            break
        F = {mu: c + math.log2(3) - chi for mu, c in Y.items()}
        # E_i up to second order, absolute values: {T,F} + 1/2 {{T,F},F} + 1/2 {Y,F} + 1/6 {{Y,F},F}
        B1 = absbr(ctx, Tt, F, lvs)
        E = addH((B1, 0.0), (absbr(ctx, Y, F, lvs), -1.0))
        if len(B1) * len(F) < 60000:
            E = addH((E, 0.0), (absbr(ctx, B1, F, lvs), -1.0))
        cur -= 4 * d
        eN = ctx.norm2(n, E, cur)
        # hat e_i:  ||P_delta(f)|| >= first order part; use the bound 128/(s d^3)*||f|| for the norm of P_delta
        fN = s * math.log2(3) - s * chi + yhat
        tot = lsum([rn, qn] + ehat)
        eh = 1 + math.log2(128 / s) - 3 * math.log2(d) + fN + tot
        assert eN <= eh, ("majorant", i, eN, eh)
        assert eh <= -0.006 * (i + 1) * m + rn + 1e-6
        ehat.append(eh)
        yhat = eh
        if verbose:
            print(f"   level {n} substep {i}: |F|={len(F)} |E|={len(E)}  ||E||=2^{eN:.0f}  majorant 2^{eh:.0f}  bound 2^{-0.006*(i+1)*m+rn:.0f}")
        T2 = dict(Tt)
        for mu in Y:
            T2.pop(mu, None)
        Tt = addH((T2, 0.0), (E, 0.0))
        Y = {mu: c for mu, c in E.items() if good(mu)}
        if len(Tt) > maxterms:
            break
    # transition
    rho = -m / 10 / s
    Tt = {mu: c for mu, c in Tt.items() if mu not in Y or bad(ctx.cls(n, mu))}
    Zs = {mu: c for mu, c in Tt.items() if typeR(ctx, n, mu) and not any(l for a, l, mm in mu)}
    # frequencies
    for mu, c in Zs.items():
        a = mu[0][0]
        eta = c - ctx.lI(a)
        assert eta <= -9 * m - ctx.S.lg[a] + 1e-6, "eta"
    Bb = {mu: c for mu, c in Tt.items() if typeR(ctx, n, mu) and any(l for a, l, mm in mu)}
    Qp = {mu: c for mu, c in Tt.items() if not typeR(ctx, n, mu)}
    resc = lambda G: {mu: c + rho * (sum(mm for a, l, mm in mu) - 1) for mu, c in G.items()}
    Q1 = resc(Qp)
    s1 = sig(n + 1)
    big = {mu: c for mu, c in Q1.items() if sum(mm for a, l, mm in mu) >= 2}
    sm = {mu: c for mu, c in Q1.items() if sum(mm for a, l, mm in mu) <= 1}
    nb, ns = ctx.norm2(n + 1, big, s1), ctx.norm2(n + 1, sm, s1)
    bq = lsum([-0.1 * m + 2 + 0.005 * m, 0.1 * m + 1 - 0.18 * m]) + 1 + eps
    if verbose:
        print(f"   transition {n}->{n+1}: |m|>=2 part 2^{nb:.0f}, a>=3 part 2^{ns:.0f}; bound (4.17) 2^{bq:.0f}; eps_(n+1)/4 = 2^{eps1-2:.0f}")
    assert lsum([nb, ns]) <= bq <= eps1 - 2
    if Bb:
        before = ctx.norm2(n, Bb, sg - 801 * d)
        after = ctx.norm2(n + 1, resc(Bb), s1)
        if verbose:
            print(f"   bad classes: norm 2^{before:.0f} -> 2^{after:.0f}, factor 2^{after-before:.0f} <= 2^{math.log2(3)+0.105*m:.0f}")
        assert after - before <= math.log2(3) + 0.105 * m + 1e-6
    return Q1


if __name__ == "__main__":
    t0 = time.time()
    ntr = int(sys.argv[1])
    seed = int(sys.argv[2])
    verbose = ntr <= 4
    rng = random.Random(seed)
    worst = 0
    for tr in range(ntr):
        S = Sites()
        ctx = Ctx(S, rng.choice([4 * 10 ** 6, 2 * 10 ** 6 * 5, 0, -3]))
        kinds = [rng.choice(["pair", "one", "onecomp", "three", "yy", "y", "low"]) for _ in range(rng.randint(2, 4))]
        if verbose:
            print("trial", tr, kinds, "M =", ctx.M)
        H = initial(ctx, rng, 0, kinds, 1 - m0 / 100 - 2)
        if not H:
            continue
        # level 0: optionally one bad class
        some = [mu for mu in H if typeR(ctx, 0, mu) and any(l for a, l, m in mu)]
        badset = set()
        if some and rng.random() < 0.5:
            c = ctx.cls(0, rng.choice(some))
            if c[0]:
                badset = {c, (tuple((a, -l) for a, l in c[0]), -c[1], -c[2])}
        H1 = level(ctx, rng, 0, H, substeps=2, bad=lambda c: c in badset, verbose=verbose, maxterms=3000)
        # level 1: what is left (only the good part), plus new critical monomials with the norm eps_1
        H1b = {mu: c for mu, c in H1.items()}
        new = initial(ctx, rng, 1, [rng.choice(["pair", "one", "onecomp", "three", "yy", "y", "low"]) for _ in range(2)], 1 - mn(1) / 100 - 3)
        H1b = dict(sorted(H1b.items(), key=lambda t: -t[1])[:60])
        H1b = addH((H1b, 0.0), (new, 0.0))
        level(ctx, rng, 1, H1b, substeps=1, verbose=verbose, maxterms=3000)
        if tr % 10 == 0:
            print("trial", tr, "ok", round(time.time() - t0, 1), flush=True)
    print("all", ntr, "trials ok", round(time.time() - t0, 1))
