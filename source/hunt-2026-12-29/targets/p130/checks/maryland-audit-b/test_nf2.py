"""
Exact check of the recursion and of the formula (8.2) in Section 8 (second normal form), for 3 modes.
Series in (theta,y) at a fixed value of eta (eta is only a parameter for the bracket {.,.}_I).
Monomials e^{i l.theta} y^m are keys (l,m).  Coefficients in Q(i) mod a 62-bit prime, both embeddings.
P_* is a random real trigonometric polynomial, containing also l=0 terms, y-linear terms and y-free terms.
"""
import random, sys, time
from math import factorial
from gfpoly import Q, ONE, ZERO, IM, ratc, P as PRIME

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
K2 = int(sys.argv[3]) if len(sys.argv) > 3 else 3
random.seed(seed)
Ih = [Q.make(random.randint(1, 50), random.randint(51, 99)) for _ in range(n)]      # I_j
om = [Q.make(random.randint(-10 ** 6, 10 ** 6), 999983) for _ in range(n)]           # omega_j(eta)
Iinv = [x.inv() for x in Ih]


def add(A, B, c=ONE):
    r = dict(A)
    for k, v in B.items():
        t = r.get(k, ZERO) + v * c
        if t.iszero():
            r.pop(k, None)
        else:
            r[k] = t
    return r


def scale(A, c):
    return {k: v * c for k, v in A.items()}


def bracket(F, G):
    """sum_j I_j^{-1}(F_theta_j G_y_j - F_y_j G_theta_j)"""
    r = {}
    for (l, m), f in F.items():
        for (l2, m2), g in G.items():
            fg = f * g
            for j in range(n):
                c = l[j] * m2[j] - m[j] * l2[j]
                if c:
                    ll = tuple(a + b for a, b in zip(l, l2))
                    mm = tuple(a + b - (1 if i == j else 0) for i, (a, b) in enumerate(zip(m, m2)))
                    v = fg * IM * Q(c) * Iinv[j]
                    r[(ll, mm)] = r.get((ll, mm), ZERO) + v
    return {k: v for k, v in r.items() if not v.iszero()}


def conj(F):
    return {(tuple(-a for a in l), m): c.conj() for (l, m), c in F.items()}


def eq(A, B):
    return not add(A, B, Q(-1))


def rand_real(count, maxl, maxm):
    d = {}
    for _ in range(count):
        l = tuple(random.randint(-maxl, maxl) for _ in range(n))
        m = [0] * n
        for _ in range(random.randint(0, maxm)):
            m[random.randrange(n)] += 1
        d[(l, tuple(m))] = ratc()
    return add(d, conj(d))


e = lambda j: tuple(1 if i == j else 0 for i in range(n))
z0 = (0,) * n
N0 = {(z0, e(j)): om[j] * Ih[j] for j in range(n)}
Pst = rand_real(4, 1, 2)
# add l=0 terms (twist and linear terms)
Pst = add(Pst, {(z0, tuple(2 if i == 0 else 0 for i in range(n))): Q.make(1, 3),
                (z0, tuple(1 if i < 2 else 0 for i in range(n))): Q.make(2, 7), (z0, e(1)): Q.make(1, 5)})
assert eq(conj(Pst), Pst)
print("P_*: %d monomials" % len(Pst))


def ad(F, G):
    return bracket(G, F)


def comps(total, parts):
    if parts == 0:
        if total == 0:
            yield ()
        return
    for a in range(1, total - parts + 2):
        for rest in comps(total - a, parts - 1):
            yield (a,) + rest


F, Z, Y = {}, {}, {}
t0 = time.time()


def chain(qs, G):
    for a in reversed(qs):
        G = ad(F[a], G)
    return G


for q in range(1, K2 + 1):
    y = {}
    for k in range(2, q + 1):
        for qs in comps(q, k):
            y = add(y, chain(qs, N0), Q.make(1, factorial(k)))
    for k in range(0, q):
        for qs in comps(q - 1, k):
            y = add(y, chain(qs, Pst), Q.make(1, factorial(k)))
    Y[q] = y
    Z[q] = {k: v for k, v in y.items() if k[0] == z0}
    F[q] = {}
    for (l, m), v in y.items():
        if l != z0:
            d = ZERO
            for j in range(n):
                d = d + om[j] * Q(l[j])
            F[q][(l, m)] = v * (IM * d).inv()
    assert eq(bracket(N0, F[q]), add(Z[q], y, Q(-1)))        # {N_0,F}_I = Z - Y
    assert eq(conj(F[q]), F[q]) and eq(conj(Z[q]), Z[q])
    print("q=%d: #Y=%d #Z=%d  (%.1fs)" % (q, len(y), len(Z[q]), time.time() - t0))

# Taylor sum with F = sum z^q F^(q), graded by the order in z; term ad^k/k! (N_0 + z P_*)
total = {o: {} for o in range(0, K2 + 1)}
for k in range(0, K2 + 1):
    for o in range(0, K2 + 1):
        for qs in (comps(o, k) if k else ([()] if o == 0 else [])):
            total[o] = add(total[o], chain(qs, N0), Q.make(1, factorial(k)))
        if o >= 1:
            for qs in (comps(o - 1, k) if k else ([()] if o == 1 else [])):
                total[o] = add(total[o], chain(qs, Pst), Q.make(1, factorial(k)))
assert eq(total[0], N0)
for o in range(1, K2 + 1):
    assert eq(total[o], Z[o])
    print("order %d of the finite Taylor sum = Z^(%d): ok (%d monomials, all with l=0)" % (o, o, len(Z[o])))
print("ALL OK seed=%d n=%d K2=%d (%.1fs)" % (seed, n, K2, time.time() - t0))
