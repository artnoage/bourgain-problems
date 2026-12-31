"""Exact coefficients of P^(infty) of degree 6, 8, 10 after Step 0 and ONE sweep of Proposition 3.5, for f(y)=y (b=1), m=0.

All coefficients are computed for single monomials lam by the finite sum over the splittings of lam (no inner sums, (3.1)).
The sets S_j are the true ones: k(lam) != 0, w_4 <= w_1^(1/2)/(8|lam|), N_j <= w_1 < 2N_j, N_0 = 1.
Coefficients are the usual coefficients of X^lam (rational numbers); tilde = usual / number of orderings.
{G, F} = -[G, F'], F' = sum P_lam/D(lam) X^lam (see nf.py).
Tested: V_2 |tilde P(lam)|, W |tilde P(lam)| bounded uniformly in the size of the modes (up to 1e9); rule (3.5).
"""
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations
from collections import Counter
from math import factorial, isqrt, log10
import random, sys
from multiprocessing import Pool


def br(n):
    return n if n > 1 else (-n if n < -1 else 1)


def D(lam):
    return -sum(s * n * n for n, s in lam)


def kk(lam):
    k = Counter()
    for n, s in lam:
        k[n] -= s
    return {n: v for n, v in k.items() if v}


def w1(lam):
    k = kk(lam)
    return max(br(n) for n in k) if k else 0


def w4(lam):
    return sorted((br(n) for n, _ in lam), reverse=True)[3]


def inR(lam):
    k = w1(lam)
    return k > 0 and (8 * len(lam) * w4(lam)) ** 2 <= k


def shell(lam):
    """j with lam in S_j (N_0=1), or None"""
    return w1(lam).bit_length() - 1 if inR(lam) else None


def orderings(lam):
    r = factorial(len(lam))
    for c in Counter(lam).values():
        r //= factorial(c)
    return r


def P4(lam):
    """(1/2) fint |u|^4 reduced: coefficient (1/2)(2!)^2/(alpha! beta!) , no simple pairs, |u_n|^4: -1/2"""
    c = Counter(lam)
    if not kk(lam):
        return Fr(-1, 2) if max(c.values()) == 2 and len(c) == 2 else Fr(0)
    v = Fr(4, 2)
    for m in c.values():
        v /= factorial(m)
    return v


def split(lam, m, G, H):
    """coefficient of X^lam in -[G,H]; H-vertex has m letters, i.e. m-1 leaves of lam"""
    r = len(lam)
    seen = set()
    tot = Fr(0)
    for idx in combinations(range(r), m - 1):
        b = tuple(lam[i] for i in idx)
        if b in seen:
            continue
        seen.add(b)
        q = -sum(s for _, s in b)
        if q != 1 and q != -1:
            continue
        n = -q * sum(s * x for x, s in b)
        cb = (n, q)          # letter of H on the edge
        c = (n, -q)          # letter of G on the edge
        rest = list(lam)
        for x in b:
            rest.remove(x)
        lh = tuple(sorted(b + (cb,)))
        h = H(lh)
        if not h:
            continue
        lg = tuple(sorted(rest + [c]))
        g = G(lg)
        if not g:
            continue
        # [G,H] = sum_n d_{u_n}G d_{ubar_n}H - d_{ubar_n}G d_{u_n}H : sign = sign of the letter c in G
        tot += c[1] * g * h * lg.count(c) * lh.count(cb)
    return -tot


@lru_cache(None)
def F0(lam):
    return P4(lam) / D(lam) if kk(lam) else Fr(0)


@lru_cache(None)
def ad0(n, which, lam):
    if n == 0:
        if which == 0:
            return P4(lam)
        return P4(lam) if kk(lam) else Fr(0)
    return split(lam, 4, lambda x: ad0(n - 1, which, x), F0)


@lru_cache(None)
def P0(lam):
    r = len(lam)
    if r == 4:
        return Fr(0) if kk(lam) else P4(lam)
    n = (r - 4) // 2
    return (ad0(n, 0, lam) - ad0(n, 1, lam) / (n + 1)) / factorial(n)


def alljs(lam):
    """shells which can occur for F-vertices in splittings of lam: all"""
    return range(0, 2 + max(1, sum(br(n) for n, _ in lam)).bit_length())


@lru_cache(None)
def Pj(j, lam):
    """coefficient of P^(j)"""
    r = len(lam)
    s = shell(lam)
    v = P0(lam) if (s is None or s >= j) else Fr(0)
    if r <= 6:
        return v
    start = 0 if (s is None or s >= j) else s
    for l in range(start, j):
        v += Delta(l, lam)
    return v


@lru_cache(None)
def Fj(l, lam):
    return Pj(l, lam) / D(lam) if shell(lam) == l else Fr(0)


@lru_cache(None)
def Delta(l, lam):
    """Delta_l at degree 8, 10 (only n=1 occurs)"""
    r = len(lam)
    if r == 8:
        return split(lam, 6, lambda x: P0(x), lambda x: Fj(l, x))
    if r == 10:
        a = split(lam, 8, lambda x: P0(x), lambda x: Fj(l, x))
        half = lambda x: Pj(l, x) * (Fr(1, 2) if shell(x) == l else 1)
        return a + split(lam, 6, half, lambda x: Fj(l, x))
    raise ValueError


def Pinf(lam):
    J = max(alljs(lam)) + 1
    return Pj(J, lam)


def V(lam, l):
    c = Counter(lam)
    sp = sorted([n for n in {n for n, _ in lam} if c[(n, 1)] == 1 and c[(n, -1)] == 1], key=lambda n: -br(n))
    if not sp:
        return 1.0
    rem = set(sp[:l])
    v = max([1] + [br(n) for n, _ in lam if n not in rem])
    return max(1.0, br(sp[0]) / v)


def W(lam):
    if not kk(lam):
        return 1.0
    return max(1.0, w1(lam) ** 0.5 / (8 * len(lam) * w4(lam)))


def close(letters):
    """add two letters so that (2.2) holds; None if impossible"""
    q = sum(s for _, s in letters)
    p = sum(s * n for n, s in letters)
    return q, p


def small(rng, S):
    return rng.randint(-S, S)


def sample(kind, r, rng):
    """random monomial of degree r with (2.2)"""
    e = rng.uniform(1, 9)
    I = int(10 ** e) * rng.choice([1, -1]) + rng.randint(-3, 3)
    S = rng.choice([1, 2, 3])
    if kind == 'pair':            # i+ i- and small letters
        base = [(I, 1), (I, -1)]
    elif kind == 'twopairs':      # i+- , j+- of smaller size
        e2 = rng.uniform(0.7, e)
        J = int(10 ** e2) * rng.choice([1, -1]) + rng.randint(-3, 3)
        base = [(I, 1), (I, -1), (J, 1), (J, -1)]
    elif kind == 'closepairs':
        J = rng.choice([I + 1, I - 1, -I, -I + 1, I + 2])
        base = [(I, 1), (I, -1), (J, 1), (J, -1)]
    elif kind == 'R':             # two large letters with k != 0
        base = [(I, 1), (I + rng.randint(-3, 3), rng.choice([-1, -1, 1]))]
    elif kind == 'Rpair':         # a pair and two more large letters
        e2 = rng.uniform(0.7, 9)
        J = int(10 ** e2)
        base = [(I, 1), (I, -1), (J, 1), (J + rng.randint(-2, 2), -1)]
    else:
        base = []
    for _ in range(200):
        l = list(base)
        while len(l) < r - 1:
            l.append((small(rng, S), rng.choice([1, -1])))
        q = sum(s for _, s in l)
        if q not in (1, -1):
            continue
        p = sum(s * n for n, s in l)
        l.append((q * p, -q))
        assert sum(s for _, s in l) == 0 and sum(s * n for n, s in l) == 0
        return tuple(sorted(l))
    return None


def job(args):
    seed, r, cnt = args
    rng = random.Random(seed)
    out = {}
    recr = 0
    for _ in range(cnt):
        kind = rng.choice(['pair', 'twopairs', 'closepairs', 'R', 'Rpair'])
        lam = sample(kind, r, rng)
        if lam is None:
            continue
        for f in (ad0, P0, Pj, Fj, Delta):
            if f.cache_info().currsize > 200000:
                f.cache_clear()
        c = Pinf(lam)
        s = shell(lam)
        t = abs(c) / orderings(lam)
        t0 = abs(P0(lam)) / orderings(lam)
        if s is not None and c != 0:
            recr += 1
            assert c == sum(Delta(l, lam) for l in range(s, max(alljs(lam)) + 1))
        for name, w in (('V2', V(lam, 2)), ('V1', V(lam, 1)), ('W', W(lam)), ('W2', W(lam) ** 2)):
            dec = int(log10(w) + 1e-9)
            for tag, val in (('after sweep', t), ('P^0', t0)):
                key = (name, tag, dec)
                x = float(val) * w
                old = out.get(key, (0, 0.0, None))
                out[key] = (old[0] + 1, max(old[1], x), lam if x > old[1] else old[2])
    return out, recr


if __name__ == '__main__':
    r = int(sys.argv[1]); cnt = int(sys.argv[2]); np = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    with Pool(np) as pool:
        res = pool.map(job, [(1000 * seed + a, r, cnt // np) for a in range(np)])
    tot = {}
    for o, _ in res:
        for k, (a, b, l) in o.items():
            x = tot.get(k, (0, 0.0, None))
            tot[k] = (x[0] + a, max(x[1], b), l if b > x[1] else x[2])
    print('degree', r, 'monomials', cnt, 'monomials of some S_j with a nonzero coefficient after the sweep:', sum(b for _, b in res))
    for name in ('V1', 'V2', 'W', 'W2'):
        for tag in ('P^0', 'after sweep'):
            row = sorted((k[2], v) for k, v in tot.items() if k[0] == name and k[1] == tag)
            print(f'{name:3s} {tag:12s} max of {name}*|coefficient| by decade of {name}: ' + '  '.join(f'1e{d}:{v[1]:.3g}({v[0]})' for d, v in row))
