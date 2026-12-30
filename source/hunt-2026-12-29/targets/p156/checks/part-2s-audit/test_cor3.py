"""Audit of S.0: Corollary 3 (four functions, both maps, a = 1, -1), images of lines, Remark S1, examples in S.3 and S.4.
Exact arithmetic with sympy where possible, plus floating point checks."""
import sympy as sp, random, math
from sympy import cos, sin, pi, Rational as R, symbols, simplify, expand_trig, expand

x, y, om, w1, w2, Y = symbols('x y omega omega1 omega2 Y', real=True)


def Tskew(p, j, tau=1, o1=0, o2=om):
    X, Z = p
    j = sp.Integer(j)
    return (X + tau * j * Z + j * o1 + tau * j * (j - 1) / 2 * o2, Z + j * o2)


def iszero(expr):
    """exact zero test: rewrite in exponentials"""
    e = sp.expand(sp.expand(expr.rewrite(sp.exp)), power_exp=True)
    e = sp.simplify(sp.powsimp(sp.expand(e)))
    return sp.simplify(e) == 0


print('--- T^{-1} for the skew-shift ---')
print(Tskew((x, y), -1), '  claimed (x - y + omega, y - omega)')

print('--- image of lines under T^j ---')
b, c, j = symbols('b c j')
# (x,y) with x + b y = c ; (x',y') = T^j(x,y); claim x' + (b-j) y' = c + (b j - j(j+1)/2) omega
xp = x + j * y + j * (j - 1) / 2 * om
yp = y + j * om
lhs = xp + (b - j) * yp - (c + (b * j - j * (j + 1) / 2) * om)
print('identity residual with x = c - b y:', sp.simplify(sp.expand(lhs.subs(x, c - b * y))))

print('--- the four functions on l_+ and l_- , and v on the lines ---')
for a, cc in ((1, R(1, 2)), (-1, 0)):
    def v(p):
        return cos(2 * pi * p[0]) + a * cos(2 * pi * p[1])
    lp = (cc - Y, Y)
    lm = (cc + Y, Y)
    print('a =', a, 'v on l+:', iszero(v(lp)), ' v on l-:', iszero(v(lm)))
    f1 = -a + a * cos(2 * pi * (Y + om))
    f2 = -a * cos(2 * pi * (2 * Y - om)) + a * cos(2 * pi * (Y - om))
    f3 = -a * cos(4 * pi * Y) + a * cos(2 * pi * (Y + om))
    f4 = -a * cos(2 * pi * om) + a * cos(2 * pi * (Y - om))
    print('   v(T)  on l+ ok:', iszero(v(Tskew(lp, 1)) - f1))
    print('   v(T-) on l+ ok:', iszero(v(Tskew(lp, -1)) - f2))
    print('   v(T)  on l- ok:', iszero(v(Tskew(lm, 1)) - f3))
    print('   v(T-) on l- ok:', iszero(v(Tskew(lm, -1)) - f4))
    # rotation
    def Trot(p, j):
        return (p[0] + j * w1, p[1] + j * w2)
    for name, l in (('l+', lp), ('l-', lm)):
        s = v(Trot(l, 1)) + v(Trot(l, -1)) - 2 * a * cos(2 * pi * Y) * (cos(2 * pi * w2) - cos(2 * pi * w1))
        print('   rotation sum on', name, 'ok:', iszero(s))
    # g on the lines
    for name, l in (('l+', lp), ('l-', lm)):
        dvx = sp.diff(cos(2 * pi * x) + a * cos(2 * pi * y), x).subs({x: l[0], y: l[1]}, simultaneous=True)
        print('   d_x v on', name, '=', sp.simplify(dvx))

print('--- (N1) for the skew-shift, numerically: max |v o T^j| on l_+- for j up to 60, small denominators included ---')
import cmath
def vnum(X, Z, a):
    return math.cos(2 * math.pi * X) + a * math.cos(2 * math.pi * Z)
worst = 1e9
for a, cc in ((1, .5), (-1, 0.)):
    for omv in (0.6180339887498949, math.sqrt(2) - 1, 0.01 * math.sqrt(3), 0.49 + 0.001 * math.sqrt(2)):
        for s in (1, -1):
            for jj in list(range(-60, 0)) + list(range(1, 61)):
                m = 0
                for t in range(200):
                    Yv = t / 200 * 1.0
                    X = cc - s * Yv
                    XX = X + jj * Yv + jj * (jj - 1) / 2 * omv
                    m = max(m, abs(vnum(XX, Yv + jj * omv, a)))
                if m < worst:
                    worst = m; arg = (a, omv, s, jj)
print('smallest sup over the lines:', worst, 'at', arg)

print('--- example in S.4 (only the last condition of (N2) fails) ---')
s1, s2 = sin(2 * pi * w1), sin(2 * pi * w2)
k1, k2 = cos(2 * pi * w1), cos(2 * pi * w2)
def vex(X, Z):
    return s1 * s2 * (1 - cos(2 * pi * X)) * cos(2 * pi * Z) - (1 - k1) * k2 * sin(2 * pi * X) * sin(2 * pi * Z)
print('sum v(w1,y+w2)+v(-w1,y-w2) = 0 :', iszero(vex(w1, Y + w2) + vex(-w1, Y - w2)))
print('v(w1,y+w2) =', sp.simplify(sp.expand(sp.expand_trig(vex(w1, Y + w2)))))
print('d_x v at x=0:', sp.simplify(sp.diff(vex(x, Y), x).subs(x, 0)))

print('--- example in S.3: v = sin 2 pi y (2 + cos 2 pi x): lines on which v is constant ---')
v3 = lambda X, Z: sin(2 * pi * Z) * (2 + cos(2 * pi * X))
print('v on y=0:', v3(x, 0), ', v on y=1/2:', sp.simplify(v3(x, R(1, 2))))
print('N2 sum on y=0:', sp.simplify(sp.expand_trig(v3(x + w1, w2) + v3(x - w1, -w2))))
