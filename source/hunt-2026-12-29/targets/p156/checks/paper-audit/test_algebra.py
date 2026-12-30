import sympy as sp, itertools, math, random
from fractions import Fraction
from sympy import binomial as B
# --- Section 9 combinatorics
d1, dP, n = sp.symbols('d1 dP n', positive=True, integer=True)
for D in range(1, 9):
    al = [a for a in itertools.product(range(D+1), repeat=3) if sum(a) <= D]
    assert len(al) == B(D+3, 3)
    assert sum(a[0]+a[1]+2*a[2] for a in al) == 4*B(D+3, 4)
print("sum |alpha|_* = 4 binom(d1+3,4): OK")
def w2(n1):
    s = 0; i = 0; left = n1
    while left > 0:
        t = min(i+1, left); s += t*i; left -= t; i += 1
    return s
mn = 10
for D in list(range(100, 400))+[1000, 5000]:
    n1 = int(B(D+3, 3)); r = w2(n1)/D**4.5; mn = min(mn, r)
    assert r >= 0.06 and 4*int(B(D+3, 4)) <= 0.19*D**4
    db = int((math.isqrt(8*n1+1)-1)//2)
    assert db*(db+1)//2 <= n1 < (db+1)*(db+2)//2 and db >= D**1.5/3**.5-2 and w2(n1) >= (db-1)*db*(db+1)/3
print("w_2(n_1) >= 0.06 d1^{9/2} for d1>=100: OK, min ratio %.4f" % mn)
# quotient dimension
d, M, dh = sp.symbols('d M dh', positive=True)
d3 = d*(3*M+1); d4 = d3*(3*M+1)
q = sp.expand((d4+2)*(d4+1)/2-(d4-dh+2)*(d4-dh+1)/2 - dh*(2*d4+3-dh)/2)
print("quotient dimension identity:", sp.simplify(q) == 0, "; d(d4+1)-(d3^2+d) =", sp.simplify(d*(d4+1)-(d3**2+d)))
# --- Lemma 9.1 : recursion for the numerators U_r
t, w = sp.symbols('t w')
P0 = w**3+t*w**2-2*t**2*w+t**3-3*t+1
Pt, Pw = sp.diff(P0, t), sp.diff(P0, w)
U = -Pt; expr = -Pt/Pw
for r in range(1, 5):
    assert sp.simplify(expr-U/Pw**(2*r-1)) == 0
    assert sp.Poly(U, t, w).total_degree() <= (2*r-1)*3
    expr = sp.together(sp.diff(expr, t)+sp.diff(expr, w)*(-Pt/Pw))
    U = sp.expand(Pw*(Pw*sp.diff(U, t)-Pt*sp.diff(U, w))-(2*r-1)*U*(Pw*sp.diff(Pw, t)-Pt*sp.diff(Pw, w)))
print("recursion for U_r (r<=4) and degree bound (2r-1)D: OK")
# --- Moebius matrix of Proposition G
w1, w2_, w3, W, a1, a2, a3 = sp.symbols('w1 w2 w3 W a1 a2 a3')
Mm = lambda a, b, c: sp.Matrix([[b-c, -a*(b-c)], [b-a, -c*(b-a)]])
def act(Mx, z): return sp.simplify((Mx[0, 0]*z+Mx[0, 1])/(Mx[1, 0]*z+Mx[1, 1]))
A = Mm(w1, w2_, w3)
print("0,1:", act(A, w1), act(A, w2_), " denominator at w3:", sp.simplify(A[1, 0]*w3+A[1, 1]), " det:", sp.factor(A.det()))
L = Mm(a1, a2, a3).adjugate()*A
print("maps w_i->a_i:", [sp.simplify(act(L, x)-y) for x, y in ((w1, a1), (w2_, a2), (w3, a3))], " at a=w:", sp.simplify(Mm(w1, w2_, w3).adjugate()*A-A.det()*sp.eye(2)))
# --- Section 11 examples
x, Y, om, xs = sp.symbols('x Y omega x_s', real=True)
v = sp.sin(2*sp.pi*x)+sp.sin(4*sp.pi*x)/(2*sp.cos(sp.pi*om))
xst = (1-om)/2
print("v(x_*) =", sp.simplify(sp.expand_trig(v.subs(x, xst))))
fp = v.subs(x, xst+Y)-v.subs(x, xst); fm = v.subs(x, xst+om-Y)-v.subs(x, xst)
for (o, yy) in ((0.3141, 0.17), (0.0721, 0.61), (0.4443, 0.93)):
    print("  f_+ + f_- =", sp.N((fp+fm).subs({om: o, Y: yy}), 12))
s = sp.symbols('s')
v2 = 2*s/(2+s)
print("R(0,Y) =", sp.simplify(1/v2+1/v2.subs(s, -s)), " max,min:", v2.subs(s, 1), v2.subs(s, -1), " mean of max,min", sp.Rational(1, 2)*(v2.subs(s, 1)+v2.subs(s, -1)))
import mpmath as mp
print("int v =", mp.quad(lambda x: 2*mp.sin(2*mp.pi*x)/(2+mp.sin(2*mp.pi*x)), [0, .25, .5, .75, 1]), " 2-4/sqrt3 =", 2-4/mp.sqrt(3))
# formula sum p_j k_j^2
for _ in range(1000):
    k = sorted(random.sample(range(0, 300), 3)); p = (k[1]-k[2], k[2]-k[0], k[0]-k[1]); p0 = Fraction((k[1]-k[0])*(k[2]-k[1])*(k[2]-k[0]), 2)
    assert sum(p) == 0 and sum(a*b for a, b in zip(p, k)) == 0 and sum(a*b*b for a, b in zip(p, k)) == -2*p0 and p0.denominator == 1 and p0 >= 1
print("second difference identity of Lemma 5.2: OK")
