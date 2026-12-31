"""Independent PROOF (exact arithmetic + interpolation) of the formula in Proposition 26.1(i).

c(g) := coefficient of the monomial of 26.1(i) in (1/3){{H_4,chi},chi}+(1/6){{h_0,chi},chi}, lambda = 1, is a sum of terms
const/(L*L'), where L, L' are linear forms Omega = S11 g11 + 2 S12 g12 + S22 g22 of the non-trivial quadruples which occur.
Let L_1,...,L_r be the different forms (up to factors) which occur, together with the factors g11, g12, g22, g11 +- 2 g12,
g12 +- 2 g22 of the denominator of the formula.  Then (c - formula)*prod L_i^2 is a homogeneous polynomial of degree 2r-2
in g11,g12,g22.  Every term of c is const/(L L') with L, L' in the list; for L = L' the factor L^2 is needed, so prod L_i^2
is a common denominator of c; it is also one of the formula (each factor occurs there at most squared).
A polynomial in (g11,g12) (g22 = 1) of degree <= 2r-2 which vanishes on a product set A x B with |A|,|B| >= 2r-1 is 0."""
from fractions import Fraction as F
from math import gcd
import sys, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import p5_order8 as o8
t0 = time.time()
n = ((0, 0), (0, 2), (1, 1), (1, 1)); m = ((0, 1), (0, 1), (1, 0), (1, 2))
forms = set()
def norm(S):
    g = gcd(gcd(S[0], S[1]), S[2]); S = tuple(x // g for x in S)
    return S if next(x for x in S if x) > 0 else tuple(-x for x in S)
def coefficient(g11, g12, g22, record=False):
    lam = F(1); G = ((g11, g12), (g12, g22)); CQ = o8.CQ
    def S(a, b):
        f = lambda t: [sum(x[i] * x[j] for x in t) for i, j in ((0, 0), (0, 1), (1, 1))]
        u, v = f(a), f(b); return (u[0] - v[0], 2 * (u[1] - v[1]), u[2] - v[2])
    def chi(a, b):
        if a == b: return CQ()
        s = S(a, b); assert any(s), (a, b)
        if record: forms.add(norm(s))
        return CQ(0, lam / 2 / (s[0] * g11 + s[1] * g12 + s[2] * g22))
    H4 = o8.Poly(2, lambda a, b: CQ(lam / 2)); h0 = o8.Poly(2, lambda a, b: CQ(lam / 2) if a == b else CQ()); X = o8.Poly(2, chi)
    br = o8.bracket; A = br(br(H4, X), X); B = br(br(h0, X), X)
    c = (A(n, m) * F(1, 3) + B(n, m) * F(1, 6)) * (o8.orders(n) * o8.orders(m)); assert c.b == 0
    return c.a
def formula(g11, g12, g22):
    D = g11 * g22 - g12**2
    return 8 * D**2 * (g11 * g22 + g12**2) / (g11 * g12**2 * g22 * (g11**2 - 4 * g12**2) * (g12**2 - 4 * g22**2))
coefficient(F(101, 7), F(13, 5), F(1), record=True)
forms |= {(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, 0), (1, -2, 0), (0, 1, 2), (0, 1, -2)}
r = len(forms); deg = 2 * r - 2
print("different linear forms:", r, sorted(forms), " degree of the numerator <=", deg)
val = lambda L, a, b: L[0] * a + L[1] * b + L[2]
# grid A x B on which no form vanishes: a = 1000 + i + 1/3 (large), b = 5 + j + 1/7
A = [F(1000) + i + F(1, 3) for i in range(deg + 1)]; B = [F(5) + j + F(1, 7) for j in range(deg + 1)]
assert all(val(L, a, b) != 0 for L in forms for a in A for b in B)
bad = 0
for a in A:
    for b in B:
        if coefficient(a, b, F(1)) != formula(a, b, F(1)): bad += 1
print(f"grid {len(A)} x {len(B)}: number of points where the coefficient differs from the formula: {bad}   [{time.time()-t0:.1f} s]")
