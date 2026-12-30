"""Symbolic check: rectangles in E = {Phi(p-q) = u(p)+v(q)} give Wang's additive relation (Lemma 3.1 of 2612.09441),
and the functions Phi = log|kappa_i/kappa_j| of Proposition 9 are the functions F = log|beta'/(1-beta')| of his Lemma 3.2."""
import sympy as sp
p, p1, q, q1, y = sp.symbols("p p1 q q1 y", real=True)
u, v = sp.Function("u"), sp.Function("v")
X, Y, T = p1 - q, p1 - q1, p - p1
# Phi on E at the four corners
Phi = {(p, q): u(p) + v(q), (p1, q): u(p1) + v(q), (p, q1): u(p) + v(q1), (p1, q1): u(p1) + v(q1)}
assert sp.simplify((X + T) - (p - q)) == 0 and sp.simplify((Y + T) - (p - q1)) == 0
lhs = Phi[(p, q)] - Phi[(p1, q)]          # Phi(X+T) - Phi(X)
rhs = Phi[(p, q1)] - Phi[(p1, q1)]        # Phi(Y+T) - Phi(Y)
assert sp.simplify(lhs - rhs) == 0
M = sp.Matrix([X, Y, T, p]).jacobian([p, p1, q, q1])
print("relation ok; det of (p,p',q,q') -> (x,y,t,p) =", M.det())
al = sp.Function("alpha")(y); ap = al.diff(y)
# first choice in Wang: beta = alpha, variable y.  second: beta(t) = -alpha(y(t)), t = y - alpha(y)
F1 = ap / (1 - ap)
b2 = -ap / (1 - ap)                         # beta'(t)
F2 = sp.simplify(b2 / (1 - b2))
k2, k3, k1 = -ap, ap - 1, sp.Integer(1)
print("F1 - kappa_2/kappa_3 =", sp.simplify(F1 - k2 / k3), "   F2 - kappa_2/kappa_1 =", sp.simplify(F2 - k2 / k1))
