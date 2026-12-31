r"""Tests around the estimate of q in Corollary 2 and around Corollary 3(c).

Part 1.  Random configurations in Z, Z^2 and Z_2^n:  A of small doubling, y_1..y_m, Lambda' = union of (y_i+a_0)+(A-A);
         X = maximal subset of Y' that is quasi-independent modulo 2A-2A; Q = a (greedy, then locally improved)
         quasi-independent subset of E.  Exact checks: decomposition b = sum n_x x + c with c in 3A-3A, |l_x| <= q,
         c-part of the subset sums in 3qA-3qA, 2^q <= (2q+1)^|X| |3qA-3qA|.
Part 2.  Second derivation: quasi-independence of the lifted set {(c(b), n(b))} in Gamma x Z^X; exact lower bound for
         kappa^(b'), and the inequality delta^2 q / 2 <= log ||k||_inf with the exact numbers of the example.
Part 3.  Corollary 3(c) for sample parameters: the displayed inequality fails from some j_1 on.
Tests, not proofs.
"""
import itertools
import math
import random
from fractions import Fraction

rnd = random.Random(5)


def add(x, y, mod):
    return tuple((a + b) % mod if mod else a + b for a, b in zip(x, y))


def neg(x, mod):
    return tuple((-a) % mod if mod else -a for a in x)


def sset(A, B, mod):
    return {add(a, b, mod) for a in A for b in B}


def multi(A, s, t, mod):
    r = len(next(iter(A)))
    cur = {tuple([0] * r)}
    nA = {neg(a, mod) for a in A}
    for _ in range(s):
        cur = sset(cur, A, mod)
    for _ in range(t):
        cur = sset(cur, nA, mod)
    return cur


def signed_sums(X, mod, r):
    """dict: value -> list of n (first few) of all sums with coefficients -1,0,1"""
    cur = {tuple([0] * r): [()]}
    for x in X:
        new = {}
        for v, ns in cur.items():
            for c in (-1, 0, 1):
                w = add(v, tuple(c * t for t in x), mod)
                new.setdefault(w, []).extend(n + (c,) for n in ns)
        cur = new
    return cur


def is_qi(Q, mod, r):
    """quasi-independent (all subset sums different)"""
    s = {tuple([0] * r)}
    for b in Q:
        t = {add(v, b, mod) for v in s}
        if t & s:
            return False
        s |= t
    return True


def is_qi_mod(X, V, mod, r):
    if not X:
        return True
    zero = tuple([0] * len(X))
    for v, ns in signed_sums(X, mod, r).items():
        if v in V and any(n != zero for n in ns):
            return False
    return True


def configuration(kind):
    if kind == "Z":
        r, mod = 1, 0
        A = {(rnd.choice((1, 1, 3)) * i,) for i in range(rnd.randrange(2, 9))}
        if rnd.random() < 0.4:
            A |= {(rnd.randrange(-20, 20),)}
        Y = [(rnd.randrange(-10 ** rnd.randrange(1, 6), 10 ** rnd.randrange(1, 6)),) for _ in range(rnd.randrange(2, 7))]
    elif kind == "Z2":
        r, mod = 2, 0
        A = {(i, j) for i in range(rnd.randrange(1, 4)) for j in range(rnd.randrange(2, 4))}
        Y = [(rnd.randrange(-300, 300), rnd.randrange(-300, 300)) for _ in range(rnd.randrange(2, 6))]
    else:
        r, mod = 9, 2
        d = rnd.randrange(1, 4)
        A = set()
        for v in itertools.product((0, 1), repeat=d):
            A.add(tuple(v) + (0,) * (r - d))
        if rnd.random() < 0.5 and len(A) > 2:
            A.discard(next(iter(A)))
        Y = [tuple(rnd.randrange(2) for _ in range(r)) for _ in range(rnd.randrange(2, 7))]
    return A, Y, mod, r


def lifted_qi(pairs, mod):
    """is {(c, n)} in Gamma x Z^X quasi-independent?"""
    s = set()
    r, k = len(pairs[0][0]), len(pairs[0][1])
    s.add((tuple([0] * r), tuple([0] * k)))
    for c, n in pairs:
        t = {(add(v, c, mod), tuple(a + b for a, b in zip(m, n))) for v, m in s}
        if t & s:
            return False
        s |= t
    return True


def main():
    cnt = 0
    worst1 = worst2 = 0.0
    maxq = 0
    for kind in ("Z", "Z2", "F2"):
        for _ in range(120):
            A, Y, mod, r = configuration(kind)
            if len(A) < 2:
                continue
            nA = len(A)
            D = Fraction(len(sset(A, A, mod)), nA)
            a0 = sorted(A)[0]
            AmA = multi(A, 1, 1, mod)
            V2 = multi(A, 2, 2, mod)
            Yp = [add(y, a0, mod) for y in Y]
            X = []
            for y in Yp:                                            # maximal by one greedy pass
                if y not in X and is_qi_mod(X + [y], V2, mod, r):
                    X.append(y)
            S = signed_sums(X, mod, r)
            # representation b = sum n_x x + c, c in 3A-3A, for b in y_i + A
            E, rep = [], {}
            C33 = multi(A, 3, 3, mod)
            for y in Y:
                yp = add(y, a0, mod)
                found = None
                if yp in X:
                    found = (tuple(1 if x == yp else 0 for x in X), tuple([0] * r))
                else:
                    for v, ns in S.items():
                        d = add(yp, neg(v, mod), mod)
                        if d in V2:
                            found = (ns[0], d)
                            break
                assert found is not None                            # (5.1) from maximality
                for a in A:
                    b = add(y, a, mod)
                    if b not in rep:
                        c = add(found[1], add(a, neg(a0, mod), mod), mod)
                        assert c in C33
                        rep[b] = (found[0], c)
                        E.append(b)
            # quasi-independent subset of E
            best = []
            for _ in range(8):
                order = E[:]
                rnd.shuffle(order)
                Q = []
                for b in order:
                    if any(b) and len(Q) < 13 and is_qi(Q + [b], mod, r):
                        Q.append(b)
                if len(Q) > len(best):
                    best = Q
            Q = best
            q = len(Q)
            if q == 0:
                continue
            cnt += 1
            maxq = max(maxq, q)
            C3q = multi(A, 3 * q, 3 * q, mod) if nA * q < 120 else None
            vals = {}
            for sub in itertools.product((0, 1), repeat=q):
                l = [0] * len(X)
                c = tuple([0] * r)
                for e, b in zip(sub, Q):
                    if e:
                        n, cb = rep[b]
                        l = [u + v for u, v in zip(l, n)]
                        c = add(c, cb, mod)
                assert all(abs(u) <= q for u in l)
                assert C3q is None or c in C3q
                key = (tuple(l), c)
                assert key not in vals                               # subset sums different -> pairs different
                vals[key] = 1
            if C3q is not None:
                lhs, rhs = q * math.log(2), len(X) * math.log(2 * q + 1) + math.log(len(C3q))
                assert lhs <= rhs + 1e-9
                worst1 = max(worst1, lhs / rhs)
            # second derivation
            pairs = [(rep[b][1], rep[b][0]) for b in Q]
            assert lifted_qi(pairs, mod)
            A4 = multi(A, 4, 0, mod)
            nX = len(X)
            delta = None
            for c, n in pairs:
                J4 = Fraction(sum(1 for u in A4 if add(u, neg(c, mod), mod) in A4), len(A4))
                assert J4 >= Fraction(nA, len(A4)) >= 1 / D ** 4
                f = Fraction(1)
                for u in n:
                    f *= 1 - Fraction(abs(u), 2 * nX)
                assert f >= Fraction(1, 2)
                val = J4 * f
                delta = val if delta is None else min(delta, val)
            assert delta >= 1 / (2 * D ** 4)
            knorm = len(A4) * (2 * nX) ** nX if nX else len(A4)
            lhs2, rhs2 = float(delta) ** 2 * q / 2, math.log(knorm)
            assert lhs2 <= rhs2
            worst2 = max(worst2, lhs2 / rhs2)
            bound = 8 * float(D) ** 8 * (4 * math.log(D) + math.log(nA) + (nX * math.log(2 * nX) if nX else 0))
            assert q <= bound
    print(f"{cnt} configurations in Z, Z^2, Z_2^9 with |A| >= 2; q up to {maxq}")
    print(f"text: decomposition, |l_x| <= q, c in 3qA-3qA, 2^q <= (2q+1)^|X| |3qA-3qA|: hold; largest log-ratio {worst1:.3f}")
    print(f"second derivation: lifted sets quasi-independent, kappa^(b') >= 1/(2D^4), delta^2 q/2 <= log||k||_inf: hold; largest ratio {worst2:.4f}")

    # Part 3: Corollary 3(c)
    for rho, c, k0 in ((1.5, 0.1, 1), (2.0, 0.6, 1), (3.0, 0.0, 5), (1.1, 0.09, 1)):
        cp = (c + math.log(rho)) / 2                 # c < c' < log(rho)
        kappa = 0.5 * (cp / (c + 1e-12) - 1) if c > 0 else 1.0
        kappa = min(kappa, 5.0)
        assert c * (1 + kappa) < cp
        r = 1
        while rho ** (-r) / (1 - rho ** (-r)) >= 0.5:
            r += 1
        L = 2 * r * (math.log(2) + c * (1 + kappa) + kappa) / kappa
        j1 = 1
        while True:
            m = math.ceil(kappa * j1 / r)
            N = math.exp(c * (1 + kappa) * j1)
            quasi = 0.5 * math.exp(cp * j1) > 2 * N       # sum n_x x is outside [-2N, 2N]
            contradiction = m > max(1.0, math.log(N + 1) / L)
            if quasi and contradiction:
                break
            j1 += 1
        # must hold for all larger j1 as well (checked on a range)
        for j in range(j1, j1 + 400):
            m = math.ceil(kappa * j / r)
            lN = c * (1 + kappa) * j
            assert math.log(0.5) + cp * j > math.log(2) + lN and m > max(1.0, (lN + math.log1p(math.exp(-lN))) / L)
        print(f"Corollary 3(c), rho={rho}, c={c}: kappa={kappa:.3f}, r={r}, L={L:.2f}: contradiction for all tested j_1 >= {j1}")


if __name__ == "__main__":
    main()
