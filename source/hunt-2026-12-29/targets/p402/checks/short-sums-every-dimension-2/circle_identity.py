"""Exact (rational) test of (4.1): |x-w|^2 = 2s (A0 - <x-x_c,e>) for x in S, w in the circle C,
and of the hyperplane case |x-w|^2 = |x-x_1|^2 + 1.  Also: the ratio |x-w|^2/|x-w0|^2 does not depend on x in S
(rotations that fix S pointwise), and nu(B(w,r)) <= r for the arc."""
from fractions import Fraction as F
import random, math
random.seed(1)
def rat(): return F(random.randint(-30, 30), random.randint(1, 12))
def unit(n):
    """rational point of the unit sphere S^{n-1} (stereographic projection)"""
    u = [rat() for _ in range(n-1)]
    s = sum(a*a for a in u)
    return [2*a/(1+s) for a in u] + [(s-1)/(1+s)]
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def pyth():
    m, n = random.randint(2, 9), random.randint(1, 8)
    while n == m: n = random.randint(1, 8)
    a, b, c = abs(m*m-n*n), 2*m*n, m*m+n*n
    return F(a, c), F(b, c)
tests = 0
for d in (2, 3, 4, 5):
    for _ in range(200):
        # sphere: R = a/b with A0 = sqrt(1+R^2) = c/b rational
        co, si = pyth()
        R, A0 = si/co, 1/co
        assert A0*A0 - R*R == 1
        xc = [rat() for _ in range(d)]; e = unit(d)
        x1 = [xc[j] + R*e[j] for j in range(d)]
        centre = [xc[j] + A0*e[j] for j in range(d)]
        assert A0 - R == 1/(A0+R) and A0 - R <= 1
        pts = [[xc[j] + R*u[j] for j in range(d)] for u in (unit(d) for _ in range(3))]
        ratios = {}
        for _ in range(3):
            c, s_ = pyth(); c *= random.choice((-1, 1))
            s, q = A0 + c, s_
            w = [xc[j] + s*e[j] for j in range(d)] + [q]
            assert s > 0 and s*s + q*q + R*R == 2*A0*s
            for k, x in enumerate(pts):
                D = sum((x[j]-w[j])**2 for j in range(d)) + q*q
                y = [x[j]-xc[j] for j in range(d)]
                assert D == 2*s*(A0 - dot(y, e)); tests += 1
                ratios.setdefault((s, q), []).append(D/(A0 - dot(y, e)))
        for v in ratios.values(): assert len(set(v)) == 1
        # hyperplane through x1 with normal e
        for _ in range(3):
            c, s_ = pyth()
            w = [x1[j] + c*e[j] for j in range(d)] + [s_]
            z = [rat() for _ in range(d)]; h = dot(z, e); z = [z[j]-h*e[j] for j in range(d)]
            x = [x1[j]+z[j] for j in range(d)]
            assert sum((x[j]-w[j])**2 for j in range(d)) + s_*s_ == dot(z, z) + 1; tests += 1
print('exact identities (4.1):', tests, 'cases, all equal')
# nu = (1/10) arc length on the arc {sin phi >= 1/2}
worst = 0.
for _ in range(20000):
    r = 10**random.uniform(-4, 0)
    # centre w of the ball anywhere near the arc
    ph = random.uniform(0, 2*math.pi); rad = 1 + random.uniform(-r, r)
    cx, cy = rad*math.cos(ph), rad*math.sin(ph)
    # arc of the unit circle inside the disc: |phi-ph| <= arccos((1+rad^2-r^2)/(2 rad))
    v = (1+rad*rad-r*r)/(2*rad)
    if v >= 1: continue
    half = math.acos(max(-1, v))
    worst = max(worst, 2*half/10/r)
print('sup nu(B(w,r))/r on samples: %.4f  (pi/10 = %.4f)' % (worst, math.pi/10))
print('nu(W) = %.4f, cos(1/2) = %.4f' % (2*math.pi/30, math.cos(.5)))
