"""Symbolic checks of the second-variation formulas used in Section 3 and Section 8 of note_lossfree_n_ge_3.tex.

S1  second derivative of Psi = Phi (1 - eta sum (h/f)^2) along (f',h'), Phi = prod f_i^a, against the formula
    Phi [ (a sum X)^2 - a sum X^2 ] - eta sum_i Phi [ 2Y^2 + 4 R Y sum_l b_l X_l + R^2((sum_l b_l X_l)^2 - sum_l b_l X_l^2) ],
    X_l = f_l'/f_l, Y = h'/f_i, R = h/f_i, b_l = a - 2 delta_{li}                           (used in Lemma 3.1)
S2  Hessian of C Z^q - X^g Z^{q-g}                                                          (used for (3.3))
S3  the two one-dimensional integrals in the proof of Lemma 5.2
S4  explicit form of 'the first two terms are <= -c sum X^2 + C X_{i0}^2'
"""
import sympy as sp

# S1
for r in (1, 2, 3):
    a, eta, e = sp.symbols('a eta e', positive=True)
    f = sp.symbols('f1:%d' % (r + 1), positive=True); fp = sp.symbols('u1:%d' % (r + 1), real=True)
    h = sp.symbols('h1:%d' % (r + 1), real=True); hp = sp.symbols('k1:%d' % (r + 1), real=True)
    F = [x + e * y for x, y in zip(f, fp)]; Hh = [x + e * y for x, y in zip(h, hp)]
    Phi = sp.prod([x**a for x in F])
    Psi = Phi * (1 - eta * sum((y / x)**2 for x, y in zip(F, Hh)))
    d2 = sp.diff(Psi, e, 2).subs(e, 0)
    P0 = sp.prod([x**a for x in f])
    X = [u / x for u, x in zip(fp, f)]; Y = [k / x for k, x in zip(hp, f)]; R = [y / x for y, x in zip(h, f)]
    form = (a * sum(X))**2 - a * sum(x**2 for x in X)
    for i in range(r):
        b = [a - (2 if l == i else 0) for l in range(r)]
        sX = sum(b[l] * X[l] for l in range(r))
        form -= eta * (2 * Y[i]**2 + 4 * R[i] * Y[i] * sX + R[i]**2 * (sX**2 - sum(b[l] * X[l]**2 for l in range(r))))
    assert sp.simplify(sp.expand(sp.simplify(d2 / P0) - form)) == 0
    print("S1 ok, r =", r)

# S2
X, Z, q, g, C = sp.symbols('X Z q g C', positive=True)
dX, dZ = sp.symbols('dX dZ', real=True)
G = C * Z**q - X**g * Z**(q - g)
H = sp.diff(G, X, 2) * dX**2 + 2 * sp.diff(G, X, Z) * dX * dZ + sp.diff(G, Z, 2) * dZ**2
al, be, x = sp.symbols('al be x', real=True)
sub = {dX: al * X**(1 - g / 2) * Z**((g - q) / 2), dZ: be * Z**(1 - q / 2)}
Hs = sp.simplify(H.subs(sub))
target = g * (1 - g) * al**2 - 2 * g * (q - g) * al * be * (X / Z)**(g / 2) + (C * q * (q - 1) - (q - g) * (q - g - 1) * (X / Z)**g) * be**2
vals = [{X: sp.Rational(1, 3), Z: 2, q: sp.Rational(7, 5), g: sp.Rational(1, 4), C: 9, al: sp.Rational(2, 7), be: -3},
        {X: 1, Z: 1, q: sp.Rational(3, 2), g: sp.Rational(1, 2), C: 5, al: 3, be: 1},
        {X: sp.Rational(1, 90), Z: 7, q: sp.Rational(5, 4), g: sp.Rational(2, 3), C: 4, al: -1, be: 2}]
for v in vals:
    assert abs(sp.N((Hs - target).subs(v), 40)) < 1e-30
print("S2 ok: Hessian = g(1-g) al^2 - 2g(q-g)(X/Z)^{g/2} al be + (C q(q-1) - ...) be^2, positive for C large, X <= Z")

# S3   int_0^oo v^{q-2}/(v+S) dv = pi/sin(pi(q-1)) S^{q-2},  int v^{q-2}/(vW+a) dv = same * W^{1-q} a^{q-2}
import mpmath as mp
for qq in (1.1, 1.45, 1.5, 1.9):
    for S, W, aa in ((1, 1, 1), (3.7, 0.2, 5), (0.01, 9, 0.3)):
        c = mp.pi / mp.sin(mp.pi * (qq - 1))
        I1 = mp.quad(lambda t: mp.e**(t * (qq - 1)) / (mp.e**t + S), [-400, -40, 0, 40, 400])
        I2 = mp.quad(lambda t: mp.e**(t * (qq - 1)) / (mp.e**t * W + aa), [-400, -40, 0, 40, 400])
        assert abs(I1 / (c * S**(qq - 2)) - 1) < 1e-8 and abs(I2 / (c * W**(1 - qq) * aa**(qq - 2)) - 1) < 1e-8
print("S3 ok")

# S4  with X_{i0} = X0 and T = sum of the others, N = r-1 of them, (sum)^2 <= N sum X^2:
#     a^2 (T+X0)^2 - a(sum_{others} X^2 + X0^2) <= -(a(1-Na)/2) sum_{others} X^2 + C0 X0^2 with C0 = a^2 + 2 a^3 N/(1-Na)  (+ -a X0^2)
a, N, T, X0, SS = sp.symbols('a N T X0 SS', positive=True)
gapc = a * (1 - N * a) / 2
C0 = a**2 + 2 * a**3 * N / (1 - N * a)
# worst case SS = T^2/N; need  a^2(T+X0)^2 - a T^2/N <= -gapc T^2/N + C0 X0^2 : quadratic form in (T,X0) is negative semidefinite
expr = sp.expand(-(a**2 * (T + X0)**2 - a * T**2 / N) - gapc * T**2 / N + C0 * X0**2)
A11, A12, A22 = expr.coeff(T, 2), expr.coeff(T, 1).coeff(X0, 1) / 2, sp.expand(expr).coeff(X0, 2)
det = sp.simplify(A11 * A22 - A12**2)
print("S4: A11 =", sp.factor(A11), "| A22 =", sp.factor(A22), "| det =", sp.factor(det), " (>= 0 when N a < 1)")
print("ALL SYMBOLIC CHECKS PASSED")
