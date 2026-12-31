"""Lemma 4.3 (paper version): two elements of a random order are interchanged.

For small families E in a vector space over F_p (with equal and proportional images allowed) we go
through ALL orders pi of E and check
  (1) (pi, b) -> pi^b is injective on {pi good, b in Cl(pi)};
  (2) the sum over good pi of |Cl(pi)| is exactly n! (the paper needs <= n!);
  (3) the last element of the shortest initial segment of pi^b whose span contains a-bar is b;
  (4) the integral over [0,K], computed exactly as an integral of a polynomial in u/K, is exactly K.
Negative control: in Z/4 with subgroups instead of subspaces the statement fails.
"""
import itertools
import math
import random
from fractions import Fraction

from abgroup import AbGroup


def check_all_orders(group, images, a, linear=True):
    """images: list of group elements (repetitions allowed); a: index of the distinguished element."""
    n = len(images)
    p = group.exponent
    total = 0
    seen = {}
    injective = True
    recover = True
    span_cache = {}

    def span(key):
        if key not in span_cache:
            span_cache[key] = group.span(images[i] for i in key)
        return span_cache[key]

    for pi in itertools.permutations(range(n)):
        pos = pi.index(a)
        pred = frozenset(pi[:pos])
        sp = span(pred)
        if images[a] in sp:
            continue
        bigger = span(pred | {a})
        for b in range(n):
            if images[b] in bigger and images[b] not in sp:
                total += 1
                lst = list(pi)
                i, j = pos, pi.index(b)
                lst[i], lst[j] = lst[j], lst[i]
                key = tuple(lst)
                if key in seen:
                    injective = False
                seen[key] = b
                for k in range(n + 1):
                    if images[a] in span(frozenset(key[:k])):
                        if k == 0 or key[k - 1] != b:
                            recover = False
                        break
                else:
                    recover = False
    return total, math.factorial(n), injective, recover


def exact_integral(group, images, a):
    """(1/K) * int_0^K E[g_u(a) 1{a-bar not in Q_u(a)}] du, exact, with q = u/K."""
    others = [i for i in range(len(images)) if i != a]
    k = len(others)
    acc = Fraction(0)
    for mask in range(1 << k):
        chosen = [others[i] for i in range(k) if mask >> i & 1]
        sp = group.span(images[i] for i in chosen)
        if images[a] in sp:
            continue
        bigger = group.span([images[i] for i in chosen] + [images[a]])
        g = sum(1 for x in images if x in bigger and x not in sp)
        m = len(chosen)
        # int_0^1 q^m (1-q)^(k-m) dq = m! (k-m)! / (k+1)!
        acc += g * Fraction(math.factorial(m) * math.factorial(k - m), math.factorial(k + 1))
    return acc


def main():
    rng = random.Random(20261231)
    bad = 0
    cases = 0
    configs = [([2, 2, 2], 7), ([2, 2], 7), ([3, 3], 7), ([3], 6), ([5], 6), ([5, 5], 6), ([2, 2, 2, 2], 7), ([7], 5)]
    for orders, nmax in configs:
        g = AbGroup(orders)
        for _ in range(30):
            n = rng.randint(1, nmax)
            images = [rng.randint(1, g.size - 1) for _ in range(n)]
            a = rng.randrange(n)
            total, fact, inj, rec = check_all_orders(g, images, a)
            integral = exact_integral(g, images, a)
            cases += 1
            if total != fact or not inj or not rec or integral != 1:
                bad += 1
                print("FAIL", g, [g.elements[i] for i in images], a, total, fact, inj, rec, integral)
    print(f"vector spaces: {cases} families, failures: {bad}")

    # Complete enumeration for very small spaces.
    bad = cases = 0
    for orders, n in [([2, 2], 4), ([3], 4), ([2, 2, 2], 3), ([3, 3], 3)]:
        g = AbGroup(orders)
        for images in itertools.product(range(1, g.size), repeat=n):
            total, fact, inj, rec = check_all_orders(g, list(images), 0)
            integral = exact_integral(g, list(images), 0)
            cases += 1
            if total != fact or not inj or not rec or integral != 1:
                bad += 1
    print(f"all families with n elements in F_2^2 (4), F_3 (4), F_2^3 (3), F_3^2 (3): {cases}, failures: {bad}")

    # Larger families, only the exact integral.
    bad = cases = 0
    for orders in ([2, 2, 2, 2], [3, 3, 3], [5, 5], [2] * 5):
        g = AbGroup(orders)
        for _ in range(6):
            n = rng.randint(9, 12)
            images = [rng.randint(1, g.size - 1) for _ in range(n)]
            cases += 1
            if exact_integral(g, images, rng.randrange(n)) != 1:
                bad += 1
    print(f"larger families, exact integral = K: {cases}, failures: {bad}")

    # Negative control: no exchange property in Z/4 (a = 1, many b = 2 or b = 1).
    g = AbGroup([4])
    worst = Fraction(0)
    for n1 in range(1, 5):
        for n2 in range(0, 5):
            images = [1] * n1 + [2] * n2
            val = exact_integral(g, images, 0)
            worst = max(worst, val)
    print("control, Z/4 with subgroups instead of subspaces: largest integral/K found =", worst, "(> 1 expected)")


if __name__ == "__main__":
    main()
