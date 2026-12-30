"""Independent sparse implementation of the series of Section 2 (theta, y, xi, t) and of the quasi-norms.

A series is a dict {(l, m, alpha, n): complex}, with l, m, alpha tuples of length N and n the power of t.
Only used to *test* the lemmas (floating point / truncated), never as proof.
"""
import math, itertools, random

S = 0.1
PRUNE = 1e-85   # products below this are dropped (they contribute < 1e-8 each to an s-quasi-norm)
CS = sum(math.exp(-S * math.lgamma(q + 1)) for q in range(1, 400))
BETA_STAR = (math.exp(-S) * (math.exp(S / 2) - 1)) ** (1 / S)


def key0(N):
    z = (0,) * N
    return (z, z, z, 0)


def add(F, G, c=1.0):
    H = dict(F)
    for k, v in G.items():
        H[k] = H.get(k, 0) + c * v
    return H


def scal(F, c):
    return {k: c * v for k, v in F.items()}


def mul(F, G, maxt=None, maxdeg=None):
    H = {}
    for (l, m, a, n), v in F.items():
        for (l2, m2, a2, n2), w in G.items():
            nn = n + n2
            if maxt is not None and nn > maxt:
                continue
            k = (tuple(x + y for x, y in zip(l, l2)), tuple(x + y for x, y in zip(m, m2)),
                 tuple(x + y for x, y in zip(a, a2)), nn)
            if maxdeg is not None and size(k) > maxdeg:
                continue
            x = v * w
            if abs(x) < PRUNE:
                continue
            H[k] = H.get(k, 0) + x
    return H


def size(k):
    return sum(abs(x) for x in k[0]) + sum(k[1]) + sum(k[2])


def supp(k):
    return frozenset(j for j in range(len(k[0])) if k[0][j] or k[1][j] or k[2][j])


class Weight:
    def __init__(self, p, q):
        self.p, self.q = p, q

    def W(self, A):
        return max(self.p[j] for j in A) * max(self.q[j] for j in A)

    def rel(self, k, A):
        B = set(A) | {k}
        return self.W(B) / self.W({k})


def glob(F, W, sigma):
    tot = 0.0
    for k, v in F.items():
        A = supp(k)
        if A and v != 0:
            tot += abs(v) ** S * W.W(A) * math.exp(S * sigma * size(k))
    return tot


def loc(F, W, k0, sigma, I):
    tot = 0.0
    for k, v in F.items():
        A = supp(k)
        if k0 in A and v != 0:
            tot += abs(v) ** S * W.rel(k0, A) * math.exp(S * sigma * size(k))
    return tot * I[k0] ** (-S)


def comp(f, W, k0, sigma):
    tot = 0.0
    for k, v in f.items():
        if v != 0:
            tot += abs(v) ** S * W.rel(k0, supp(k)) * math.exp(S * sigma * size(k))
    return tot


def expser(a, sign, qmax, maxt=None):
    """exp(i*sign*a) - 1 up to order qmax"""
    N = len(next(iter(a))[0])
    out = {}
    p = {key0(N): 1.0}
    for q in range(1, qmax + 1):
        p = scal(mul(p, a, maxt=maxt), 1j * sign / q)
        if not p:
            break
        out = add(out, p)
    return out


def unit(N, which, j):
    z = [0] * N
    z[j] = 1
    z0 = (0,) * N
    t = tuple(z)
    return {(t, z0, z0, 0): 1.0} if which == 'l' else ({(z0, t, z0, 0): 1.0} if which == 'm' else {(z0, z0, t, 0): 1.0})


def substitute(F, a, b, qmax=6, maxt=None):
    """F o (theta + a, y + b, xi)"""
    if not F:
        return {}
    N = len(next(iter(F))[0])
    cache = {}
    one = {key0(N): 1.0}
    out = {}
    for (l, m, al, n), v in F.items():
        term = {(l, (0,) * N, al, n): v}
        for k in range(N):
            if l[k]:
                if (k, 'e', l[k]) not in cache:
                    base = add(one, expser(a[k], 1 if l[k] > 0 else -1, qmax, maxt)) if a[k] else one
                    p = one
                    for _ in range(abs(l[k])):
                        p = mul(p, base, maxt=maxt)
                    cache[(k, 'e', l[k])] = p
                term = mul(term, cache[(k, 'e', l[k])], maxt=maxt)
            if m[k]:
                if (k, 'y', m[k]) not in cache:
                    base = add(unit(N, 'm', k), b[k]) if b[k] else unit(N, 'm', k)
                    p = one
                    for _ in range(m[k]):
                        p = mul(p, base, maxt=maxt)
                    cache[(k, 'y', m[k])] = p
                term = mul(term, cache[(k, 'y', m[k])], maxt=maxt)
        out = add(out, term)
    return out


def dtheta(F, k):
    return {key: 1j * key[0][k] * v for key, v in F.items() if key[0][k]}


def dy(F, k):
    out = {}
    for (l, m, a, n), v in F.items():
        if m[k]:
            mm = list(m)
            mm[k] -= 1
            out[(l, tuple(mm), a, n)] = out.get((l, tuple(mm), a, n), 0) + m[k] * v
    return out


def flow(F, I, tmax, qmax=6):
    """power series in t of a_k, b_k for the flow of F w.r.t. (2.6)"""
    N = len(I)
    f = [scal(dy(F, k), 1 / I[k]) for k in range(N)]
    h = [scal(dtheta(F, k), -1 / I[k]) for k in range(N)]
    a = [dict() for _ in range(N)]
    b = [dict() for _ in range(N)]
    for n in range(tmax):
        # coefficient of t^n of f_k o T_t gives a^{[n+1]}
        na, nb = [], []
        for k in range(N):
            for src, dst, cur in ((f, na, a), (h, nb, b)):
                g = substitute(src[k], a, b, qmax=min(qmax, n + 1), maxt=n)
                c = dict(cur[k])
                for (l, m, al, nn), v in g.items():
                    if nn == n and v != 0:
                        c[(l, m, al, n + 1)] = v / (n + 1)
                dst.append(c)
        a, b = na, nb
    return a, b


def rand_series(rng, N, nterms, L, amp, need=None, real=False, degmax=None):
    F = {}
    for _ in range(nterms):
        l = tuple(rng.randint(-L, L) if rng.random() < .6 else 0 for _ in range(N))
        m = [rng.randint(0, 2) if rng.random() < .5 else 0 for _ in range(N)]
        if degmax is not None:
            while sum(m) > degmax:
                j = rng.choice([j for j in range(N) if m[j]])
                m[j] -= 1
        m = tuple(m)
        a = tuple(rng.randint(0, 2) if rng.random() < .4 else 0 for _ in range(N))
        v = amp * 10 ** rng.uniform(-3, 0) * complex(math.cos(t := rng.uniform(0, 6.28)), math.sin(t))
        k = (l, m, a, 0)
        if need is not None and need not in supp(k):
            continue
        F[k] = F.get(k, 0) + v
        if real:
            kk = (tuple(-x for x in l), m, a, 0)
            if kk == k:
                F[k] = F[k].real
            else:
                F[kk] = F[k].conjugate()
    return F
