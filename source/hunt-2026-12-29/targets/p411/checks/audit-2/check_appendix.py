"""Random test of the appendix (step (4) in BK Theorem 5.1).

A = {x in I, m(x) <= y <= p(x)}, m <= p convex.  Claim: if a (possibly degenerate) parallelogram has its four
vertices in A, then at least one of its sides is contained in A.
We draw piecewise linear convex functions (exact rational arithmetic), so that containment of a side can be decided
exactly by checking the break points.
"""
import random
from fractions import Fraction as Q

random.seed(12345)


def convex_pl(n):
    """random convex piecewise linear function on [0,1] with n pieces: list of (x_i,y_i)."""
    xs = sorted({Q(random.randint(1, 999), 1000) for _ in range(n - 1)})
    xs = [Q(0)] + xs + [Q(1)]
    slopes = sorted(Q(random.randint(-3000, 3000), 1000) for _ in range(len(xs) - 1))
    ys = [Q(0)]
    for i in range(len(xs) - 1):
        ys.append(ys[-1] + slopes[i] * (xs[i + 1] - xs[i]))
    return xs, ys


def ev(f, x):
    xs, ys = f
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            return ys[i] + (ys[i + 1] - ys[i]) * (x - xs[i]) / (xs[i + 1] - xs[i])
    raise ValueError


def seg_in_A(m, p, P, R):
    """is the segment PR contained in A? both functions piecewise linear: check end points and break points"""
    (x0, y0), (x1, y1) = P, R
    if x0 == x1:
        return all(ev(m, x0) <= y <= ev(p, x0) for y in (y0, y1))
    cand = {x0, x1}
    for f in (m, p):
        for x in f[0]:
            if min(x0, x1) <= x <= max(x0, x1):
                cand.add(x)
    for x in cand:
        y = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        if not (ev(m, x) <= y <= ev(p, x)):
            return False
    return True


tests = 0
viol = 0
while tests < 60000:
    m = convex_pl(random.randint(1, 6))
    q = convex_pl(random.randint(1, 6))
    # p := m + convex nonneg function (then p convex, p>=m) or max(m, q+shift)
    if random.random() < 0.5:
        shift = Q(random.randint(-500, 500), 1000)
        xs = sorted(set(m[0]) | set(q[0]))
        # add crossing points so that max is piecewise linear on the grid
        grid = set(xs)
        for i in range(len(xs) - 1):
            a, b = xs[i], xs[i + 1]
            da = ev(m, a) - ev(q, a) - shift
            db = ev(m, b) - ev(q, b) - shift
            if da * db < 0:
                grid.add(a + (b - a) * da / (da - db))
        xs = sorted(grid)
        p = (xs, [max(ev(m, x), ev(q, x) + shift) for x in xs])
    else:
        xs = sorted(set(m[0]) | set(q[0]))
        mn = min(ev(q, x) for x in xs)
        t = Q(random.randint(0, 300), 1000)
        p = (xs, [ev(m, x) + t * (ev(q, x) - mn) + Q(random.randint(0, 1), 50) * 0 for x in xs])
    # choose random parallelogram with vertices in A: choose three points in A and test the fourth
    for _ in range(400):
        pts = []
        for _ in range(3):
            x = Q(random.randint(0, 1000), 1000)
            lo, hi = ev(m, x), ev(p, x)
            y = lo + (hi - lo) * random.choice([Q(0), Q(1), Q(random.randint(0, 100), 100)])
            pts.append((x, y))
        p1, p2, p3 = pts
        p4 = (p2[0] + p3[0] - p1[0], p2[1] + p3[1] - p1[1])
        if not (0 <= p4[0] <= 1):
            continue
        if not (ev(m, p4[0]) <= p4[1] <= ev(p, p4[0])):
            continue
        if len({p1, p2, p3, p4}) < 4:
            continue
        tests += 1
        sides = [(p1, p2), (p3, p4), (p1, p3), (p2, p4)]
        if not any(seg_in_A(m, p, *s) for s in sides):
            viol += 1
            print("VIOLATION", m, p, p1, p2, p3, p4)
print("parallelograms tested:", tests, " violations:", viol)
