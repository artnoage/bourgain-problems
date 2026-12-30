"""Exact identities used in Lemma 3 and in the second derivation (sympy, polynomial identities)."""
import sympy as sp
from sympy import Rational as R

# (1) homogeneous Vandermonde: det(c^3, c^2 s, c s^2, s^3) = prod_{i<i'} (c_i s_i' - s_i c_i')
c = sp.symbols('c1:5'); s = sp.symbols('s1:5')
M = sp.Matrix(4, 4, lambda i, k: c[i] ** (3 - k) * s[i] ** k)
P = sp.Integer(1)
for i in range(4):
    for j in range(i + 1, 4): P *= (c[i] * s[j] - s[i] * c[j])
print("homogeneous Vandermonde:", sp.expand(M.det(method='berkowitz') - P) == 0)

# (2) derivatives of tan: w_0 = cos^3 (1, tan, tan', tan'') = (c^3, c^2 s, pi c, 2 pi^2 s)
x = sp.symbols('x', real=True)
T = sp.tan(sp.pi * x); C = sp.cos(sp.pi * x); S = sp.sin(sp.pi * x)
print("w_0:", [sp.simplify(C ** 3 * T - C ** 2 * S), sp.simplify(C ** 3 * sp.diff(T, x) - sp.pi * C), sp.simplify(C ** 3 * sp.diff(T, x, 2) - 2 * sp.pi ** 2 * S)])

# (3) formula (2.6): integrand identity
e, t, ss, E = sp.symbols('e t s E')
lhs = e * t / (1 + (ss * e * t - E) ** 2) - e * t / (1 + E ** 2)
c0, s0 = sp.symbols('c0 s0')
rhs = e ** 2 * c0 ** 3 * ss * t ** 2 * (2 * s0 - ss * e * t * c0) / (1 - 2 * ss * e * t * s0 * c0 + ss ** 2 * e ** 2 * t ** 2 * c0 ** 2)
d = sp.together((lhs - rhs).subs(E, s0 / c0))
num = sp.numer(d)
# reduce modulo c0^2+s0^2-1
print("(2.6):", sp.rem(sp.expand(num), c0 ** 2 + s0 ** 2 - 1, s0) == 0)

# (4) Cauchy type determinant: det[1, 1/(1+x_i y_a)] = +- prod(x_i-x_i') prod(y_a-y_b) y1 y2 y3 / prod(1+x_i y_a); exact rational samples (degree argument not needed: many points)
import random
random.seed(1)
ok = True; sign = set()
for _ in range(200):
    X = [R(random.randint(-50, 50), random.randint(1, 20)) for _ in range(4)]
    Y = [R(random.randint(-50, 50), random.randint(1, 20)) for _ in range(3)]
    if len(set(X)) < 4 or len(set(Y)) < 3 or 0 in Y or any(1 + a * b == 0 for a in X for b in Y): continue
    A = sp.Matrix(4, 4, lambda i, k: 1 if k == 0 else 1 / (1 + X[i] * Y[k - 1]))
    Q = R(1)
    for i in range(4):
        for j in range(i + 1, 4): Q *= X[i] - X[j]
    for a in range(3):
        for b in range(a + 1, 3): Q *= Y[a] - Y[b]
    Q *= Y[0] * Y[1] * Y[2]
    for a in X:
        for b in Y: Q /= 1 + a * b
    r = A.det() / Q; sign.add(r); ok &= r in (1, -1)
print("Cauchy type determinant, ratio:", sign, ok)
# full symbolic verification
X = sp.symbols('x1:5'); Y = sp.symbols('y1:4')
den = sp.Integer(1)
A = sp.Matrix(4, 4, lambda i, k: sp.prod([1 + X[i] * Y[b] for b in range(3)]) if k == 0 else sp.prod([1 + X[i] * Y[b] for b in range(3) if b != k - 1]))
Q = sp.Integer(1)
for i in range(4):
    for j in range(i + 1, 4): Q *= X[i] - X[j]
for a in range(3):
    for b in range(a + 1, 3): Q *= Y[a] - Y[b]
Q *= Y[0] * Y[1] * Y[2]
D = sp.expand(A.det(method='berkowitz'))
print("symbolic:", sp.expand(D - Q) == 0, sp.expand(D + Q) == 0)

# (5) numbers in Lemma 4(b)
import mpmath as mp
mp.mp.dps = 30
tau = 11 * mp.pi / 800
print("tau cot tau at 11 pi/800:", tau * mp.cot(tau), " 0.99*400/(11 pi):", 0.99 * 400 / (11 * mp.pi), " 1/(pi*0.9*39/40):", 1 / (mp.pi * 0.9 * 39 / 40))
print("8/(log 2)^2 =", 8 / mp.log(2) ** 2)
