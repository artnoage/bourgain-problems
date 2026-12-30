"""Exact (symbolic) checks of the matrix identities used in RESULT.md."""
import sympy as sp

c, v, k, lam, E, w = sp.symbols('c v kappa lambda E w')
I2 = sp.eye(2)

def A(E, v):
    return sp.Matrix([[E - v, -1], [1, 0]])

# 1. conjugation g = kappa^{-1/2} [[1,-c],[0,kappa]], E = 2c
g0 = sp.Matrix([[1, -c], [0, k]])
g0inv = sp.Matrix([[k, c], [0, 1]]) / k          # inverse of g0 (det g0 = kappa)
assert sp.simplify(g0 * g0inv - I2) == sp.zeros(2)
At = sp.simplify(g0 * A(2 * c, v) * g0inv)
target = sp.Matrix([[c - v, (c**2 - 1 - v * c) / k], [k, c]])
assert sp.simplify(At - target) == sp.zeros(2)
assert sp.simplify(target.det() - 1) == 0

# 2. elliptic case: kappa = sin(t), c = cos(t):  g A g^{-1} = R_t - v [[1, c/kappa],[0,0]]
t = sp.symbols('t')
R = sp.Matrix([[sp.cos(t), -sp.sin(t)], [sp.sin(t), sp.cos(t)]])
Ael = At.subs({c: sp.cos(t), k: sp.sin(t)})
assert sp.simplify(Ael - R + v * sp.Matrix([[1, sp.cos(t) / sp.sin(t)], [0, 0]])) == sp.zeros(2)

# 3. the two unipotents
Ap, Am = A(E, lam), A(E, -lam)          # A_+ has v = +1, A_- has v = -1
u = sp.simplify(Am * Ap.inv())
vv = sp.simplify(Am.inv() * Ap)
assert u == sp.Matrix([[1, 2 * lam], [0, 1]])
assert vv == sp.Matrix([[1, 0], [2 * lam, 1]])

# 4. symmetry E -> -E
D = sp.diag(1, -1)
assert sp.simplify(D * A(-E, -w) * D + A(E, w)) == sp.zeros(2)

# 5. inverse and transpose
S = sp.Matrix([[0, 1], [1, 0]])
assert sp.simplify(A(E, w).inv() - S * A(E, w) * S) == sp.zeros(2)
assert sp.simplify(A(E, w).T - D * A(E, w) * D) == sp.zeros(2)

# 6. vector fields xi_M and Y - X = J
th = sp.symbols('theta')
e = sp.Matrix([sp.cos(th), sp.sin(th)])
ep = sp.Matrix([-sp.sin(th), sp.cos(th)])
X = sp.Matrix([[0, 1], [0, 0]]); Y = sp.Matrix([[0, 0], [1, 0]]); H = sp.diag(1, -1)
xi = lambda M: sp.simplify((M * e).dot(ep))
assert sp.simplify(xi(Y) - xi(X) - 1) == 0
assert X * Y - Y * X == H and H * X - X * H == 2 * X and Y * H - H * Y == 2 * Y
p, q, r = sp.symbols('p q r')
M = sp.Matrix([[p, q], [r, -p]])
assert sp.simplify(sp.diff((M * e).dot(ep), th) + 2 * (M * e).dot(e)) == 0

print("all identities verified")
