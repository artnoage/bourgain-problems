"""Lemma 4.1, exact rational arithmetic.

R(t) = sum over S of prod_{S} t_a * 2^{-|S|} #{eps in {-1,1}^S : sum eps_a a = 0}.
Checked: w(S) >= 1, 0 <= w(S+a) - w(S) <= w(S), the difference is 0 for a not in <S>;
         conditional probability of b under Q is <= 2 t_b / (1 + t_b);
         d/dt_a log R(t) <= P(a in <S'>), S' Bernoulli(2 t_b);
         also the intermediate bound by Q(a in <S>) and the domination Q(up-set) <= P(up-set).
"""
import itertools
import random
from fractions import Fraction

from abgroup import AbGroup, signed_zero_sums


def run(group, A, t, a):
    n = len(A)
    others = [i for i in range(n) if i != a]
    coeff = {}
    for mask in range(1 << n):
        S = [A[i] for i in range(n) if mask >> i & 1]
        coeff[mask] = Fraction(signed_zero_sums(group, S), 2 ** len(S))

    def w(mask):
        total, sub = Fraction(0), mask
        while True:
            total += coeff[sub]
            if sub == 0:
                return total
            sub = (sub - 1) & mask

    wv = {m: w(m) for m in range(1 << n)}
    span = {m: group.span(A[i] for i in range(n) if m >> i & 1) for m in range(1 << n)}
    ok = True
    for m in range(1 << n):
        ok &= wv[m] >= 1
        for i in range(n):
            if not m >> i & 1:
                d = wv[m | 1 << i] - wv[m]
                ok &= 0 <= d <= wv[m]
                if A[i] not in span[m]:
                    ok &= d == 0

    R0 = dR = Fraction(0)
    pi = {}
    for m in range(1 << n):
        if m >> a & 1:
            continue
        pr = Fraction(1)
        for i in others:
            pr *= t[i] if m >> i & 1 else 1 - t[i]
        pi[m] = pr
        R0 += pr * wv[m]
        dR += pr * (wv[m | 1 << a] - wv[m])
    direct = Fraction(0)
    for m in range(1 << n):
        pr = Fraction(1)
        for i in range(n):
            if m >> i & 1:
                pr *= t[i]
        direct += pr * coeff[m]
    R = R0 + t[a] * dR
    ok &= direct == R
    Q = {m: pi[m] * wv[m] / R0 for m in pi}
    for m in pi:
        for i in others:
            if not m >> i & 1:
                tot = Q[m] + Q[m | 1 << i]
                if tot > 0:
                    ok &= Q[m | 1 << i] / tot <= 2 * t[i] / (1 + t[i])
    qa = sum((Q[m] for m in pi if A[a] in span[m]), Fraction(0))
    pa = Fraction(0)
    for m in pi:
        pr = Fraction(1)
        for i in others:
            pr *= 2 * t[i] if m >> i & 1 else 1 - 2 * t[i]
        if A[a] in span[m]:
            pa += pr
    ok &= dR / R <= qa <= pa
    return ok, (dR / R / pa if pa else None)


def main():
    rng = random.Random(1)
    groups = [[4, 2], [12], [9], [8], [2, 2, 2], [3, 3], [6, 2], [4, 4], [36], [8, 2], [9, 3], [5, 5]]
    bad = cases = 0
    worst = Fraction(0)
    for orders in groups:
        g = AbGroup(orders)
        for _ in range(14):
            n = rng.randint(2, min(8, g.size - 1))
            A = rng.sample(range(1, g.size), n)
            t = [Fraction(rng.randint(0, 12), 24) for _ in range(n)]
            ok, ratio = run(g, A, t, rng.randrange(n))
            cases += 1
            bad += not ok
            if ratio is not None:
                worst = max(worst, ratio)
    print(f"Lemma 4.1: {cases} cases (exact), failures: {bad}, largest quotient left/right = {float(worst):.4f}")
    # t = 1/2 everywhere: S' = all of A minus a, the extreme case of the hypothesis
    bad = cases = 0
    for orders in groups:
        g = AbGroup(orders)
        for _ in range(5):
            n = rng.randint(2, min(8, g.size - 1))
            A = rng.sample(range(1, g.size), n)
            ok, _ = run(g, A, [Fraction(1, 2)] * n, rng.randrange(n))
            cases += 1
            bad += not ok
    print(f"Lemma 4.1 with t = 1/2: {cases} cases, failures: {bad}")


if __name__ == "__main__":
    main()
