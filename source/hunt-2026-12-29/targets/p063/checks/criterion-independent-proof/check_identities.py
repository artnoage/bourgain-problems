"""Exact check (integers) of the algebraic identities used in the proof.

Discrete model: R is replaced by Z, Lebesgue measure by counting measure,
E is a finite subset of Z and beta: E -> Z is an arbitrary map, alpha = beta + id.
This is a check of signs and changes of variables only; it proves nothing.
"""
import random


def run(seed):
    rnd = random.Random(seed)
    E = sorted(rnd.sample(range(-8, 9), rnd.randint(1, 12)))
    Eset = set(E)
    beta = {y: rnd.randint(-3, 3) for y in E}
    A = set(rnd.sample(range(-8, 9), rnd.randint(1, 12)))
    B = set(rnd.sample(range(-8, 9), rnd.randint(1, 12)))
    s = rnd.randint(-4, 4)
    X = range(-60, 61)

    def T(f, g, x):
        return sum(f(x + y + beta[y]) * g(x + y) for y in E)

    def F(A_, w, x):
        y = w - x
        return int(y in Eset and (w + beta[y]) in A_)

    def m(S, z, s_):
        return sum(
            1
            for y in E
            if (y - z + s_) in Eset
            and (beta[y] + z) in S
            and (beta[y - z + s_] + 0) in S
        )

    ind = lambda M: (lambda u: int(u in M))
    gvals = {w: rnd.randint(-5, 5) for w in range(-12, 13)}
    g = lambda u: gvals.get(u, 0)

    for x in X:
        assert T(ind(A), g, x) == sum(F(A, w, x) * g(w) for w in range(-90, 91))

    for w in range(-10, 11):
        for wp in range(-10, 11):
            S = {a - wp for a in A}
            z = w - wp
            assert sum(F(A, w, x) * F(A, wp, x - s) for x in X) == m(S, z, s)
            lhs = sum(
                (F(A, w, x - s) - F(A, w, x)) * (F(A, wp, x - s) - F(A, wp, x))
                for x in X
            )
            assert lhs == (m(S, z, 0) - m(S, z, s)) + (m(S, z, 0) - m(S, z, -s))

    norm2 = sum((T(ind(A), ind(B), x - s) - T(ind(A), ind(B), x)) ** 2 for x in X)
    dbl = 0
    for w in B:
        for wp in B:
            S = {a - wp for a in A}
            z = w - wp
            dbl += 2 * m(S, z, 0) - m(S, z, s) - m(S, z, -s)
    assert norm2 == dbl

    S = A
    lhs = sum(g(z) * (m(S, z, s) - m(S, z, 0)) for z in range(-40, 41))
    u = lambda x: T(ind(S), g, x)
    rhs = sum((u(x + s) - u(x)) * F(S, 0, x) for x in X)
    assert lhs == rhs

    assert sum(F(S, 0, x) for x in X) == sum(1 for y in E if beta[y] in S) <= len(E)


for seed in range(400):
    run(seed)
print("all identities verified exactly on 400 random discrete models")
