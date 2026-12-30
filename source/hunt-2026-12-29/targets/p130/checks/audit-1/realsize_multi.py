"""Several steps of the induction of Section 4 at real size (m_0 = 40000), small random systems (N = 3).
At every step: box B_{n+1}(v), centre, omega^{(n)}(c_{n+1}) in high precision, decision, F, E (Lie series), rescaling,
frequency update.  Compared with Lemma 6(a),(b),(c), (4.2), (4.4)-(4.7).  Terms whose contribution to the relevant
quasi-norm is < 2^{-400} times the bound are dropped (relative pruning).  Multiprecision floats, not a proof."""
import math, random, itertools, sys
import gmpy2
from gmpy2 import mpfr, mpc

STEPS = 5
GAP = 1500   # terms contributing less than 2^{-GAP} relative to the largest one are dropped
LO = 64
ctx = gmpy2.get_context()
ctx.precision = LO
ctx.emin, ctx.emax = -2 ** 40, 2 ** 40
s = 0.1
LBETA = -44.29979945351331
CS = 6.64276203668866
two = mpfr(2)
L2E = math.log2(math.e)


def p2(x):
    return two ** mpfr(x)


def lg(x):
    return float(gmpy2.log2(x)) if x != 0 else float('-inf')


def size(k):
    return sum(abs(x) for x in k[0]) + sum(k[1]) + sum(k[2])


def supp(k):
    return tuple(j for j in range(len(k[0])) if k[0][j] or k[1][j] or k[2][j])


class Wt:
    """weights in log2"""

    def __init__(self, lp, lq):
        self.lp, self.lq = lp, lq
        self.c = {}

    def W(self, A):
        if A not in self.c:
            self.c[A] = max(self.lp[j] for j in A) + max(self.lq[j] for j in A)
        return self.c[A]

    def rel(self, k, A):
        B = tuple(sorted(set(A) | {k}))
        return self.W(B) - self.W((k,))


def lsum(xs):
    xs = [x for x in xs if x > float('-inf')]
    if not xs:
        return float('-inf')
    M = max(xs)
    return M + math.log2(sum(2.0 ** max(x - M, -1000) for x in xs))


def lterm(k, v, W, sg):
    return s * lg(abs(v)) + W.W(supp(k)) + s * sg * size(k) * L2E


def glob(F, W, sg):
    return lsum([lterm(k, v, W, sg) for k, v in F.items() if v != 0 and supp(k)])


def comp(F, W, k0, sg):
    return lsum([s * lg(abs(v)) + W.rel(k0, supp(k)) + s * sg * size(k) * L2E for k, v in F.items() if v != 0])


def loc(F, W, k0, sg, lI):
    return comp({k: v for k, v in F.items() if k0 in supp(k)}, W, k0, sg) - s * lI[k0]


def add(F, G, c=1):
    H = dict(F)
    for k, v in G.items():
        H[k] = H.get(k, mpc(0)) + c * v
    return H


def scal(F, c):
    return {k: c * v for k, v in F.items()}


def tup(a, b):
    return tuple(p + q for p, q in zip(a, b))


def mul(F, G, W, sg, floor):
    H = {}
    for (l, m, a), v in F.items():
        for (l2, m2, a2), w in G.items():
            k = (tup(l, l2), tup(m, m2), tup(a, a2))
            x = v * w
            if supp(k) and lterm(k, x, W, sg) < floor:
                continue
            H[k] = H.get(k, mpc(0)) + x
    return H


def bracket(G, F, I, W, sg, floor):
    N = len(I)
    H = {}
    for (l, m, a), v in G.items():
        for (l2, m2, a2), w in F.items():
            for k in range(N):
                c = l[k] * m2[k] - m[k] * l2[k]
                if c:
                    x = 1j * c * v * w / I[k]
                    mm = list(tup(m, m2))
                    mm[k] -= 1
                    key = (tup(l, l2), tuple(mm), tup(a, a2))
                    if not supp(key) or lterm(key, x, W, sg) < floor:
                        continue
                    H[key] = H.get(key, mpc(0)) + x
    return H


def run(seed, m0=40000, steps=STEPS):
    global GAP
    GAP = 1500 if seed % 3 else 60
    rng = random.Random(seed)
    N = 3
    z = (0,) * N
    ms = [m0]
    for _ in range(steps + 2):
        ms.append(-((-5 * ms[-1]) // 4))
    HI = int(ms[steps + 1] * 1.3) + 2000
    if seed % 3 == 0:
        t = [m0, m0, m0 + rng.choice([0, 1, 40])]
        lI = [0, -rng.randint(0, 3), -rng.randint(0, 5)]
    else:
        t = [m0, m0 + rng.randint(0, 9000), rng.choice([m0 + rng.randint(0, 9000), rng.choice(ms[1:4]) + rng.randint(-60, 9000)])]
        lI = [0, -rng.randint(0, 3000), -rng.randint(0, 9000)]
    I = [p2(x) for x in lI]

    def lb(n, j):
        return -ms[n] if -ms[n] <= LBETA - t[j] else -t[j]

    def W(n):
        return Wt([-s * x for x in lI], [max(0, t[j] - ms[n]) for j in range(N)])

    def vec(d):
        v = [0] * N
        for k, x in d.items():
            v[k] = x
        return tuple(v)
    d = lambda n: 2.0 ** (-n - 5)
    sig = lambda n: .5 + 2.0 ** (-n - 1)
    W0 = W(0)
    # ---- v, v0, zeta
    zeta = []
    for j in range(N):
        zz = {}
        for _ in range(2):
            al = vec({rng.randrange(N): rng.randint(1, 2), rng.randrange(N): 1})
            A = supp((z, z, al))
            lx = -1.4 - (W0.rel(j, A) + max(s * t[k] for k in A) + s * sum(al) * L2E)
            zz[al] = min(p2(10 * lx), min(p2(-t[k]) for k in range(N) if al[k]) / 60) * rng.choice([1, -1])
        zeta.append(zz)
    hctx = gmpy2.context(ctx, precision=HI)
    rb = lambda: mpfr(rng.getrandbits(HI - 10))
    with gmpy2.context(hctx):
        v = [mpfr("0.3") + rb() / mpfr(2) ** HI, mpfr("0.45") + rb() / mpfr(2) ** HI, mpfr("0.6") + rb() / mpfr(2) ** HI]
        v0 = [v[j] - mpfr(2) ** (-t[j]) * mpfr(rng.uniform(-.99, .99)) for j in range(N)]
    # series R_0, Q_0
    Lset = [vec({0: 1, 1: -1}), vec({0: 1, 2: -1}), vec({1: 2, 2: 1})]
    items = [(vec({0: 1, 1: -1}), z, z)]
    for l in Lset:
        m = vec({rng.randrange(N): 1}) if rng.random() < .5 else z
        al = vec({rng.randrange(N): 1}) if rng.random() < .5 else z
        items.append((l, m, al))
    for _ in range(2):
        items.append((z, vec({rng.randrange(N): 1}), vec({rng.randrange(N): 1})))
    items = list(dict.fromkeys(items))
    R, Q = {}, {}
    for k in items:
        lx = -0.5 * m0 - math.log2(2 * len(items) + 2) - W0.W(supp(k)) - s * size(k) * L2E
        if seed % 4 == 2 and k[0] == items[0][0]:
            lx -= 0.3 * m0          # small coefficient of l* = (1,-1,0): can be postponed without leaving G
        x = p2(10 * lx)
        if any(k[0]):
            ph = gmpy2.exp(mpc(0, rng.uniform(0, 6.28)))
            R[k] = x * ph
            R[(tuple(-q for q in k[0]), k[1], k[2])] = (x * ph).conjugate()
        else:
            R[k] = mpc(x)
    for _ in range(3):
        m = vec({rng.randrange(N): 2}) if rng.random() < .5 else vec({0: 1, rng.randrange(1, N): 1})
        l = rng.choice(Lset + [z])
        al = vec({rng.randrange(N): 1}) if rng.random() < .5 else z
        k = (l, m, al)
        A = supp(k)
        x = min(p2(10 * (-0.4 * m0 - 3.4 + s * lI[j] - W0.rel(j, A) - s * size(k) * L2E)) for j in A)
        Q[k] = Q.get(k, mpc(0)) + x
        if any(l):
            Q[(tuple(-q for q in l), m, al)] = Q[k].conjugate()
    zeta0 = [mpfr(0)] * N        # free constant part of zeta_j, fixed at step 0 to create a resonance
    etas = []                    # etas[k][j] = {alpha: coefficient}
    ok = True
    msgs = []

    def centre(n):
        """centre of B_n(v) and coordinates"""
        c = []
        for j in range(N):
            b, ta = mpfr(2) ** lb(n, j), mpfr(2) ** (-t[j])
            if lb(n, j) == -t[j]:
                c.append(v0[j])
            else:
                idx = gmpy2.floor((v[j] - v0[j] + ta) / (2 * b))
                c.append(v0[j] - ta + b * (2 * idx + 1))
        return c

    def polyval(zz, x):
        r = mpfr(0)
        for al, val in zz.items():
            p = mpfr(1)
            for k in range(N):
                if al[k]:
                    p *= x[k] ** al[k]
            r += (val.real if isinstance(val, type(mpc(0))) else val) * p
        return r

    def shift(F, cc, be, Wn, sg, floor):
        out = {}
        for (l, m, al), val in F.items():
            for i in itertools.product(*[range(x + 1) for x in al]):
                co = mpc(val)
                for j in range(N):
                    if al[j]:
                        co *= math.comb(al[j], i[j]) * (cc[j] ** (al[j] - i[j])) * be[j] ** i[j]
                if co != 0:
                    k = (l, m, i)
                    if supp(k) and lterm(k, co, Wn, sg) < floor:
                        continue
                    out[k] = out.get(k, mpc(0)) + co
        return out
    cur_c = None
    maxpost = 0
    for n in range(steps):
        Wn, W1 = W(n), W(n + 1)
        lr, lq = glob(R, Wn, sig(n)), max(loc(Q, Wn, k, sig(n), lI) for k in range(N))
        inG = lr <= -.4 * ms[n] and lq <= -.4 * ms[n] + 1e-6
        msgs.append("n=%d m=%d log2 r=%.0f log2 q=%.0f (thr %.0f) |R|=%d |Q|=%d in G_n: %s" % (n, ms[n], lr, lq, -.4 * ms[n], len(R), len(Q), inG))
        if not inG:
            break
        floor = -.27 * ms[n] + lr - 400
        with gmpy2.context(hctx):
            c0 = centre(n)
            c1 = centre(n + 1)
            if n == 0:
                pass
            cc = [(c1[j] - c0[j]) * mpfr(2) ** (-lb(n, j)) for j in range(N)]
            # omega^{(n)}(c_{n+1})
            om = []
            for j in range(N):
                w = c1[j] + zeta0[j] + polyval(zeta[j], [(c1[i] - v0[i]) * mpfr(2) ** t[i] for i in range(N)])
                for k in range(n):
                    ck = centre(k)
                    w += polyval(etas[k][j], [(c1[i] - ck[i]) * mpfr(2) ** (-lb(k, i)) for i in range(N)])
                om.append(w)
            if n in (0, 2) and seed % 2 == 0 and not (seed % 4 == 2 and n == 2):
                # create a (nearly) resonant situation for l* = (1,-1,0): at n = 0 just above chi_1, at n = 2 below chi_3
                fac = rng.choice([1.02, -1.02, 1.7]) if n == 0 else rng.choice([.9, -.5])
                if seed % 4 == 2 and n == 0:
                    fac = rng.choice([.9, -.5])      # below chi_1: postponed at step 0
                shiftc = om[0] - mpfr(2) ** mpfr(-0.99 * ms[n + 1]) * mpfr(fac) - om[1]
                zeta0[1] += shiftc
                om[1] += shiftc
            ccs = [[(c1[i] - centre(k)[i]) * mpfr(2) ** (-lb(k, i)) for i in range(N)] for k in range(n + 1)]
        ccs = [[+x for x in q] for q in ccs]
        bes = [[p2(lb(n + 1, i) - lb(k, i)) for i in range(N)] for k in range(n + 1)]
        # Lemma 6(a)
        dom = []
        for j in range(N):
            dj = {(z, z, vec({j: 1})): p2(lb(n + 1, j))}
            parts = [(zeta[j], ccs[0], bes[0])] + [(etas[k][j], ccs[k], bes[k]) for k in range(n)]
            for zz, c_, b_ in parts:
                e = shift({(z, z, al): val for al, val in zz.items()}, c_, b_, W1, sig(n), float('-inf'))
                dj = add(dj, {k: x for k, x in e.items() if any(k[2])})
            dom.append({k: x for k, x in dj.items() if x != 0})
        nu_act = max(comp(dom[j], W1, j, sig(n) - d(n)) for j in range(N))
        nu_b = -s * LBETA - s * ms[n + 1] + math.log2(math.exp(.1) + 4 / d(n) * 1.01)
        # Lemma 6(b): derivative sums (upper bounds by coefficients), scaled
        lb6 = []
        for k in range(N):
            tot = sum(al[k] * abs(val) for zz in zeta for al, val in zz.items()) * p2(t[k])
            for i in range(n):
                tot += sum(al[k] * abs(val) for zz in etas[i] for al, val in zz.items()) * p2(-lb(i, k))
            lb6.append(float(tot))
        c4 = [(lg(K := p2(ms[n + 1] / 2000)) + 1 + nu_b) <= -s * .99 * ms[n + 1]]
        NI = float('-inf')

        def prune(F, sg, gap):
            if not F:
                return F
            T = {k: lterm(k, x, W1, sg) for k, x in F.items() if x != 0 and supp(k)}
            M = max(T.values())
            return {k: F[k] for k, x in T.items() if x > M - gap}
        Rc, Qc = shift(R, ccs[n], bes[n], W1, sig(n), NI), shift(Q, ccs[n], bes[n], W1, sig(n), NI)
        a42 = (glob(Rc, W1, sig(n)) <= lr + 1e-6, max(loc(Qc, W1, k, sig(n), lI) for k in range(N)) <= lq + 1e-6)
        Y, X, eta = {}, {}, [dict() for _ in range(N)]
        for k, val in R.items():
            if not any(k[0]):
                j = k[1].index(1)
                eta[j][k[2]] = val / I[j]
        divs = {}
        chi = -.99 * ms[n + 1]
        F = {}
        for k, val in Rc.items():
            l = k[0]
            if not any(l):
                continue
            if l not in divs:
                with gmpy2.context(hctx):
                    dv = sum((l[j] * om[j] for j in range(N)), mpfr(0))
                divs[l] = +dv
            if lg(abs(divs[l])) < chi or sum(map(abs, l)) > 2 ** min(900, ms[n + 1] / 2000):
                X[k] = val
            else:
                Y[k] = val
        for l in divs:
            if lg(abs(divs[l])) < chi:
                maxpost += 1
        fl = floor
        for k, val in Y.items():
            l = k[0]
            Xs = {}
            for j in range(N):
                if l[j]:
                    Xs = add(Xs, scal(dom[j], mpc(-l[j]) / divs[l]))
            term, q = {k: val / (1j * divs[l])}, 0
            while term and q < 8:
                F = add(F, term)
                term = prune(mul(term, Xs, W1, sig(n) - d(n), NI), sig(n) - d(n), GAP)
                q += 1
        F = prune(F, sig(n) - d(n), GAP)
        lf = glob(F, W1, sig(n) - d(n))
        b44 = 1 + .099 * ms[n + 1] + lr
        G = add(Rc, Qc)

        def lie(G0, avg):
            out, term = {}, dict(G0)
            for q in range(1, 7):
                term = scal(bracket(term, F, I, W1, sig(n) - 2 * d(n), NI), mpfr(1) / q)
                if not term:
                    break
                if q == 1:
                    M = max(lterm(k, x, W1, sig(n) - 2 * d(n)) for k, x in term.items())
                term = {k: x for k, x in term.items() if lterm(k, x, W1, sig(n) - 2 * d(n)) > M - GAP}
                out = add(out, term, mpfr(1) / (q + 1) if avg else 1)
            return out
        E = add(lie(G, False), lie(Y, True), -1)
        le = glob(E, W1, sig(n) - 2 * d(n)) if E else float('-inf')
        b45 = -.27 * ms[n] + lr
        lrho = -5 * (ms[n + 1] - ms[n])
        H1 = add(add(X, Qc), E)
        R1 = {k: x * p2(lrho * (sum(k[1]) - 1)) for k, x in H1.items() if sum(k[1]) <= 1 and (any(k[0]) or any(k[1])) and x != 0}
        Q1 = {k: x * p2(lrho * (sum(k[1]) - 1)) for k, x in H1.items() if sum(k[1]) >= 2 and x != 0}
        lx = glob(X, W1, sig(n + 1)) if X else float('-inf')
        b46 = -s * lrho + lsum([lx, b45])
        lr1 = glob(R1, W1, sig(n + 1)) if R1 else float('-inf')
        lq1 = max(loc(Q1, W1, k, sig(n + 1), lI) for k in range(N))
        res = dict(L6a=nu_act <= nu_b, L6b=max(lb6) <= .5, c43=all(c4), c42=all(a42), c44=lf <= b44 + 1e-6, c45=le <= b45, c46r=lr1 <= b46 + 1e-6,
                   c47=lq1 <= -.4 * ms[n + 1],
                   L6c=all(lg(sum(abs(x) for x in eta[j].values())) <= 10 * lr + 1e-6 for j in range(N) if eta[j]))
        msgs.append("   div(l*)=2^%.1f chi=2^%.1f post:%d | log2: nu %.0f<=%.0f; [F] %.0f<=%.0f; [E] %.0f<=%.0f; r1 %.0f<=%.0f; q1 %.0f<=%.0f; L6b %.3f %s" % (
            lg(abs(divs.get(Lset[0], mpfr(1)))), chi, len(X), nu_act, nu_b, lf, b44, le, b45, lr1, b46, lq1, -.4 * ms[n + 1], max(lb6),
            "OK" if all(res.values()) else "FAIL " + str([k for k, x in res.items() if not x])))
        ok = ok and all(res.values())
        etas.append(eta)
        def prune2(F, gap):
            T = {k: lterm(k, x, W1, sig(n + 1)) for k, x in F.items()}
            M = max(T.values()) if T else 0
            return {k: F[k] for k, x in T.items() if x > M - gap}
        R, Q = prune2(R1, GAP), prune2(Q1, 3 * GAP)
        if not R:
            msgs.append("R empty after pruning")
            break
    return ok, msgs


if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    for seed in range(a, b):
        ok, msgs = run(seed)
        print("SEED", seed, "ALL OK" if ok else "FAILURE")
        print("\n".join(msgs), flush=True)
