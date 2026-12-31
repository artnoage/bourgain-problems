"""Question (h) in Section 3 of AUDIT-PAPER-3.md: an exact example of a coin in G for which every eigenvalue of R has even multiplicity.

C = (1 - A)(1 + A)^{-1} with A anti-Hermitian, entries in Q(i), V conj(A) V^{-1} = A, where V e_E = e_W, V e_W = -e_E, V e_N = e_S, V e_S = -e_N.
Exact checks over Q(i):
 1. C is unitary and V conj(C) V^{-1} = C.  (Then J = (n -> -n) V K commutes with the walk and with P, J^2 = -1, so R commutes with VK and
    every eigenvalue of R has even multiplicity.)
 2. Disc_C(w) = w^4 D(w), deg D = 16, gcd(D, D') = 1.  (Then every singular fibre over C^* has exactly one singular point, a node, at which the
    surface is smooth; so all critical points are non-degenerate, and their levels are different, that is, C is in G.)
 3. (M1), (M2), (M4)."""
from type4_exact import *

q = fmpq
V = mat([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])
Vi = mat([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])


def quat(al, be):
    """2x2 block [[al, -conj be], [be, conj al]]"""
    return [[al, -be.conj()], [be, al.conj()]]


def block(p1, q1, p2, q2, al, be):
    A11 = quat(G(0, p1), G(*q1)); A22 = quat(G(0, p2), G(*q2)); A12 = quat(G(*al), G(*be))
    A21 = [[-A12[j][i].conj() for j in range(2)] for i in range(2)]
    return [A11[0] + A12[0], A11[1] + A12[1], A21[0] + A22[0], A21[1] + A22[1]]


def conjm(A): return [[x.conj() for x in r] for r in A]
def eq(A, B): return all((A[i][j] - B[i][j]).zero() for i in range(len(A)) for j in range(len(A[0])))


def test(name, *par):
    A = block(*par)
    assert eq(A, [[-A[j][i].conj() for j in range(4)] for i in range(4)]), 'A not anti-Hermitian'
    Id = mat([[int(i == j) for j in range(4)] for i in range(4)])
    C = mm([[Id[i][j] - A[i][j] for j in range(4)] for i in range(4)], minv([[Id[i][j] + A[i][j] for j in range(4)] for i in range(4)]))
    Cs = [[C[j][i].conj() for j in range(4)] for i in range(4)]
    assert eq(mm(C, Cs), Id), 'not unitary'
    assert eq(mm(mm(V, conjm(C)), Vi), C), 'not quaternionic'
    print(name, ': C unitary: True, V conj(C) V^-1 = C: True, det C =', det(C).co(0))
    F = FC(C)
    g2, g3, D = weier(F)
    k0, D1 = order_at(D, G(0))
    dD = G(D1.a.derivative(), D1.b.derivative())
    print('   order of Disc at 0: %d, remaining degree %d, deg gcd(D, D\') = %d' % (k0, D1.deg(), gcd(D1, dD).deg()))
    mI = lambda I, J: det([[C[i][j] for j in J] for i in I])
    M1 = all(not mI(I, I).zero() for I in ((0, 2), (0, 3), (1, 2), (1, 3)))
    M2 = all(not C[i][j].zero() and not C[j][i].zero() for i in (0, 1) for j in (2, 3)) and \
        all(not mI(I, J).zero() for I, J in (((0, 2), (1, 2)), ((1, 2), (0, 2)), ((0, 2), (0, 3)), ((0, 3), (0, 2))))
    M4 = any(not C[i][j].zero() for i, j in ((0, 0), (0, 1), (1, 0), (1, 1), (2, 2), (2, 3), (3, 2), (3, 3)))
    print('   (M1):', M1, ' (M2):', M2, ' (M4):', M4)
    return C


def floats(C):
    import numpy as np
    f = lambda t: int(t.p) / int(t.q)
    return np.array([[complex(f(x.co(0)[0]), f(x.co(0)[1])) for x in r] for r in C])


if __name__ == '__main__':
    exs = [('coin 1', q(1, 2), (q(1, 3), q(-1, 4)), q(-2, 3), (q(1, 5), q(1, 2)), (q(3, 4), q(1, 3)), (q(-1, 2), q(2, 5))),
           ('coin 2', q(1, 3), (q(2, 3), q(1, 2)), q(3, 4), (q(-1, 3), q(1, 4)), (q(1, 2), q(-3, 5)), (q(1, 4), q(1, 3)))]
    Cs = [test(*e) for e in exs]
    # numerical illustration: word and eigenvalues of R at radius 0.97
    import numpy as np
    from walk import *
    for n, C in enumerate(Cs):
        Cn = floats(C)
        np.save('forced_exact_%d.npy' % (n + 1), Cn)
        print('coin', n + 1, 'max |C C^* - 1| (floating point) = %.1e' % abs(Cn @ Cn.conj().T - np.eye(4)).max())
