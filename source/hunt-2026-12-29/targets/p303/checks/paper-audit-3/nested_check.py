"""Exact check of the picture in Section 4.2 of AUDIT-PAPER-3.md: involutions c = [[p,(1-p^2)/nu],[nu,-p]] (basis delta_0, f, <delta_0,f> = 1), T_kappa(a) = a + s <kappa,a> kappa.
Follow the words N s (se)^i e G ... : start from O_-, apply c' = T_kappa c alternately with kappa = v (letter s) and kappa = r (letter e) and print centre p/nu and radius 1/|nu|."""
from fractions import Fraction as Fr
from math import gcd


def br(a, b): return a[0] * b[1] - a[1] * b[0]          # <a,b> with <delta_0,f> = 1
def app(M, a): return (M[0][0] * a[0] + M[0][1] * a[1], M[1][0] * a[0] + M[1][1] * a[1])
def mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def prim(a):
    d = 1
    for x in a: d = d * x.denominator // gcd(d, x.denominator)
    b = [int(x * d) for x in a]; g = gcd(*b); return tuple(x // g for x in b)
def eig(c, e):
    """primitive vector with c x = e x"""
    for x in ((Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(1), Fr(1))):
        y = app(c, x); w = (x[0] + e * y[0], x[1] + e * y[1])
        if w != (0, 0): return prim(w)
def twist(k, s):
    a, b = k
    # a -> a + s <k,a> k ; matrix columns = images of (1,0), (0,1)
    c0 = br(k, (1, 0)); c1 = br(k, (0, 1))
    return [[1 + s * c0 * a, s * c1 * a], [s * c0 * b, 1 + s * c1 * b]]


for s in (1, -1):
    for start in ('s', 'e'):
        for p in (0, 1, 2, -1):
            for nu in (1, -1):
                c = [[Fr(p), Fr(1 - p * p, nu)], [Fr(nu), Fr(-p)]]      # |nu| = 1: type O
                r, v = eig(c, 1), eig(c, -1)
                # allowed first letter: q' = q(1 - s eps) etc.; O_- (eps = -s) goes on with s, O_+ (eps = s) with e
                # delta_0 = P r + Q v
                det = br(r, v); P = Fr(br((1, 0), v), det); Q = Fr(br(r, (1, 0)), det)
                eps = 1 if P * Q * br(v, r) > 0 else -1
                if (start == 's') != (eps == -s): continue
                out = []; letter = start; cc = c
                for step in range(6):
                    out.append((str(cc[0][0] / cc[1][0]), str(1 / abs(cc[1][0]))))
                    k = eig(cc, -1) if letter == 's' else eig(cc, 1)
                    cc = mul(twist(k, s), cc); letter = 'e' if letter == 's' else 's'
                centres = [Fr(o[0]) for o in out]
                assert all(centres[i + 1] - centres[i] == Fr(s, 2) for i in range(5)), out
                assert [o[1] for o in out] == ['1', '1/2'] * 3
print('centres move by s/2 at every letter, radii alternate 1, 1/2: checked for s = +-1, words sese.. and eses.., 8 starting involutions')
