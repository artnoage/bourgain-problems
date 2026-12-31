"""Exact test of (3.1), (3.4) and of Step 0 of Proposition 3.5 for small N, with rational arithmetic.

Polynomial: dict {monomial: Fraction}, monomial = sorted tuple of letters (n, s), s=+1 for u_n, -1 for ubar_n.
F = sum P_lam/(i D) X^lam = -i F', F' = sum P_lam/D X^lam.  {G,F} = -i(-i)[G,F'] = -[G,F'], where
[G,H] = sum_n (d_{u_n}G d_{ubar_n}H - d_{ubar_n}G d_{u_n}H).
"""
from fractions import Fraction as Fr
from collections import defaultdict, Counter
from itertools import combinations_with_replacement, permutations
from math import factorial
import random, cmath, sys


def orderings(lam):
    r = factorial(len(lam))
    for c in Counter(lam).values():
        r //= factorial(c)
    return r


def index(lam):
    k = Counter()
    for n, s in lam:
        k[n] -= s
    return {n: v for n, v in k.items() if v}


def D(lam):
    return -sum(s * n * n for n, s in lam)


def simple_pairs(lam):
    c = Counter(lam)
    return sorted([n for n in {n for n, _ in lam} if c[(n, 1)] == 1 and c[(n, -1)] == 1], key=lambda n: (-max(1, abs(n)), -n))


def br(n):
    return max(1, abs(n))


def V(lam, l):
    sp = simple_pairs(lam)
    if not sp:
        return Fr(1)
    rem = set(sp[:l])
    v = max([1] + [br(n) for n, _ in lam if n not in rem])
    return max(Fr(1), Fr(br(sp[0]), v))


def bracket(G, H, maxdeg):
    """[G,H] truncated to degree <= maxdeg, direct from the definition"""
    dG = defaultdict(list)
    dH = defaultdict(list)
    for lam, c in G.items():
        for x, mult in Counter(lam).items():
            l = list(lam); l.remove(x)
            dG[x].append((tuple(l), c * mult))
    for lam, c in H.items():
        for x, mult in Counter(lam).items():
            l = list(lam); l.remove(x)
            dH[x].append((tuple(l), c * mult))
    R = defaultdict(Fr)
    for x in dG:
        xb = (x[0], -x[1])
        sg = x[1]
        for l1, c1 in dG[x]:
            for l2, c2 in dH.get(xb, ()):
                if len(l1) + len(l2) <= maxdeg:
                    R[tuple(sorted(l1 + l2))] += sg * c1 * c2
    return {k: v for k, v in R.items() if v}


def nls(N, p, coef):
    """coef/(p+1) fint |u|^{2p+2}, reduced as in Lemma 2.1 at m=0 for p=1: only monomials without simple pairs are kept"""
    modes = range(-N, N + 1)
    R = defaultdict(Fr)
    plus = list(combinations_with_replacement(modes, p + 1))
    bym = defaultdict(list)
    for a in plus:
        bym[sum(a)].append(a)
    for a in plus:
        fa = 1
        for c in Counter(a).values():
            fa *= factorial(c)
        for b in bym[sum(a)]:
            fb = 1
            for c in Counter(b).values():
                fb *= factorial(c)
            lam = tuple(sorted([(n, 1) for n in a] + [(n, -1) for n in b]))
            R[lam] += Fr(coef) * Fr(factorial(p + 1) ** 2, fa * fb) / (p + 1)
    return dict(R)


def reduce_p1(N, b):
    """P_red for f(y)=b y without the degree 0 term b m^2 : no m-dependence"""
    P = nls(N, 1, b)
    R = {}
    for lam, c in P.items():
        if simple_pairs(lam):
            continue
        R[lam] = c
    # -b/2 sum I_h^2 for the terms with k=0: from (b/2)(2(m^2 - sum I^2) + sum I^2)
    for n in range(-N, N + 1):
        R[tuple(sorted([(n, 1), (n, 1), (n, -1), (n, -1)]))] = -Fr(b) / 2
    return R


def ev(P, u):
    s = 0
    for lam, c in P.items():
        t = float(c)
        for n, sg in lam:
            t *= u[n] if sg > 0 else u[n].conjugate()
        s += t
    return s


def grad_ubar(P):
    """d/d ubar_n"""
    g = defaultdict(list)
    for lam, c in P.items():
        for x, mult in Counter(lam).items():
            if x[1] < 0:
                l = list(lam); l.remove(x)
                g[x[0]].append((tuple(l), float(c * mult)))
    return g


if __name__ == "__main__":
    random.seed(5)
    # Test of (3.1): symmetric coefficients
    N = 2
    P4 = reduce_p1(N, 1)
    Q6 = {k: v for k, v in nls(N, 2, 1).items() if not simple_pairs(k)}
    G = dict(P4); G.update(Q6)
    H = {lam: c * Fr(random.randint(-5, 5), 7) for lam, c in P4.items() if index(lam)}
    BB = bracket(G, H, 8)
    tG = {lam: c / orderings(lam) for lam, c in G.items()}
    tH = {lam: c / orderings(lam) for lam, c in H.items()}
    checked = 0
    for lam, c in BB.items():
        if len(lam) != 6 and random.random() > 0.05:
            continue
        r = len(lam)
        tot = Fr(0)
        for r1 in range(4, r + 2 - 3):
            r2 = r + 2 - r1
            if r2 != 4:
                continue
            # Sym: mean over all permutations; use distinct permutations with equal weight via random access of all choices of positions
            from itertools import combinations
            s = Fr(0); cnt = 0
            idx = range(r)
            for S in combinations(idx, r1 - 1):
                first = [lam[a] for a in S]
                second = [lam[a] for a in idx if a not in S]
                ch = -sum(x[1] for x in first); mo = -sum(x[0] * x[1] for x in first)
                cnt += 1
                if abs(ch) != 1:
                    continue
                cc = (ch * mo, ch)
                g1 = tG.get(tuple(sorted(first + [cc])), 0)
                h1 = tH.get(tuple(sorted(second + [(cc[0], -cc[1])])), 0)
                s += cc[1] * g1 * h1
            tot += r1 * r2 * s / cnt
        assert tot == c / orderings(lam), (lam, tot, c / orderings(lam))
        checked += 1
    print("(3.1) checked on", checked, "monomials (exact), N=2, G of degree 4+6, F of degree 4")

    # Test of (3.4): numeric flow versus series
    N = 2
    eps = 0.03
    P = dict(reduce_p1(N, 1)); P.update({k: v * Fr(1, 3) for k, v in Q6.items()})
    S = {lam: c for lam, c in P.items() if len(lam) == 4 and index(lam)}
    Fp = {lam: c / D(lam) for lam, c in S.items()}
    for lam in Fp:  # reality: F'_{bar lam} = - F'_lam, i.e. F = -i F' is real
        lb = tuple(sorted((n, -s) for n, s in lam))
        assert Fp[lb] == -Fp[lam]
    maxdeg = 10
    Delta = defaultdict(Fr)
    A = dict(P); B = dict(S)
    fac = 1
    for n in range(1, 5):
        A = {k: -v for k, v in bracket(A, Fp, maxdeg).items()}
        B = {k: -v for k, v in bracket(B, Fp, maxdeg).items()}
        fac *= n
        for k, v in A.items():
            Delta[k] += v / fac
        for k, v in B.items():
            Delta[k] -= v / (fac * (n + 1))
    P0 = defaultdict(Fr)
    for k, v in P.items():
        if k not in S:
            P0[k] += v
    for k, v in Delta.items():
        P0[k] += v
    P0 = {k: v for k, v in P0.items() if v}
    assert all(not (len(k) == 4 and index(k)) for k in P0)
    g = grad_ubar({k: v for k, v in Fp.items()})

    def vf(u):  # i u' = d_ubar F, F = -i F'  =>  u' = -i * (-i) dF' = - dF'/dubar
        out = {}
        for n in u:
            s = 0
            for lam, c in g.get(n, ()):
                t = c
                for m, sg in lam:
                    t *= u[m] if sg > 0 else u[m].conjugate()
                s += t
            out[n] = -s
        return out

    def flow(u, steps=60):
        h = 1.0 / steps
        for _ in range(steps):
            k1 = vf(u)
            k2 = vf({n: u[n] + h / 2 * k1[n] for n in u})
            k3 = vf({n: u[n] + h / 2 * k2[n] for n in u})
            k4 = vf({n: u[n] + h * k3[n] for n in u})
            u = {n: u[n] + h / 6 * (k1[n] + 2 * k2[n] + 2 * k3[n] + k4[n]) for n in u}
        return u

    base = {n: cmath.rect(random.uniform(0.5, 1), random.uniform(0, 6.28)) for n in range(-N, N + 1)}
    prev = None
    for eps in (0.4, 0.2, 0.1):
        u = {n: eps * z for n, z in base.items()}
        w = flow(dict(u))
        lhs = sum(n * n * abs(z) ** 2 for n, z in w.items()) + ev(P, w)
        rhs = sum(n * n * abs(z) ** 2 for n, z in u.items()) + ev(P0, u)
        err = abs(lhs - rhs)
        print(f"(3.4): eps={eps}: |H(phi(u)) - series up to degree {maxdeg}| = {err:.3e}" + (f"  ratio {prev/err:.0f} (2^12=4096)" if prev and err > 0 else ""))
        prev = err
