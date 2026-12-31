"""Exact-integer test of the inequality (*) used in the second proof of (D.19).

Reduced monomials: r letters (n_i, sign_i), n_i != 0, no conjugate pair,
  sum sign_i = 0,  sum sign_i n_i = 0,  D = sum sign_i n_i^2 != 0,
  A*Psi = sum sign_i W(|n_i|).
(*)  A|Psi|/|D| <= 4 C_* r^3 (1+log w1)^al W(w1) w1^-2 w3^2 + r W(w3)      (|n_1|>=|n_2|>=...)
For W(w)=w^M everything is integral (C_*=M, al=0) and the test is exact.
Also tested: the inequality |n_1^2 -+ n_2^2| <= 2 r |D| w3^2 on which it rests, and w1 <= (r-1) w2.
"""
import itertools
import math
from fractions import Fraction


def reduced(pos, neg):
    return not (set(pos) & set(neg))


def test_int(R, M, r):
    h = r // 2
    modes = [n for n in range(-R, R + 1) if n != 0]
    bysum = {}
    for pos in itertools.combinations_with_replacement(modes, h):
        bysum.setdefault(sum(pos), []).append(pos)
    worst = Fraction(0)
    worst2 = Fraction(0)
    cnt = 0
    zero_div = 0
    for s, lst in bysum.items():
        for i, pos in enumerate(lst):
            for neg in lst[i + 1:]:
                if not reduced(pos, neg):
                    continue
                D = sum(n * n for n in pos) - sum(n * n for n in neg)
                if D == 0:
                    zero_div += 1
                    continue
                cnt += 1
                L = sorted([(abs(n), 1, n) for n in pos] + [(abs(n), -1, n) for n in neg], key=lambda x: -x[0])
                w1, w2, w3 = L[0][0], L[1][0], L[2][0]
                assert w1 <= (r - 1) * w2
                Psi = sum(sg * w ** M for w, sg, _ in L)
                bound = Fraction(4 * M * r ** 3 * w1 ** M * w3 * w3, w1 * w1) + r * w3 ** M
                q = Fraction(abs(Psi), abs(D)) / bound
                worst = max(worst, q)
                comb = L[0][1] * w1 * w1 + L[1][1] * w2 * w2
                q2 = Fraction(abs(comb), 2 * r * abs(D) * w3 * w3)
                worst2 = max(worst2, q2)
    return cnt, zero_div, float(worst), float(worst2)


def test_float(R, C, al, r):
    """W = exp(Lf(log w)), Lf'(t) = C (1+t)^al  (so C_* = C)"""
    def lW(w):
        t = math.log(w)
        return C * ((1 + t) ** (1 + al) - 1) / (1 + al)
    h = r // 2
    modes = [n for n in range(-R, R + 1) if n != 0]
    bysum = {}
    for pos in itertools.combinations_with_replacement(modes, h):
        bysum.setdefault(sum(pos), []).append(pos)
    worst = 0.0
    cnt = 0
    for s, lst in bysum.items():
        for i, pos in enumerate(lst):
            for neg in lst[i + 1:]:
                if not reduced(pos, neg):
                    continue
                D = sum(n * n for n in pos) - sum(n * n for n in neg)
                if D == 0:
                    continue
                cnt += 1
                L = sorted([(abs(n), 1) for n in pos] + [(abs(n), -1) for n in neg], key=lambda x: -x[0])
                w1, w3 = L[0][0], L[2][0]
                l1 = lW(w1)
                Psi = sum(sg * math.exp(lW(w) - l1) for w, sg in L)
                bound = 4 * C * r ** 3 * (1 + math.log(w1)) ** al * w3 * w3 / (w1 * w1) + r * math.exp(lW(w3) - l1)
                worst = max(worst, abs(Psi) / abs(D) / bound)
    return cnt, worst


if __name__ == "__main__":
    for r, R in ((4, 40), (6, 9)):
        for M in (2, 10, 40):
            print("r=%d R=%d M=%d: tested %d, zero divisors %d, worst ratio (*) %.4f, worst ratio of (n1^2,n2^2)-bound %.4f"
                  % ((r, R, M) + test_int(R, M, r)))
    for r, R in ((4, 40), (6, 9)):
        for C, al in ((3.0, 0.5), (10.0, 0.9)):
            c, w = test_float(R, C, al, r)
            print("r=%d R=%d L'=%.0f(1+t)^%.1f: tested %d, worst ratio (*) %.4f" % (r, R, C, al, c, w))
