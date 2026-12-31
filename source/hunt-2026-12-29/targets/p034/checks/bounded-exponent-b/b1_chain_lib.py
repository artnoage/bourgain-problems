import math
from abgroup import size


def dense_subset(G, A0):
    best = None
    for U in G.subgroups():
        if U == 1:
            continue
        r = size(A0 & U) / math.log(size(U))
        if best is None or r > best[0] + 1e-12:
            best = (r, U)
    return A0 & best[1], best[1]


def between(G, lo, hi):
    return [U for U in G.subgroups() if U & lo == lo and U & hi == U]
