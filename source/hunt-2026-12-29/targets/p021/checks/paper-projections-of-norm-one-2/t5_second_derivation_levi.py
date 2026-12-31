"""T5 (exact, sympy): the inequalities which are used in the second derivation of Lemma 4.3 (AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-2.md, Section 5.1).

Frame: n = y/|y| = e1, x = t e1 + R e2, y = s e1, s > 0, r^2 = R^2 + s^2 + t^2.   Put A = R^2, B = s^2, D = t^2 (all >= 0).
v11 = 2 s R^4 / r^6,  |v12|^2 = R^6 [ (R^2+5s^2+t^2)^2 + 16 s^2 t^2 ] / (4 r^12),
s v22 = -[...]/(4 r^6),  s v33 = -[...]/(4 r^4)          (from T1).
Claims:
 (1) 25 r^4 - (R^2+5s^2+t^2)^2 - 16 s^2 t^2  is a polynomial in A, B, D with coefficients >= 0;   so |v12|^2 <= (25/8) v11 / s * (R^2/r^2) <= 25 v11/(8 s)
 (2) 1/2 + s v22 >= 0:  numerator has coefficients >= 0
 (3) 1/2 + s v33 >= 0:  numerator has coefficients >= 0
Hence L(v + 28|y|; a) >= |y| R^4 |alpha|^2/|z|^6 + |a'|^2/(4|y|)   for y != 0.
"""
import pickle
import sympy as sp

A, B, D = sp.symbols('A B D', nonnegative=True)
t, R = sp.symbols('t R', real=True)
s = sp.symbols('s', positive=True)
L = pickle.load(open('t1_levi.pkl', 'rb'))
sub = {R**2: A, s**2: B, t**2: D}


def to_ABD(p):
    """even polynomial in R, s, t -> polynomial in A, B, D"""
    P = sp.Poly(sp.expand(p), R, s, t)
    out = 0
    for (i, j, k), c in P.terms():
        assert i % 2 == j % 2 == k % 2 == 0, (i, j, k)
        out += c*A**(i//2)*B**(j//2)*D**(k//2)
    return sp.expand(out)


r2 = R**2+s**2+t**2
# the pickled entries use their own symbols with the same names and assumptions
v11, v12, v22, v33 = (sp.simplify(L[k]) for k in ('v11', 'v12', 'v22', 'v33'))

p1 = to_ABD(25*r2**2-(R**2+5*s**2+t**2)**2-16*s**2*t**2)
q1 = to_ABD(sp.simplify(sp.expand(4*v12*sp.conjugate(v12)*r2**6/R**6))-((R**2+5*s**2+t**2)**2+16*s**2*t**2))
p2 = to_ABD(sp.simplify((sp.Rational(1, 2)+s*v22)*4*r2**3))
p3 = to_ABD(sp.simplify((sp.Rational(1, 2)+s*v33)*4*r2**2))
print('identity for |v12|^2, difference =', q1)
for name, p in (('(1)', p1), ('(2)', p2), ('(3)', p3)):
    cs = sp.Poly(p, A, B, D).coeffs()
    print(name, p, '| all coefficients >= 0:', all(c >= 0 for c in cs))
assert q1 == 0 and all(c >= 0 for p in (p1, p2, p3) for c in sp.Poly(p, A, B, D).coeffs())
assert sp.simplify(v11-2*s*R**4/r2**3) == 0

# direct check of the final inequality at random rational points: matrix of L(v+28|y|) - diag(s R^4/r^6, 1/(4s)) is >= 0
import random
random.seed(3)
v = {k: sp.lambdify((t, R, s), e, 'mpmath') for k, e in (('v11', v11), ('v12', v12), ('v22', v22), ('v33', v33))}
import mpmath as mp
mp.mp.dps = 40
worst = mp.inf
for _ in range(20000):
    T, Q, S = (mp.mpf(random.gauss(0, 1))*mp.mpf(10)**random.uniform(-3, 1) for _ in range(3))
    S = abs(S)+mp.mpf(10)**-8
    rr = T*T+Q*Q+S*S
    a11 = v['v11'](T, Q, S)-S*Q**4/rr**3
    a22 = v['v22'](T, Q, S)+7/S-1/(4*S)
    a33 = v['v33'](T, Q, S)+7/S-1/(4*S)
    det = a11*a22-abs(v['v12'](T, Q, S))**2
    scale = a11*a22+mp.mpf(10)**-60
    worst = min(worst, det/scale, a22*S, a33*S)
print('random points: min of det/(a11 a22), s a22, s a33 =', mp.nstr(worst, 8), '(>= 0 expected)')
