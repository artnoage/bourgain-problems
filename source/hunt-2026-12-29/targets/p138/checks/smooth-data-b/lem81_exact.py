# Lemma 8.1, inequality (8.1): exact margins (coefficient of x = m_n, constants ignored).
# Variables: a = x^-/x, b = x'/x. All functions are piecewise linear, so the extrema are attained
# at intersection points of the lines which bound the domains and of the kink G = 0.
from fractions import Fraction as F
from itertools import combinations

g = F(1, 10**4)
inact = F(98999, 100000)      # a_j <= 2^{-0.98999 x^-}   (j not active at n-1)
low = F(12, 10) + g + F(2, 10**7)   # a_j >= 2^{-low x'}  (j close at n')


def G(a, b):
    return max(F(0), F(495, 1000) * a - F(6, 10) * b)


# lines alpha*a + beta*b = gamma
box = [(F(1), F(0), F(1)), (F(1), F(0), F(999, 1000)), (F(0), F(1), F(0)), (F(1), F(-1), F(0)),
       (F(495, 1000), F(-6, 10), F(0))]
case1 = box + [(inact, -low, F(0))]


def vertices(lines, ok):
    for (a1, b1, c1), (a2, b2, c2) in combinations(lines, 2):
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        a = (c1 * b2 - c2 * b1) / det
        b = (a1 * c2 - a2 * c1) / det
        if F(999, 1000) <= a <= 1 and 0 <= b <= a and ok(a, b):
            yield a, b


eps = F(1, 10**4)
m1 = min((eps - G(a, b), float(a), float(b)) for a, b in vertices(case1, lambda a, b: inact * a <= low * b))
m2 = min((F(6, 10) * (1 - b) - G(a, b) + eps, float(a), float(b)) for a, b in vertices(box, lambda a, b: True))


def loss3(a, b):
    # log2 of (a_j/u)^{1/2}: -0.494995 a + 0.6 b + 1e-7, and <= 0 because a_j <= u_{n',j}
    return min(F(0), -inact / 2 * a + F(6, 10) * b + F(1, 10**7))


lines3 = box + [(-inact / 2, F(6, 10), -F(1, 10**7))]
m3 = min((-G(a, b) + eps - loss3(a, b), float(a), float(b)) for a, b in vertices(lines3, lambda a, b: True))
for name, m in (("case 1 (close->close)", m1), ("case 2 (far->far)", m2), ("case 3 (far->close)", m3)):
    print(name, "minimal margin %.4e x" % float(m[0]), "at x^-/x=%.6f x'/x=%.6f" % m[1:])
