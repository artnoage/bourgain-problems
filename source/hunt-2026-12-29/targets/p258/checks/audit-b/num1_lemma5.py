"""Lemma 5: exact check of int psi_E(a)^2/R_E(b)^2 dE = pi with exact residues (sympy) and with high precision,
and of the entry/sign in Cramer's rule.  Then the measure in (2.2) for several pairs (a,b)."""
import sympy as sp, mpmath as mp, random
from fractions import Fraction

E = sp.symbols('E')

def psis(V, b):
    p = [sp.Integer(0), sp.Integer(1)]
    for n in range(1, b+1):
        p.append(sp.expand((E - V[n])*p[n] - p[n-1]))
    return p  # p[n]=psi(n), n=0..b+1

def check_cramer(V, b):
    p = psis(V, b)
    H = sp.zeros(b, b)
    for i in range(b):
        H[i, i] = V[i+1]
        if i+1 < b:
            H[i, i+1] = 1; H[i+1, i] = 1
    M = E*sp.eye(b) - H
    M[b-1, b-1] += sp.I
    det = sp.expand(M.det())
    assert sp.expand(det - (p[b+1] + sp.I*p[b])) == 0
    X = M.adjugate()
    for a in range(1, b+1):
        assert sp.expand(X[a-1, b-1] - p[a]) == 0, (a, b)
    return True

random.seed(1)
for trial in range(4):
    b = 4
    V = [None] + [sp.Rational(random.randint(-5, 5), random.randint(1, 3)) for _ in range(b)]
    print('Cramer X_ab = +psi(a)/(psi(b+1)+i psi(b)), exact, b=4:', check_cramer(V, b))

mp.mp.dps = 40
def integral(V, a, b):
    """int psi_a^2/(psi_b^2+psi_{b+1}^2) dE via residues in the upper half plane (roots of psi_{b+1}-i psi_b)"""
    p = psis(V, b)
    q = sp.Poly(p[b+1] - sp.I*p[b], E)      # = conj-type factor: roots in the upper half plane
    co = [mp.mpmathify(complex(0)) + mp.mpc(sp.re(c), sp.im(c)) for c in q.all_coeffs()]
    roots = mp.polyroots(co, maxsteps=500, extraprec=400)
    pa = sp.lambdify(E, p[a], 'mpmath'); pb = sp.lambdify(E, p[b], 'mpmath'); pb1 = sp.lambdify(E, p[b+1], 'mpmath')
    D = sp.Poly(sp.expand(p[b]**2 + p[b+1]**2), E); dD = sp.lambdify(E, D.as_expr().diff(E), 'mpmath')
    s = mp.mpf(0)
    for r in roots:
        assert mp.im(r) > 0
        s += pa(r)**2/dD(r)
    return 2j*mp.pi*s

for trial in range(3):
    b = random.randint(3, 8)
    V = [None] + [sp.Integer(random.choice([-2, -1, 0, 0, 1, 2])) for _ in range(b)]
    for a in range(1, b+1):
        val = integral(V, a, b)
        print('b=%d a=%d  integral/pi = %s' % (b, a, mp.nstr(val/mp.pi, 20)))
