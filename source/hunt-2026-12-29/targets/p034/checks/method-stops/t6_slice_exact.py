"""Exact check (rational arithmetic) of the example against (2.2) for all M.

G = {-1,1}^{n+1} with coordinates a, e_1, ..., e_n; delta = 1/4, n = 4l, l odd, k = n/4.
a is uniform; given a, (e_j) is uniform on the slice {sum e_j = k + a} or on {sum e_j = k + 3a},
each with probability 1/2.  By symmetry the coefficients depend only on s = |S|:
    E e_S = mean over the four slices of kappa_s,   E a e_S = signed mean,
where kappa_s(sigma) = E(e_1...e_s) on {sum e_j = sigma}, with the recursion
    (n-s) kappa_{s+1} = sigma kappa_s - s kappa_{s-1}.
Test: E e_1 = 1/4 exactly and all other coefficients at characters != 1 are < 1/4 in modulus.
Then with a small admixture of prod(1+e_j/4)dx the density is positive, and with
A = (all characters != 1) this measure is a maximiser nu^M with Act(M) = {e_1,...,e_n}.
The projection of a on span(1, e_1, ..., e_n) is c*sum(e_j - 1/4), c = Cov(a,S)/Var(S).
"""
from fractions import Fraction as Fr


def kappas(n, sigma):
    k = [Fr(1), Fr(sigma, n)]
    for s in range(1, n):
        k.append((sigma * k[s] - s * k[s - 1]) / (n - s))
    return k


def slices(n, k):
    return [(k - 3, -1), (k - 1, -1), (k + 1, 1), (k + 3, 1)]


def check(n):
    k = n // 4
    assert 4 * k == n and k % 2 == 1
    tab = [(kappas(n, sig), sgn) for sig, sgn in slices(n, k)]
    even = [sum(t[s] for t, _ in tab) / 4 for s in range(n + 1)]
    odd = [sum(sg * t[s] for t, sg in tab) / 4 for s in range(n + 1)]
    assert even[1] == Fr(1, 4)
    others = [abs(even[s]) for s in range(2, n + 1)] + [abs(odd[s]) for s in range(0, n + 1)]
    worst = max(others)
    # last kappa must be +-1 (consistency of the recursion)
    assert all(abs(t[n]) == 1 for t, _ in tab)
    vals = [sig - k for sig, _ in slices(n, k)]
    var = Fr(sum(v * v for v in vals), 4)
    cov = Fr(sum(v * (1 if v > 0 else -1) for v in vals), 4)
    c = cov / var
    return worst, worst < Fr(1, 4), c, n * c * c


print("delta = 1/4, exact rational arithmetic")
print("   n   largest other coefficient   < 1/4 ?   c     sum |c|^2")
first = None
for l in list(range(3, 40, 2)) + [51, 75, 101]:
    n = 4 * l
    worst, ok, c, sq = check(n)
    if ok and first is None:
        first = n
    if not ok:
        first = None
    if l < 16 or l > 37:
        print(f"{n:4d}   {float(worst):.6f}                    {ok}     {c}   {float(sq):.2f}")
print("holds for all tested n >=", first)
