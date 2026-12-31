"""Exact (symbolic) checks of the algebra used in SECOND-PROOF.md of P322."""
import sympy as sp

E, l, a, b, c, d, t, th, z = sp.symbols('E lambda a b c d t theta z')
S = sp.Matrix([[0, 1], [1, 0]])


def A(v, e=E):
    return sp.Matrix([[e - l * v, -1], [1, 0]])


Ap, Am = A(1), A(-1)
ok = lambda M: sp.simplify(M) == sp.zeros(*M.shape)

print("S A S = A^-1            ", ok(S * Ap * S - Ap.inv()), ok(S * Am * S - Am.inv()))
print("(2.3) A+ A-^-1          ", ok(Ap * Am.inv() - sp.Matrix([[1, -2 * l], [0, 1]])))
print("A- A+^-1                ", ok(Am * Ap.inv() - sp.Matrix([[1, 2 * l], [0, 1]])))
g1 = Ap.inv() * Am * Ap.inv()
print("7.1(ii) g1              ", ok(g1 - sp.Matrix([[0, 1], [-1, E - 3 * l]])), " trace:", sp.simplify(g1.trace()))
print("7.1(ii) A- = A+ g1 A+   ", ok(Ap * g1 * Ap - Am))
g2 = Am.inv() * Ap * Am.inv()
print("7.1(ii) other case      ", ok(g2 - sp.Matrix([[0, 1], [-1, E + 3 * l]])), " trace:", sp.simplify(g2.trace()))

# 7.1 (iii): B U_t B^-1 for B in SL2 with first column (a, c)
B = sp.Matrix([[a, b], [c, (1 + b * c) / a]])
U = sp.Matrix([[1, t], [0, 1]])
B1 = sp.simplify(B * U * B.inv())
print("7.1(iii) B_{k+1}        ", ok(B1 - sp.Matrix([[1 - t * a * c, t * a**2], [-t * c**2, 1 + t * a * c]])))
a1 = 1 - t * a * c
print("7.1(iii) upper right    ", sp.simplify(t * (a1**2 - 1) - (-t**2 * a * c * (a1 + 1))) == 0)
n = sp.Matrix([[0, 1], [0, 0]])
print("U_t^-1 n = n            ", ok(U.inv() * n - n))

# Lemma 4: Moebius transformation has determinant one, F = cot(theta - theta1)
t1 = sp.symbols('theta1')
Mo = sp.Matrix([[sp.cos(t1), sp.sin(t1)], [-sp.sin(t1), sp.cos(t1)]])
print("Lemma 4 det             ", sp.simplify(Mo.det()) == 1)
print("Lemma 4 cot             ", sp.simplify(sp.expand_trig(
    (sp.cos(th) * sp.cos(t1) + sp.sin(th) * sp.sin(t1)) - sp.cos(th - t1))) == 0,
      sp.simplify(sp.expand_trig((-sp.cos(th) * sp.sin(t1) + sp.sin(th) * sp.cos(t1)) - sp.sin(th - t1))) == 0)

# A_v(E) = U_{E-E0} A_v(E0)  (used in the auditor's second derivation of Prop. 8)
E0 = sp.symbols('E0')
v = sp.symbols('v')
print("A(E) = U_{E-E0} A(E0)   ", ok(sp.Matrix([[1, E - E0], [0, 1]]) * A(v, E0) - A(v, E)))

# Green function, det formula, Wronskian identities for n = 5 with symbolic potential
N = 5
V = sp.symbols('V1:%d' % (N + 1))
H = sp.zeros(N, N)
for i in range(N):
    H[i, i] = l * V[i]
    if i + 1 < N:
        H[i, i + 1] = H[i + 1, i] = 1
u = [sp.Integer(0), sp.Integer(1)]
for j in range(1, N + 1):
    u.append(sp.expand((z - l * V[j - 1]) * u[j] - u[j - 1]))
w = [None] * (N + 2)
w[N + 1], w[N] = sp.Integer(0), sp.Integer(1)
for j in range(N, 0, -1):
    w[j - 1] = sp.expand((z - l * V[j - 1]) * w[j] - w[j + 1])
print("Lemma 2(i)              ", all(sp.expand(u[j + 1] - (z * sp.eye(j) - H[:j, :j]).det()) == 0 for j in range(1, N + 1)))
adj = (H - z * sp.eye(N)).adjugate()
dt = sp.expand((H - z * sp.eye(N)).det())
res = []
for j in range(1, N + 1):
    num = u[j] * w[j]
    den = sp.expand(u[j] * w[j + 1] - u[j + 1] * w[j])
    res.append(sp.expand(adj[j - 1, j - 1] * den - num * dt) == 0)
print("Green function formula  ", all(res))
res = []
for j in range(0, N + 1):
    W = sp.expand(u[j + 1] * sp.diff(u[j], z) - sp.diff(u[j + 1], z) * u[j])
    res.append(sp.expand(W + sum(u[i]**2 for i in range(1, j + 1))) == 0)
    Wr = sp.expand(w[j + 1] * sp.diff(w[j], z) - sp.diff(w[j + 1], z) * w[j])
    res.append(sp.expand(Wr - sum(w[i]**2 for i in range(j + 1, N + 1))) == 0)
print("Lemma 2(iii) both       ", all(res))
# (v) reflection
sub = {V[i]: V[N - 1 - i] for i in range(N)}
ur = [sp.expand(sp.sympify(x).subs(sub, simultaneous=True)) for x in u]
print("Lemma 2(v)              ", all(sp.expand(w[i] - ur[N + 1 - i]) == 0 for i in range(N + 2)))
