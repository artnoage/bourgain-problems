"""Exact example for d=3p+1: in the third claim of Lemma 1.5(g) a lower bound for n(B1) is necessary.
V with a basis z,z',f_1..f_d: B(z,z')=1, z,z' isotropic, f_i orthonormal for -B, orthogonal to z,z'.
B1=R(z+nu z')+P1, E1=R(z-nu z')+P1', dim P1=p+1, dim P1'=p, B=Rz+P2+Rz', dim P2=p, P1,P1',P2 spanned by different f_i.
Then E1 is orthogonal to B1, B and B1 are Lorentzian, all kappa(b^b',b1^e1)=O(nu), but B(z',z-nu z')=1."""
from fractions import Fraction as Fr


def run(p, nu):
    d = 3 * p + 1
    n = d + 2
    e = lambda i: [Fr(int(i == j)) for j in range(n)]

    def B(x, y):
        return x[0] * y[1] + x[1] * y[0] - sum(a * b for a, b in zip(x[2:], y[2:]))
    z, zz = e(0), e(1)
    f = [e(i) for i in range(2, n)]
    P1, P1s, P2 = f[:p + 1], f[p + 1:2 * p + 1], f[2 * p + 1:3 * p + 1]
    b1 = [z[0:1] + [nu] + [Fr(0)] * d] + P1
    e1 = [z[0:1] + [-nu] + [Fr(0)] * d] + P1s
    BB = [z] + P2 + [zz]
    assert len(b1) == p + 2 and len(e1) == p + 1 and len(BB) == p + 2
    assert all(B(x, y) == 0 for x in b1 for y in e1)
    assert B(b1[0], b1[0]) == 2 * nu
    kap = max(abs(B(x, u) * B(y, w) - B(x, w) * B(y, u)) for x in BB for y in BB for u in b1 for w in e1)
    return d, kap, max(abs(B(x, w)) for x in BB for w in e1)


for p in (1, 2, 3):
    for nu in (Fr(1, 10), Fr(1, 1000), Fr(0)):
        d, k, m = run(p, nu)
        print("p=%d d=%d nu=%s: max|kappa| on L2B x (B1^E1) (basis vectors) = %s,  max|B| on B x E1 = %s,  B(b,b)=2nu for b=z+nu z' in B1" % (p, d, nu, k, m))
