"""Exact test of the sharper inequality
(*')  A|Psi|/|D| <= 2 C_* r (1+log w1)^al W(w1) w1^-2 w3^2 + r W(w3),   and   |s1 n1^2 + s2 n2^2| <= (r-1)|D| w3^2,
for all reduced monomials with r letters (see check_cancellation.py)."""
import itertools, math
from fractions import Fraction

def monomials(R, r):
    h = r // 2
    modes = [n for n in range(-R, R + 1) if n]
    by = {}
    for p in itertools.combinations_with_replacement(modes, h):
        by.setdefault(sum(p), []).append(p)
    for lst in by.values():
        for i, p in enumerate(lst):
            for q in lst[i + 1:]:
                if set(p) & set(q):
                    continue
                D = sum(n * n for n in p) - sum(n * n for n in q)
                if D:
                    yield D, sorted([(abs(n), 1) for n in p] + [(abs(n), -1) for n in q], key=lambda x: -x[0])

for r, R in ((4, 45), (6, 10)):
    ms = list(monomials(R, r))
    w2 = max(Fraction(abs(L[0][1] * L[0][0] ** 2 + L[1][1] * L[1][0] ** 2), (r - 1) * abs(D) * L[2][0] ** 2) for D, L in ms)
    print("r=%d, |n|<=%d: %d monomials; worst ratio of the bound for n1^2, n2^2: %.4f" % (r, R, len(ms), float(w2)))
    for M in (2, 3, 10, 40):
        w = max(Fraction(abs(sum(s * a ** M for a, s in L)), abs(D)) /
                (Fraction(2 * M * r * L[0][0] ** M * L[2][0] ** 2, L[0][0] ** 2) + r * L[2][0] ** M) for D, L in ms)
        print("   W=w^%d: worst ratio of (*') %.4f" % (M, float(w)))
    for C, al in ((3.0, 0.5), (10.0, 0.9)):
        lW = lambda x: C * ((1 + math.log(x)) ** (1 + al) - 1) / (1 + al)
        w = 0
        for D, L in ms:
            l1 = lW(L[0][0])
            b = 2 * C * r * (1 + math.log(L[0][0])) ** al * (L[2][0] / L[0][0]) ** 2 + r * math.exp(lW(L[2][0]) - l1)
            w = max(w, abs(sum(s * math.exp(lW(a) - l1) for a, s in L)) / abs(D) / b)
        print("   L'=%g(1+t)^%g: worst ratio of (*') %.4f" % (C, al, w))
