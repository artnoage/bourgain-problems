"""One complete step (n = 0 -> 1) of Section 4.2 at real size (m_0 = 40000) for small random systems, with hypotheses
(H1)-(H3) saturated, divisors close to the threshold chi_1, actual boxes and weights.  Compares with Lemma 6(a), (4.2)-(4.7).
Multiprecision floating point (60 bit mantissa, huge exponents; high precision for v and the divisors). Not a proof."""
import math, random, itertools, sys
import gmpy2
from gmpy2 import mpfr, mpc

HI = 90000
LO = 64
ctx = gmpy2.get_context()
ctx.precision = LO
ctx.emin, ctx.emax = -2 ** 40, 2 ** 40
S = mpfr(1) / 10
CSf = 6.64276203668866
LBETA = -44.29979945351331
two = mpfr(2)


def p2(x):
    return two ** mpfr(x)


def lg(x):
    return float(gmpy2.log2(x)) if x > 0 else float('-inf')


PRUNE = p2(-560000)


def size(k):
    return sum(abs(x) for x in k[0]) + sum(k[1]) + sum(k[2])


def supp(k):
    return frozenset(j for j in range(len(k[0])) if k[0][j] or k[1][j] or k[2][j])


def add(F, G, c=1):
    H = dict(F)
    for k, v in G.items():
        H[k] = H.get(k, mpc(0)) + c * v
    return H


def scal(F, c):
    return {k: c * v for k, v in F.items()}


def mul(F, G):
    H = {}
    for (l, m, a), v in F.items():
        for (l2, m2, a2), w in G.items():
            x = v * w
            if abs(x) < PRUNE:
                continue
            k = (tuple(p + q for p, q in zip(l, l2)), tuple(p + q for p, q in zip(m, m2)), tuple(p + q for p, q in zip(a, a2)))
            H[k] = H.get(k, mpc(0)) + x
    return H


class Weight:
    def __init__(self, p, q):
        self.p, self.q = p, q

    def W(self, A):
        return max(self.p[j] for j in A) * max(self.q[j] for j in A)

    def rel(self, k, A):
        return self.W(set(A) | {k}) / self.W({k})


def glob(F, W, sg):
    t = mpfr(0)
    for k, v in F.items():
        A = supp(k)
        if A and v != 0:
            t += abs(v) ** S * W.W(A) * gmpy2.exp(S * sg * size(k))
    return t


def comp(F, W, k0, sg):
    t = mpfr(0)
    for k, v in F.items():
        if v != 0:
            t += abs(v) ** S * W.rel(k0, supp(k)) * gmpy2.exp(S * sg * size(k))
    return t


def loc(F, W, k0, sg, I):
    return comp({k: v for k, v in F.items() if k0 in supp(k)}, W, k0, sg) * I[k0] ** (-S)


def bracket(G, F, I):
    """{G,F}"""
    N = len(I)
    H = {}
    for (l, m, a), v in G.items():
        for (l2, m2, a2), w in F.items():
            for k in range(N):
                c = l[k] * m2[k] - m[k] * l2[k]
                if c:
                    x = 1j * c * v * w / I[k]
                    if abs(x) < PRUNE:
                        continue
                    mm = [p + q for p, q in zip(m, m2)]
                    mm[k] -= 1
                    key = (tuple(p + q for p, q in zip(l, l2)), tuple(mm), tuple(p + q for p, q in zip(a, a2)))
                    H[key] = H.get(key, mpc(0)) + x
    return H


def run(seed, m0=40000, verbose=True):
    rng = random.Random(seed)
    N = 3
    m1 = -((-5 * m0) // 4)
    m2 = -((-5 * m1) // 4)
    lI = [0, -rng.randint(0, 3000), -rng.randint(0, 9000)]
    if seed % 2:
        t = [m0, m0 + rng.randint(0, 9000), rng.choice([m0 + rng.randint(0, 9000), m1 + rng.randint(-60, 9000)])]
    else:
        t = [m0, m0, m0 + rng.choice([0, 0, 1, 30])]
        lI = [0, -rng.randint(0, 3), -rng.randint(0, 3)]
    I = [p2(x) for x in lI]

    def lb(m, j):
        return -m if -m <= LBETA - t[j] else -t[j]
    b0 = [lb(m0, j) for j in range(N)]
    b1 = [lb(m1, j) for j in range(N)]
    g0 = [p2(max(0, t[j] - m0)) for j in range(N)]
    g1 = [p2(max(0, t[j] - m1)) for j in range(N)]
    W0 = Weight([x ** (-S) for x in I], g0)
    W1 = Weight([x ** (-S) for x in I], g1)
    z = (0,) * N

    def vec(d):
        v = [0] * N
        for k, x in d.items():
            v[k] = x
        return tuple(v)
    # ---- frequencies: nearly resonant l* = (1,-1,0) with |l.v| slightly above chi_1
    chi = -0.99 * m1
    with gmpy2.context(ctx, precision=HI) as _:
        rnd = [mpfr(rng.getrandbits(HI - 10)) / mpfr(2) ** (HI - 10) for _ in range(N)]
        v = [mpfr("0.3") + rnd[0] / 10, None, mpfr("0.6") + rnd[2] / 10]
        v[1] = v[0] - mpfr(2) ** mpfr(chi) * mpfr(2.5)
        # centre v0 of B_0 at random position around v
        u = [mpfr(rng.uniform(-.99, .99)) for _ in range(N)]
        v0 = [v[j] - mpfr(2) ** (-t[j]) * u[j] for j in range(N)]
        xi0 = [(v[j] - v0[j]) * mpfr(2) ** t[j] for j in range(N)]
        # box of generation 1: index of the interval of length 2 b1 inside [v0-tau, v0+tau]
        c1, be, cc = [], [], []
        for j in range(N):
            q = mpfr(2) ** (b1[j] + t[j])     # b1/tau
            idx = gmpy2.floor((xi0[j] + 1) / (2 * q))
            cx = -1 + q * (2 * idx + 1)       # centre in xi0-coordinates
            cc.append(cx if b1[j] != -t[j] else mpfr(0))
            be.append(q)
            c1.append(v0[j] + mpfr(2) ** (-t[j]) * cc[-1])
        # zeta_j: two monomials per site, (H1) saturated
        zeta = []
        for j in range(N):
            zz = {}
            for _ in range(2):
                al = vec({rng.randrange(N): rng.randint(1, 2), rng.randrange(N): 1})
                A = supp((z, z, al))
                with gmpy2.context(ctx, precision=LO):
                    xs = mpfr(0.4) / (W0.rel(j, A) * max(p2(S * t[k]) for k in A) * gmpy2.exp(S * sum(al)))
                    val = xs ** 10
                    val = min(val, min(p2(-t[k]) for k in range(N) if al[k]) / 60)
                zz[al] = val * rng.choice([1, -1])
            zeta.append(zz)

        def ev(zz, x):
            r = mpfr(0)
            for al, val in zz.items():
                p = mpfr(1)
                for k in range(N):
                    p *= x[k] ** al[k]
                r += val * p
            return r
        omc = [c1[j] + ev(zeta[j], cc) for j in range(N)]        # omega^{(0)}(c_1)
        # the constant part zeta_{1,0} is not restricted by (H1): use it to put l*.omega(c_1) at (1.02 ... 3) chi_1
        omc[1] = omc[0] - mpfr(2) ** mpfr(chi) * mpfr(rng.choice([1.02, 1.5, 3, -1.02, -2]))
        # H1 checks
        h1a = max(sum(abs(val) ** S * W0.rel(j, supp((z, z, al))) * max(p2(S * t[k]) for k in range(N) if al[k])
                      * gmpy2.exp(S * sum(al)) for al, val in zeta[j].items()) for j in range(N))
        h1b = max(sum(al[k] * abs(val) for zz in zeta for al, val in zz.items()) * p2(t[k]) for k in range(N))
    # variation of omega^{(0)} on B_1 as a series in xi^{(1)}
    be = [+b for b in be]
    ccl = [+x for x in cc]

    def shift(F):
        """substitution xi0 = c + beta xi1"""
        out = {}
        for (l, m, al), val in F.items():
            for i in itertools.product(*[range(x + 1) for x in al]):
                co = mpc(val)
                for j in range(N):
                    if al[j]:
                        co *= math.comb(al[j], i[j]) * (ccl[j] ** (al[j] - i[j])) * be[j] ** i[j]
                if co != 0 and abs(co) >= PRUNE:
                    k = (l, m, i)
                    out[k] = out.get(k, mpc(0)) + co
        return out
    dom = []
    for j in range(N):
        d = shift({(z, z, al): val for al, val in zeta[j].items()})
        d = {k: x for k, x in d.items() if any(k[2])}
        e = (z, z, vec({j: 1}))
        d[e] = d.get(e, mpc(0)) + p2(b1[j])
        dom.append(d)
    s0, d0 = 1.0, 2.0 ** -5
    beta_s = 2 ** (LBETA * 0.1)
    nu_bound = p2(-0.1 * m1) / beta_s * (math.exp(.1) + 4 / d0)
    nu_act = max(comp(dom[j], W1, j, s0 - d0) for j in range(N))
    # ---- R_0, Q_0 random, saturated
    R = {}
    Lset = [vec({0: 1, 1: -1}), vec({0: 1, 2: -1}), vec({1: 2, 2: 1})]
    items = []
    for l in Lset:
        for _ in range(2):
            m = vec({rng.randrange(N): 1}) if rng.random() < .5 else z
            al = vec({rng.randrange(N): 1}) if rng.random() < .5 else z
            items.append((l, m, al))
    items.append((z, vec({rng.randrange(N): 1}), vec({rng.randrange(N): 1})))
    items.append((vec({0: 1, 1: -1}), z, z))
    items = list(dict.fromkeys(items))
    for k in items:
        share = p2(-0.5 * m0) / (2 * len(items) + 2)
        x = (share / (W0.W(supp(k)) * gmpy2.exp(S * size(k)))) ** 10
        if any(k[0]):
            ph = gmpy2.exp(mpc(0, rng.uniform(0, 6.28)))
            R[k] = x * ph
            R[(tuple(-q for q in k[0]), k[1], k[2])] = (x * ph).conjugate()
        else:
            R[k] = mpc(x)
    Q = {}
    for _ in range(3):
        m = vec({rng.randrange(N): 2}) if rng.random() < .5 else vec({0: 1, rng.randrange(1, N): 1})
        l = rng.choice(Lset + [z])
        al = vec({rng.randrange(N): 1}) if rng.random() < .5 else z
        k = (l, m, al)
        A = supp(k)
        x = min((p2(-0.4 * m0) / 9 * I[j] ** S / (W0.rel(j, A) * gmpy2.exp(S * size(k)))) ** 10 for j in A)
        Q[k] = Q.get(k, mpc(0)) + x
        if any(l):
            Q[(tuple(-q for q in l), m, al)] = Q[k].conjugate()
    r0 = glob(R, W0, 1.0)
    q0 = max(loc(Q, W0, k, 1.0, I) for k in range(N))
    Rc, Qc = shift(R), shift(Q)
    a42 = (glob(Rc, W1, s0) / r0, max(loc(Qc, W1, k, s0, I) for k in range(N)) / q0)
    # ---- decision and F
    Y, Z, X = {}, {}, {}
    divs = {}
    for k, val in Rc.items():
        l = k[0]
        if not any(l):
            Z[k] = val
            continue
        if l not in divs:
            with gmpy2.context(ctx, precision=HI):
                dv = sum((l[j] * omc[j] for j in range(N)), mpfr(0))
            divs[l] = +dv
        if sum(map(abs, l)) > p2(m1 / 2000) or abs(divs[l]) < p2(chi):
            X[k] = val
        else:
            Y[k] = val
    F = {}
    for k, val in Y.items():
        l = k[0]
        Xs = {}
        for j in range(N):
            if l[j]:
                Xs = add(Xs, scal(dom[j], mpc(-l[j]) / divs[l]))
        term = {k: val / (1j * divs[l])}
        q = 0
        while term and q < 6:
            F = add(F, term)
            term = mul(term, Xs)
            q += 1
    sf = s0 - d0
    fn = glob(F, W1, sf)
    b44 = 2 * p2(0.099 * m1) * r0
    # ---- flow by Lie series up to order 4 (exact terms ad^q/q!), here only a finite partial sum is needed
    G = add(Rc, Qc)

    def lie(G0, qmax, avg=False):
        out, term = {}, dict(G0)
        for q in range(1, qmax + 1):
            term = scal(bracket(term, F, I), mpfr(1) / q)
            if not term:
                break
            out = add(out, term, mpfr(1) / (q + 1) if avg else 1)
        return out
    E = add(lie(G, 3), lie(Y, 3, avg=True), -1)
    s2 = s0 - 2 * d0
    e = glob(E, W1, s2)
    b45 = p2(-0.27 * m0) * r0
    # ---- rescaling
    rho = p2(-5 * (m1 - m0))
    H1 = add(add(X, Qc), E)
    R1 = {k: v * rho ** (sum(k[1]) - 1) for k, v in H1.items() if sum(k[1]) <= 1 and (any(k[0]) or any(k[1]))}
    Q1 = {k: v * rho ** (sum(k[1]) - 1) for k, v in H1.items() if sum(k[1]) >= 2}
    s1 = 0.75
    r1 = glob(R1, W1, s1)
    q1 = max(loc(Q1, W1, k, s1, I) for k in range(N))
    b46 = rho ** (-S) * (glob(X, W1, s1) + b45)
    if verbose:
        print("seed %2d t=%s b1=%s lI=%s X:%d Y:%d E:%d" % (seed, t, b1, lI, len(X), len(Y), len(E)))
        print("   (H1a) %.3f (H1b) %.3f | log2 r0 %.0f (<=%.0f) log2 q0 %.0f (<=%.0f)" % (h1a, h1b, lg(r0), -.5 * m0, lg(q0), -.4 * m0))
        print("   log2 divisor l*: %.1f  chi: %.1f | nu act/bound %.3f" % (lg(abs(divs.get(Lset[0], mpfr(1)))), chi, nu_act / nu_bound))
        print("   (4.2) ratios %.3f %.3f | (4.4) act-bound (log2) %.1f | (4.5) act-bound (log2) %.1f" % (a42[0], a42[1], lg(fn) - lg(b44), lg(e) - lg(b45)))
        print("   (4.6) r1: act-bound (log2) %.1f | log2 r1 %.0f (thr %.0f) | (4.7) log2 q1 %.0f (<=%.0f)" % (lg(r1) - lg(b46), lg(r1), -.4 * m1, lg(q1), -.4 * m1))
    return dict(nu=nu_act <= nu_bound, h1=(h1a <= 1 and h1b <= .25), a=(a42[0] <= 1 + 1e-9 and a42[1] <= 1 + 1e-9), f=fn <= b44, e=e <= b45,
                r=r1 <= b46, q=q1 <= p2(-.4 * m1), r0=r0 <= p2(-.5 * m0), q0=q0 <= p2(-.4 * m0))


if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    for seed in range(a, b):
        res = run(seed, verbose=True)
        print("RES", seed, " ".join("%s=%d" % (k, v) for k, v in res.items()), flush=True)
