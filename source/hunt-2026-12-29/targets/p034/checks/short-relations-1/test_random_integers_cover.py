"""
Illustration: the conclusion of the Example after Theorem 2 holds for RANDOM sets of integers (which do not have (S) by Theorem 3 (b)
if |A|/log n is unbounded): disjoint relations of length <= eta log n cover at least half (here: nearly all) of A.
Greedy search for disjoint relations a+b=c+d (length 4), then a+b+c = d+e+f (length 6).
"""
import random, math, itertools
random.seed(2)
def greedy(A, r):
    """remove disjoint relations sum_{S} = sum_{S'} with |S|=|S'|=r from A; returns the rest and the number of relations"""
    A = list(A); cnt = 0
    while True:
        seen = {}; found = None
        random.shuffle(A)
        for S in itertools.combinations(A, r):
            t = sum(S)
            if t in seen and not set(seen[t]) & set(S):
                found = (seen[t], S); break
            seen.setdefault(t, S)
        if not found: return A, cnt
        cnt += 1
        bad = set(found[0]) | set(found[1])
        A = [a for a in A if a not in bad]
for e2, N in ((16, 120), (20, 160), (24, 220), (30, 300)):
    n = 2**e2
    A = random.sample(range(1, n+1), N)
    rest4, c4 = greedy(A, 2)
    rest6, c6 = greedy(rest4, 3)
    print(f"n=2^{e2}, log n={math.log(n):.1f}, |A|={N} = {N/math.log(n):.1f} log n: {c4} disjoint relations of length 4, then {c6} of length 6; "
          f"uncovered {len(rest6)} of {N}; 6/log n = {6/math.log(n):.2f}")
