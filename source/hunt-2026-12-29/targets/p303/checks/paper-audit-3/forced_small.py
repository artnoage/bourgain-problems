"""Search for a quaternionic unitary coin with small entries which is in G (exact test gcd(D, D') = 1); see forced_exact.py."""
from forced_exact import *
import itertools, sys

q = fmpq


def Q4(a, b, c, d, n):
    """unit quaternion (a + b i + c j + d k)/n as a block [[al, -conj be],[be, conj al]] with al = (a+bi)/n, be = (c+di)/n"""
    return quat(G(q(a, n), q(b, n)), G(q(c, n), q(d, n)))


def bm(A, B): return [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]
def sc(t, A): return [[G(t) * x for x in r] for r in A]


def build(u1, u2, u3, c, s):
    """diag(u1,u2) [[c, s],[-s, c]] diag(1,u3)"""
    A11 = sc(c, u1); A12 = sc(s, bm(u1, u3)); A21 = sc(-s, u2); A22 = sc(c, bm(u2, u3))
    return [A11[0] + A12[0], A11[1] + A12[1], A21[0] + A22[0], A21[1] + A22[1]]


def info(C):
    Id = mat([[int(i == j) for j in range(4)] for i in range(4)])
    Cs = [[C[j][i].conj() for j in range(4)] for i in range(4)]
    assert eq(mm(C, Cs), Id) and eq(mm(mm(V, conjm(C)), Vi), C)
    g2, g3, D = weier(FC(C))
    if D.zero(): return None
    k0, D1 = order_at(D, G(0))
    dD = G(D1.a.derivative(), D1.b.derivative())
    return k0, D1.deg(), gcd(D1, dD).deg()


units = [(1, 0, 0, 0, 1), (0, 1, 0, 0, 1), (0, 0, 1, 0, 1), (0, 0, 0, 1, 1)]
half = [(1, b, c, d, 2) for b in (1, -1) for c in (1, -1) for d in (1, -1)]
third = [(a, b, c, d, 3) for a in range(-2, 3) for b in range(-2, 3) for c in range(-2, 3) for d in range(-2, 3) if a * a + b * b + c * c + d * d == 9 and a >= 0]
found = 0
for (c, s) in ((q(3, 5), q(4, 5)), (q(4, 5), q(3, 5))):
    for a, b, d in itertools.product(half + third[:12], half + third[:12], units):
        C = build(Q4(*a), Q4(*b), Q4(*d), c, s)
        r = info(C)
        if r and r[0] == 4 and r[1] == 16 and r[2] == 0:
            print(a, b, d, c, s, r)
            for row in C: print('   ', [str(x.co(0)[0]) + ('+' if x.co(0)[1] >= 0 else '') + str(x.co(0)[1]) + 'i' for x in row])
            found += 1
            if found >= 6: sys.exit()
