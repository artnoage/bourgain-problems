# Exact checks (integers, fractions) of the numbers in Sections 3.2, 4.7, 4.9, 4.10 of the paper.
from fractions import Fraction as Fr
from math import log2, floor, factorial, pi, log
import sympy as sp
def lam(j): return log2(j+1)
def r(j):
    e = 0
    while 4**(e+1) <= j+1: e += 1      # e = floor(log2(j+1)/2), exact
    return max(5, e)
J = 20000
s = [0]; be = []; L = []
for j in range(J):
    be.append(2**(r(j)+1)); L.append(2*be[-1]+1); s.append(s[-1]+L[-1])
tau = lambda a: -1 if bin(a).count('1') % 2 else 1
n = lambda i: 2*i+1
D = lambda j: [(n(s[j]+a), 2*tau(a)) for a in range(be[j])]
Y = lambda j: [(n(s[j]+be[j]+a), 2*tau(a)) for a in range(be[j])]
assert all(r(j) == 5 and be[j] == 64 and L[j] == 129 for j in range(4095)) and r(4095) == 6
for j in (0, 1, 7, 4094, 4095, 9000, 16383, 19000):
    for V in (D(j), Y(j)):
        assert all(sum(c*m**k for m, c in V) == 0 for k in range(r(j)+1)), (j)
        assert sum(c*m**(r(j)+1) for m, c in V) != 0
        assert sum(c*c for m, c in V) == 4*be[j]
assert all((j+1) <= be[j]**2 <= 64**2*(j+1) and 129*j <= s[j] and s[j]**2 <= 129**2*j**3 or j == 0 for j in range(J))
Y0 = [m for m, c in Y(0)]; Y1 = [m for m, c in Y(1)]
assert Y0 == list(range(129, 256, 2)) and Y1 == list(range(387, 514, 2))
N = lambda V: sum(m*m for m, c in V)
Q = 129**2*64
print("N(Y0), N(Y1), sum, 14.5 Q:", N(Y(0)), N(Y(1)), N(Y(0))+N(Y(1)), 14.5*Q)
assert N(Y(0)) == 2446656 and N(Y(1)) == 13047360 and 2*(N(Y(0))+N(Y(1))) >= 29*Q
assert all(N(D(j)) <= (2*j+1)**2*Q for j in range(0, 4095, 91))
x = sp.symbols('x'); j = sp.symbols('j', integer=True, nonnegative=True)
assert sp.nsimplify(sp.summation((2*j+1)**2*sp.Rational(1, 4)**j, (j, 0, sp.oo))) == sp.Rational(164, 27)
b = Fr(3, 22)*Fr(29, 2)-Fr(9, 44)*Fr(164, 27)
print("3/22*14.5 - 9/44*164/27 =", b, float(b), ">= 2/3:", b >= Fr(2, 3), " 160 pi^2*2/3 =", 160*pi**2*2/3)
# tail j >= 4095 of the sum over j: N(D_j) <= 1e7 (j+1)^{7/2}
print("log2 of the first tail term 4^{-4095} 1e7 4096^{3.5}:", -2*4095+log2(1e7)+3.5*12)
assert all(be[k]*(2*s[k+1])**2 <= 10**7*(k+1)**3.5 for k in range(J-1))
# exact bracket for the limit (weights c_j = 1 for j <= 4094)
S = sum(Fr(N(D(k)), 4**k) for k in range(60))
br = Fr(3, 22)*(N(Y(0))+N(Y(1)))-Fr(9, 44)*S
print("bracket (limit) =", float(br), "=", float(br/Q), "Q; change of J_2 / kappa^2 ->", -160*pi**2*float(br))
# Step 6, constants
print("0.7-0.405 =", 0.7-0.405, " 2/(0.145) =", 2/0.145, " 0.05/(0.005 pi) =", 0.05/(0.005*pi), " 0.15/(0.005 pi) =", 0.15/(0.005*pi))
# j_1: condition lambda/4 >= 1/2 + 2 log2 lambda, and 2 beta_j <= 0.4*64 j/lambda_j, 64 j/lambda_j >= 10
l = 12.0
while l/4 < 0.5+2*log2(l): l += 0.01
print("condition for j_1: lambda_j >= %.2f, j_1 about 2^%.1f" % (l, l))
for l in (12, 20, 30, 46.7, 60, 100, 200, 400):
    R = floor(l/2)+1
    lx = (R-1)*R/2+log2(factorial(R))+R*(log2(56*l/258)-l)
    print("  lambda=%5.1f log2 Xi <= %.1f, -lambda^2/8 = %.1f" % (l, lx, -l*l/8))
