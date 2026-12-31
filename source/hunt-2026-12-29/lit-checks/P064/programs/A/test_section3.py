#!/usr/bin/env python3
"""Exact tests (rational arithmetic only) for Section 3 of hexagon:2612.12324v1.

A. Lemma 3.2: the constant D = (dk)! |a_d|^(k(k+1)/2).
   A1: exact version.  {a' : A(x+P(b+n)) - A(x+P(b)) integer valued} modulo Z^k has exponent equal to the
       largest invariant factor of the integer matrix W_{ji} = Delta^j (Q^i)(0), Q(n) = x+P(b+n).  It must divide D.
   A2: perturbed version: a' = (solution of A1) + eps, eps_i = O(L^-i);  compare  max L^i ||D a'_i||
       with max M^j ||alpha_j||.
B. The filtration G'_j = G_{ceil(j/d)} : bracket condition and Taylor coefficients of n -> g(x+P(n)).
C. The factorization g = eps g_1 gamma of the proof of Prop. 3.1 in the unipotent group U_4 (step 3, degree 4
   filtration in which the characters become dependent on the second layer), and in the Heisenberg group:
   n_i in the image of A_i, g_1 in H, Taylor coefficients in H cap G_i, period q of gamma(t)Gamma
   although the numerators of b_i are huge; descent identity.
"""
import itertools, math, random
from fractions import Fraction as Fr

random.seed(64)


# ---------------------------------------------------------------- helpers: integer matrices
def smith_largest(W):
    """largest invariant factor (rank = number of columns assumed) = d_k / d_{k-1} (gcds of minors)."""
    rows, k = len(W), len(W[0])

    def det(M):
        n = len(M)
        M = [list(map(Fr, r)) for r in M]
        d = Fr(1)
        for i in range(n):
            p = next((r for r in range(i, n) if M[r][i] != 0), None)
            if p is None:
                return 0
            if p != i:
                M[i], M[p] = M[p], M[i]
                d = -d
            d *= M[i][i]
            for r in range(i + 1, n):
                f = M[r][i] / M[i][i]
                for c in range(i, n):
                    M[r][c] -= f * M[i][c]
        return int(d)

    def g(s):
        v = 0
        for R in itertools.combinations(range(rows), s):
            for C in itertools.combinations(range(k), s):
                v = math.gcd(v, det([[W[r][c] for c in C] for r in R]))
        return v

    return g(k) // (g(k - 1) if k > 1 else 1)


def pval(c, n):
    return sum(a * n**i for i, a in enumerate(c))


def fdiff(vals):
    """binomial coefficients alpha_0..alpha_m from the values at 0..m"""
    out, v = [], list(vals)
    while v:
        out.append(v[0])
        v = [b - a for a, b in zip(v, v[1:])]
    return out


def dist(x):
    x = Fr(x)
    f = x - math.floor(x)
    return min(f, 1 - f)


# ---------------------------------------------------------------- A
def test_A():
    print("A1. largest invariant factor of W divides D = (dk)! |a_d|^(k(k+1)/2)")
    for d in (2, 3, 4):
        for k in (1, 2, 3):
            if d * k > 9:
                continue
            fails, maxf = 0, 0
            trials = 60 if d * k <= 6 else 15
            for _ in range(trials):
                ad = random.choice([1, 2, 3, 4, 6, -5])
                P = [random.randint(-12, 12) for _ in range(d)] + [ad]
                x, b = random.randint(-10**6, 10**6), random.randint(-1000, 1000)
                Q = [x + pval(P, b + n) for n in range(d * k + 1)]
                al = [fdiff([q**i for q in Q]) for i in range(1, k + 1)]
                W = [[al[i][j] for i in range(k)] for j in range(1, d * k + 1)]
                f = smith_largest(W)
                D = math.factorial(d * k) * abs(ad) ** (k * (k + 1) // 2)
                maxf = max(maxf, f)
                fails += D % f != 0
            print(f"   d={d} k={k}: {trials} random (P,x,b), failures {fails}, largest exponent met {maxf}")
    print("A2. perturbed version (exact rationals): max_i L^i ||D a_i'|| / max_j M^j ||alpha_j||")
    for d, k in ((2, 1), (2, 2), (2, 3), (3, 2)):
        worst = Fr(0)
        for _ in range(200):
            N = random.choice([10**3, 10**4, 10**5])
            L = N**d
            ad = random.choice([1, 2, -3])
            P = [random.randint(-9, 9) for _ in range(d)] + [ad]
            x, b = random.randint(-L, L), random.randint(-N, N)
            M = random.randint(N // 4, N)
            D = math.factorial(d * k) * abs(ad) ** (k * (k + 1) // 2)
            # rational part: a_i' = u_i / r with A(x+P(b+n)) integer valued up to a constant; take multiples of 1/|a_d|-type
            # solutions by testing small denominators, plus an arbitrary integer polynomial
            r = random.choice([1, 2, 3, 4, 6, 12])
            Q = [x + pval(P, b + n) for n in range(d * k + 1)]
            u = None
            for _t in range(200):
                cand = [random.randint(0, r - 1) for _ in range(k)]
                al = fdiff([sum(Fr(cand[i - 1], r) * q**i for i in range(1, k + 1)) for q in Q])
                if all(a.denominator == 1 for a in al[1:]):
                    u = cand
                    break
            if u is None:
                u = [0] * k
            eps = [Fr(random.randint(-1000, 1000), 1000 * 50 * D) / L**i for i in range(1, k + 1)]
            a = [Fr(u[i], r) + random.randint(-5, 5) + eps[i] for i in range(k)]
            al = fdiff([sum(a[i - 1] * q**i for i in range(1, k + 1)) for q in Q])
            kap = max(M**j * dist(al[j]) for j in range(1, d * k + 1))
            kap2 = max(L**i * dist(D * a[i - 1]) for i in range(1, k + 1))
            if kap:
                worst = max(worst, kap2 / kap)
        print(f"   d={d} k={k}: largest ratio in 200 trials {float(worst):.3g} "
              f"(D up to {math.factorial(d*k)*3**(k*(k+1)//2)}, N/M <= 4)")


# ---------------------------------------------------------------- unipotent matrices over Q
def mat(n):
    return [[Fr(0)] * n for _ in range(n)]


def eye(n):
    m = mat(n)
    for i in range(n):
        m[i][i] = Fr(1)
    return m


def mul(A, B):
    n = len(A)
    return [[sum(A[i][l] * B[l][j] for l in range(i, j + 1)) if j >= i else Fr(0) for j in range(n)] for i in range(n)]


def add(A, B, s=1):
    return [[a + s * b for a, b in zip(r, q)] for r, q in zip(A, B)]


def scal(c, A):
    return [[c * a for a in r] for r in A]


def expm(X):
    n = len(X)
    R, T = eye(n), eye(n)
    for i in range(1, n):
        T = scal(Fr(1, i), mul(T, X))
        R = add(R, T)
    return R


def logm(g):
    n = len(g)
    Y = add(g, eye(n), -1)
    R, T = mat(n), eye(n)
    for i in range(1, n):
        T = mul(T, Y)
        R = add(R, scal(Fr((-1) ** (i + 1), i), T))
    return R


def inv(g):
    return expm(scal(-1, logm(g)))


def binom(t, i):
    r = Fr(1)
    for j in range(i):
        r = r * (t - j) / (j + 1)
    return r


def elem(n, coeffs):
    X = mat(n)
    for (i, j), c in coeffs.items():
        X[i][j] = Fr(c)
    return X


def isint(g):
    return all(x.denominator == 1 for r in g for x in r)


# ---------------------------------------------------------------- B
def test_B():
    print("B. filtration G_{ceil(j/d)} and the Taylor coefficients of n -> g(x+P(n)) in U_4")
    n = 4
    wt = {(0, 1): 1, (1, 2): 2, (2, 3): 1, (0, 2): 3, (1, 3): 3, (0, 3): 4}  # weights: G_i = span{weight >= i}
    k = 4
    for d, P in ((2, [0, 0, 1]), (2, [3, -1, 2]), (3, [1, 0, -2, 1])):
        for i in range(1, 40):
            for j in range(1, 40):
                assert math.ceil(i / d) + math.ceil(j / d) >= math.ceil((i + j) / d)
        gi = {i: expm(elem(n, {e: Fr(random.randint(-10**6, 10**6), random.randint(1, 10**4)) for e in wt if wt[e] >= i}))
              for i in range(1, k + 1)}

        def g(t):
            r = eye(n)
            for i in range(1, k + 1):
                r = mul(r, expm(scal(binom(t, i), logm(gi[i]))))
            return r

        x = random.randint(-1000, 1000)
        seq = [g(x + pval(P, m)) for m in range(d * k + 4)]
        # divide by g'(0) on the left first; then extract Taylor coefficients successively
        g0i = inv(seq[0])
        seq = [mul(g0i, s) for s in seq]
        ok = True
        for j in range(1, d * k + 4):
            h = seq[j]
            lg = logm(h)
            lev = math.ceil(j / d)
            for e, w in wt.items():
                if w < lev and lg[e[0]][e[1]] != 0:
                    ok = False
            if j > d * k and any(lg[e[0]][e[1]] for e in wt):
                ok = False
            seq = [mul(expm(scal(-binom(m, j), lg)), s) for m, s in enumerate(seq)]
        print(f"   d={d}, P={P}: j-th Taylor coefficient lies in G_ceil(j/{d}) and vanishes for j>{d*k}: {ok}")


# ---------------------------------------------------------------- C
def solve_minor(A, rhs):
    """A: r x m integer matrix, rhs in the image; returns a solution supported on a maximal minor and the minor."""
    r, m = len(A), len(A[0]) if A else 0
    # find rank and a nonzero maximal minor by brute force
    def det(M):
        n = len(M)
        if n == 0:
            return Fr(1)
        M = [list(map(Fr, q)) for q in M]
        d = Fr(1)
        for i in range(n):
            p = next((q for q in range(i, n) if M[q][i] != 0), None)
            if p is None:
                return Fr(0)
            if p != i:
                M[i], M[p] = M[p], M[i]
                d = -d
            d *= M[i][i]
            for q in range(i + 1, n):
                f = M[q][i] / M[i][i]
                for c in range(i, n):
                    M[q][c] -= f * M[i][c]
        return d

    for rk in range(min(r, m), -1, -1):
        for R in itertools.combinations(range(r), rk):
            for C in itertools.combinations(range(m), rk):
                dt = det([[A[i][j] for j in C] for i in R])
                if dt != 0:
                    sol = [Fr(0)] * m
                    for idx, c in enumerate(C):
                        Mi = [[(rhs[i] if jj == idx else A[i][j]) for jj, j in enumerate(C)] for i in R]
                        sol[c] = det(Mi) / dt
                    good = all(sum(A[i][j] * sol[j] for j in range(m)) == rhs[i] for i in range(r))
                    return sol, abs(dt), rk, good
    return [Fr(0)] * m, 1, 0, all(v == 0 for v in rhs)


def factor_test(n, basis, wt, k, etas, D, N, label, big=10**9, quiet=False):
    """etas: list of integer vectors on the superdiagonal coordinates (i,i+1)."""
    L = N * N
    r = len(etas)

    def deta(X):  # D * d eta_j (X)
        return [D * sum(e[i] * X[i][i + 1] for i in range(n - 1)) for e in etas]

    # build z_i = (rational point with huge numerators) + (error of size L^-i) + (arbitrary kernel element)
    z = {}
    for i in range(1, k + 1):
        B = [e for e in basis if wt[e] >= i]
        X = mat(n)
        if B:
            # rational points a with A_i a integral: denominators dividing D * (minor); choose directly with denominator D
            den = D
            X = elem(n, {e: Fr(random.randint(-big, big), den) for e in B})
            Ai = [[D * (et[e[0]] if e[1] - e[0] == 1 else 0) for e in B] for et in etas]
            target = [Fr(random.randint(-big, big)) for _ in etas]
            sol, _mn, _rk, good = solve_minor(Ai, target)
            if good:  # full row rank on this layer: an arbitrary integer vector n_i is allowed
                X = elem(n, dict(zip(B, sol)))
            X = add(X, elem(n, {e: Fr(random.randint(-1000, 1000), 1000 * L**i) for e in B}))
            # kernel part: arbitrary non-superdiagonal coordinates, and a kernel vector of the characters on this layer
            X = add(X, elem(n, {e: Fr(random.randint(-10**7, 10**7), 9999991) for e in B if e[1] - e[0] > 1}))
            sup = [e for e in B if e[1] - e[0] == 1]
            # find a kernel vector by brute force
            for v in itertools.product(range(-12, 13), repeat=len(sup)):
                if any(v) and all(sum(e[s[0]] * c for s, c in zip(sup, v)) == 0 for e in etas):
                    lam = Fr(random.randint(1, 10**7), 9999991)
                    X = add(X, elem(n, {s: lam * c for s, c in zip(sup, v)}))
                    break
        z[i] = X

    def G(zz, t):
        S = mat(n)
        for i in range(1, k + 1):
            S = add(S, scal(binom(t, i), zz[i]))
        return expm(S)

    e_, b_ = {}, {}
    minors = 1
    ranks = []
    for i in range(1, k + 1):
        B = [e for e in basis if wt[e] >= i]
        A = [[D * (et[e[0]] if e[1] - e[0] == 1 else 0) for e in B] for et in etas]
        val = deta(z[i])
        ni = [round(v) for v in val]
        ri = [v - m for v, m in zip(val, ni)]
        assert all(abs(q) < Fr(1, 4) for q in ri)
        bs, mn, rk, ok1 = solve_minor(A, [Fr(m) for m in ni])
        es, mn2, rk2, ok2 = solve_minor(A, ri)
        assert ok1 and ok2, "n_i or r_i is not in the image of A_i"
        ranks.append(rk)
        minors *= mn
        b_[i] = elem(n, dict(zip(B, bs))) if B else mat(n)
        e_[i] = elem(n, dict(zip(B, es))) if B else mat(n)
    minors = int(minors)
    # exact checks
    Kmax = 0
    seq = []
    for t in range(0, k + 6):
        g, ep, ga = G(z, t), G(e_, t), G(b_, t)
        g1 = mul(mul(inv(ep), g), inv(ga))
        assert mul(mul(ep, g1), ga) == g
        assert all(v == 0 for v in deta(logm(g1))), "g_1 is not in H"
        seq.append(g1)
    # Taylor coefficients of g_1
    assert seq[0] == eye(n)
    for j in range(1, k + 6):
        lg = logm(seq[j])
        for e in basis:
            if lg[e[0]][e[1]] != 0:
                assert j <= k and wt[e] >= j, "Taylor coefficient outside G_j"
        assert all(v == 0 for v in deta(lg))
        seq = [mul(expm(scal(-binom(m, j), lg)), s) for m, s in enumerate(seq)]
    # period of gamma(t) Gamma: q must come only from denominators
    dens = 1
    for i in range(1, k + 1):
        for row in b_[i]:
            for c in row:
                dens = dens * c.denominator // math.gcd(dens, c.denominator)
    # coordinates of gamma(t)^{-1} gamma(t+u): matrix entries are polynomials in t,u; common denominator divides
    # (dens * k! )^(n-1) * (n-1)!^2 ... we compute the true period and compare with that number
    recipe = (dens * math.factorial(k)) ** (n - 1) * math.factorial(n - 1) ** 2
    q = None
    cand = sorted(d for d in divisors(recipe) if d <= 10**7)
    for c in cand:
        if all(isint(mul(inv(G(b_, t)), G(b_, t + c))) for t in range(0, 2 * k * (n - 1) + 2)):
            q = c
            break
    maxnum = max(abs(c.numerator) for i in b_ for row in b_[i] for c in row)
    # smoothness of eps
    incr = max(abs(x) for t in (0, L // 3, L - 1) for row in add(mul(G(e_, t + 1), inv(G(e_, t))), eye(n), -1) for x in row)
    if not quiet:
        print(f"   {label}: ranks of A_i {ranks}, minors {minors}, denominators of b_i {dens}, largest numerator {maxnum:.2e}, "
          f"period q={q}, L*|eps(t+1)eps(t)^-1 - 1| <= {float(incr * L):.3g}: all identities exact")
    # descent identity  eps_j g_1(t) gamma_a Gamma = eps_j gamma_a (gamma_a^-1 g_1(t) gamma_a) Gamma for t = a mod q
    if q and q <= 5000:
        for t in (3, 7, 11):
            a = t % q
            ga_t, ga_a = G(b_, t), G(b_, a)
            assert isint(mul(inv(ga_a), ga_t))
    return q


def divisors(n):
    ds = [1]
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            ds = [x * p**i for x in ds for i in range(e + 1)]
        p += 1
    if n > 1:
        ds = [x * p for x in ds for p in (1, n)]
    return ds


def test_C():
    print("C. factorization g = eps g_1 gamma (exact rational arithmetic)")
    # Heisenberg = U_3, degree 2 filtration and a degree 3 filtration with b-coordinate in G_2
    b3 = [(0, 1), (1, 2), (0, 2)]
    factor_test(3, b3, {(0, 1): 1, (1, 2): 1, (0, 2): 2}, 2, [[2, 3]], 1, 1000, "U_3, degree 2, eta=(2,3)")
    factor_test(3, b3, {(0, 1): 1, (1, 2): 2, (0, 2): 3}, 3, [[2, 3]], 2, 1000, "U_3, degree 3, eta=(2,3), D=2")
    factor_test(3, b3, {(0, 1): 1, (1, 2): 2, (0, 2): 3}, 3, [[1, 2], [3, 1]], 1, 1000,
                "U_3, degree 3, two characters, rank falls")
    b4 = [(0, 1), (2, 3), (1, 2), (0, 2), (1, 3), (0, 3)]
    w4 = {(0, 1): 1, (1, 2): 2, (2, 3): 1, (0, 2): 3, (1, 3): 3, (0, 3): 4}
    factor_test(4, b4, w4, 4, [[2, 3, -1], [4, 6, 5]], 1, 1000, "U_4, degree 4, eta=(2,3,-1),(4,6,5)")
    factor_test(4, b4, w4, 4, [[0, 1, 0]], 3, 1000, "U_4, degree 4, eta=(0,1,0), D=3")
    factor_test(4, b4, {e: e[1] - e[0] for e in b4}, 3, [[1, -2, 3], [2, 1, 1]], 1, 1000,
                "U_4, lower central filtration, two characters")
    # random characters: the identities are asserted inside factor_test
    qs = []
    for trial in range(40):
        rr = random.choice([1, 2])
        etas = [[random.randint(-6, 6) for _ in range(3)] for _ in range(rr)]
        if any(not any(e) for e in etas) or (rr == 2 and all(etas[0][i] * etas[1][j] == etas[0][j] * etas[1][i]
                                                            for i in range(3) for j in range(3))):
            continue
        q = factor_test(4, b4, w4, 4, etas, random.choice([1, 2]), 1000, "", quiet=True)
        qs.append(q)
    print(f"   {len(qs)} random tuples in U_4 (degree 4): all identities exact; periods q found: {sorted(qs, key=lambda v: (v is None, v))}")
    # commutator condition: for H = common kernel of two characters in U_4 the triple commutators vanish
    n = 4
    for etas in ([[2, 3, -1], [4, 6, 5]], [[0, 1, 0]], [[1, 0, 0]], [[2, 3, -1]]):
        sup = [v for v in itertools.product(range(-9, 10), repeat=3)
               if all(sum(a * b for a, b in zip(e, v)) == 0 for e in etas)]
        val = set()
        for _ in range(300):
            hs = []
            for _i in range(3):
                v = random.choice(sup)
                hs.append(expm(elem(n, {(0, 1): v[0], (1, 2): v[1], (2, 3): v[2], (0, 2): random.randint(-5, 5),
                                       (1, 3): random.randint(-5, 5), (0, 3): random.randint(-5, 5)})))

            def comm(a, b):
                return mul(mul(inv(a), inv(b)), mul(a, b))

            c = comm(comm(hs[0], hs[1]), hs[2])
            val.add(c[0][3])
        print(f"   triple commutators of H = kernel of {etas}: xi takes {'only the value 0' if val == {0} else 'nonzero values'}")


if __name__ == "__main__":
    test_A()
    test_B()
    test_C()
