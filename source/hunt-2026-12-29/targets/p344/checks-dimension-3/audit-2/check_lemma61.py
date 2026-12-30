"""Lemma 6.1: (a) symbolic check of the formula for (d_sigma - Laplace) Psi; (b) positivity of the quadratic form in (X, grad phi)
under the constraint X_mm = mu*sum_l(d_l phi_ml + phi_ml X_ml) (w=0), for random phi in [-2,2]^9; (c) direct numerical test of the
inequality for sums of exponentials."""
import numpy as np, sympy as sp

# ---------- (a) symbolic: one space variable is enough for the algebra (the formula is a sum over space directions)
t, y = sp.symbols('t y')
ap, eta = sp.symbols('ap eta')
v = [sp.Function(f'v{i}')(t, y) for i in range(3)]
h = [sp.Function(f'h{i}')(t, y) for i in range(3)]
V = v[0]**ap*v[1]**ap*v[2]**ap
phi = [h[i]/v[i] for i in range(3)]
Psi = V*(1 - eta*sum(f**2 for f in phi))
L = lambda f: sp.diff(f, t) - sp.diff(f, y, 2)
expr = L(Psi)
for f in v + h:
    expr = expr.subs(sp.diff(f, t), sp.diff(f, y, 2))
X = [sp.diff(sp.log(f), y) for f in v]
dphi = [sp.diff(f, y) for f in phi]
N = 1 - eta*sum(f**2 for f in phi)
Q = ap*sum(a**2 for a in X) - ap**2*sum(X)**2
claim = V*(N*Q + 2*eta*sum(d**2 for d in dphi) - 4*eta*sum(phi[i]*X[i]*dphi[i] for i in range(3))
           + 4*eta*ap*sum(X)*sum(phi[i]*dphi[i] for i in range(3)))
diff = sp.simplify((expr - claim)/V)
print('(a) exact formula for (d_sigma-Delta)Psi verified:', diff == 0)

# ---------- (b)
a = 0.5 - 2.0**-12
rng = np.random.default_rng(0)


def min_eig(phi, eta, mu):
    # variables: X[i,m] (9), D[i,l,m]=d_m phi_{il} (27)
    n = 36
    ix = lambda i, m: 3*i+m
    idd = lambda i, l, m: 9 + 9*i + 3*l + m
    M = np.zeros((n, n))
    N = 1 - eta*(phi**2).sum()
    for m in range(3):
        for i in range(3):
            M[ix(i, m), ix(i, m)] += N*a
            for j in range(3):
                M[ix(i, m), ix(j, m)] -= N*a*a
    for i in range(3):
        for l in range(3):
            for m in range(3):
                M[idd(i, l, m), idd(i, l, m)] += 2*eta
                c = -4*eta*phi[i, l]/2
                M[ix(i, m), idd(i, l, m)] += c; M[idd(i, l, m), ix(i, m)] += c
                for j in range(3):
                    c = 4*eta*a*phi[i, l]/2
                    M[ix(j, m), idd(i, l, m)] += c; M[idd(i, l, m), ix(j, m)] += c
    C = np.zeros((3, n))
    for m in range(3):
        C[m, ix(m, m)] += 1
        for l in range(3):
            C[m, idd(m, l, l)] -= mu
            C[m, ix(m, l)] -= mu*phi[m, l]
    # scale variables: X ~ 1, D ~ eta^{-1/2}
    S = np.diag([1.0]*9 + [eta**-0.5]*27)
    M = S@M@S; C = C@S
    u, s, vt = np.linalg.svd(C)
    Z = vt[3:].T
    return np.linalg.eigvalsh(Z.T@M@Z)[0]


for eta, mu in [(1e-2, 1e-2), (1e-3, 1e-3), (1e-5, 1e-5), (1e-6, 1e-6), (1e-6, 1e-7)]:
    m = min(min_eig(rng.uniform(-2, 2, (3, 3)) if k % 2 else rng.choice([-2., 2.], (3, 3)), eta, mu) for k in range(3000))
    print(f'(b) eta={eta:g} mu={mu:g}: min eigenvalue on the constraint space = {m:.3e}')
