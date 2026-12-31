"""Exact check of the example {2^i + 2^j : i < j} in Z (remark in Section 3 (g) of the report). No proof.
For random graphs E on {0,...,n-1} let A = {2^i + 2^j : {i,j} in E}. We compute q(A) exactly by a branch search for
small A and compare with the lower bound max(size of a maximal matching, quasi-independent part of a largest star)
and with |A| <= 2 * (size of a maximal matching) * (maximal degree)."""
import random, itertools

def quasi_independent_max(A):
    """largest quasi-independent subset; keeps the set D of all differences of subset sums {sum n_b b : n in {-1,0,1}^B}"""
    A = sorted(A)
    best = 0
    def rec(i, size, sums):
        nonlocal best
        if size + len(A) - i <= best:
            return
        if i == len(A):
            best = max(best, size)
            return
        a = A[i]
        if a not in sums:            # B u {a} is quasi-independent iff a is not a {-1,0,1}-combination of B
            rec(i + 1, size + 1, sums | {s + a for s in sums} | {s - a for s in sums})
        rec(i + 1, size, sums)
        best = max(best, size)
    rec(0, 0, frozenset([0]))
    return best

random.seed(1)
worst = 0
for trial in range(60):
    n = random.choice([4, 5, 6])
    E = [e for e in itertools.combinations(range(n), 2) if random.random() < random.choice([.4, .7, 1.])]
    if not E or len(E) > 13:
        continue
    A = {2**i + 2**j for i, j in E}
    assert len(A) == len(E)
    used, mm = set(), 0
    for i, j in E:
        if i not in used and j not in used:
            used |= {i, j}; mm += 1
    deg = max(sum(v in e for e in E) for v in range(n))
    q = quasi_independent_max(A)
    assert len(A) <= 2 * mm * deg and q >= mm
    worst = max(worst, len(A) / q**2)
print("graphs on at most 6 vertices: largest |A|/q(A)^2 =", round(worst, 3))
for n in range(3, 7):
    A = {2**i + 2**j for i, j in itertools.combinations(range(n), 2)}
    print("complete graph, n =", n, " |A| =", len(A), " q(A) =", quasi_independent_max(A))
