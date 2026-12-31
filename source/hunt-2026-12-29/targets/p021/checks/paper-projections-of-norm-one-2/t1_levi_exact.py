"""T1 (exact, sympy).  Levi form of v(z) = -|x^y|^2/(|y| |z|^2) and of |y|, |z| in an adapted frame.

By orthogonal invariance take n = y/|y| = e1 and x = t e1 + R e2, y = s e1 (s > 0).  Directions a = (a1, a2, a3): a1 = alpha,
a' = (a2, a3); e3 stands for all directions orthogonal to x and y (the form is a multiple of the identity there and has no
mixed terms with e1, e2 because of the reflection e3 -> -e3).
L(phi; a) = sum_{jk} phi_{j kbar} a_j conj(a_k).
"""
import sympy as sp

t, R, s = sp.symbols('t R s', real=True)
s = sp.symbols('s', positive=True)
X = sp.symbols('x1:4', real=True)
Y = sp.symbols('y1:4', real=True)

xx = sum(a*a for a in X)
yy = sum(a*a for a in Y)
xy = sum(a*b for a, b in zip(X, Y))
z2 = xx + yy
absy = sp.sqrt(yy)
absz = sp.sqrt(z2)
v = -(xx*yy - xy**2)/(absy*z2)

pt = {X[0]: t, X[1]: R, X[2]: 0, Y[0]: s, Y[1]: 0, Y[2]: 0}


def levi_matrix(phi):
    """matrix phi_{j kbar} = 1/4 (d_xj - i d_yj)(d_xk + i d_yk) phi at the point"""
    M = sp.zeros(3, 3)
    for j in range(3):
        for k in range(3):
            e = (sp.diff(phi, X[j], X[k]) + sp.diff(phi, Y[j], Y[k])
                 + sp.I*(sp.diff(phi, X[j], Y[k]) - sp.diff(phi, Y[j], X[k])))/4
            M[j, k] = sp.simplify(e.subs(pt))
    return M


r2 = t**2 + R**2 + s**2

Ly = levi_matrix(absy)
print('Levi matrix of |y|     :', Ly)
assert Ly == sp.diag(0, 1/(4*s), 1/(4*s))                                  # (ii)

Lz = levi_matrix(absz)
zv = sp.Matrix([t + sp.I*s, R, 0])
target = sp.eye(3)/(2*sp.sqrt(r2)) - (zv.conjugate()*zv.T)/(4*r2**sp.Rational(3, 2))
assert sp.simplify(Lz - target) == sp.zeros(3, 3)                          # (iii), exact formula
print('Levi matrix of |z| = I/(2|z|) - conj(z) z^T/(4|z|^3): exact')

Lv = levi_matrix(v)
print('Levi matrix of v:')
for j in range(3):
    for k in range(3):
        print('  v_%d%dbar =' % (j+1, k+1), sp.factor(Lv[j, k]))
assert sp.simplify(Lv[0, 0] - 2*s*R**4/r2**3) == 0                         # (iv)
print('(iv): v_11bar = 2|y| R^4/|z|^6: exact')
assert Lv[0, 2] == 0 and Lv[1, 2] == 0

# (v): |v_12bar| |z| and |v_22bar| |y|, |v_33bar| |y| are bounded.  On the unit sphere t = cos, ... -> exact upper bounds
m12 = sp.simplify(sp.expand((Lv[0, 1]*sp.conjugate(Lv[0, 1]))*r2))          # scale invariant (degree 0)
print('|v_12bar|^2 |z|^2 =', sp.factor(m12))
print('v_22bar |y| =', sp.factor(Lv[1, 1]*s))
print('v_33bar |y| =', sp.factor(Lv[2, 2]*s))
sp.pprint(sp.factor(m12))
import pickle
pickle.dump({'v11': Lv[0, 0], 'v12': Lv[0, 1], 'v22': Lv[1, 1], 'v33': Lv[2, 2]}, open('t1_levi.pkl', 'wb'))
