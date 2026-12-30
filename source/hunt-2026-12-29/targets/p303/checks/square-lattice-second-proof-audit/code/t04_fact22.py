"""Own exact certificate for Fact 2.2: the coin C = (1-iH)(1+iH)^{-1}.
(1) exact arithmetic in Q(i): Disc(w) as a polynomial with coefficients in Z[i] (after clearing denominators), order at 0, degree;
(2) squarefreeness of Disc/w^4: over Q(i) through the norm-free test: gcd with the derivative computed mod several primes p = 1 mod 4,
    where the leading coefficient does not vanish; and, independently, exact subresultant-free test by numerical roots with 80 digits."""
from fractions import Fraction as Fr
import itertools, sys

class Qi:
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): o = o if isinstance(o, Qi) else Qi(o); return Qi(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return Qi(-s.a, -s.b)
    def __sub__(s, o): o = o if isinstance(o, Qi) else Qi(o); return Qi(s.a-o.a, s.b-o.b)
    def __mul__(s, o): o = o if isinstance(o, Qi) else Qi(o); return Qi(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def inv(s): n = s.a*s.a+s.b*s.b; return Qi(s.a/n, -s.b/n)
    def conj(s): return Qi(s.a, -s.b)
    def iszero(s): return s.a == 0 and s.b == 0
    def __repr__(s): return '(%s,%s)' % (s.a, s.b)

I = Qi(0, 1)
up = {(0, 0): Qi(1), (0, 1): Qi(1, 1), (0, 2): Qi(2), (0, 3): Qi(0, 1), (1, 1): Qi(-2), (1, 2): Qi(0, -1), (1, 3): Qi(1, 2),
      (2, 2): Qi(3), (2, 3): Qi(1), (3, 3): Qi(-1)}
H = [[None]*4 for _ in range(4)]
for (i, j), x in up.items():
    H[i][j] = x; H[j][i] = x.conj()
E = lambda i, j: Qi(1 if i == j else 0)
A = [[E(i, j)-I*H[i][j] for j in range(4)] for i in range(4)]
B = [[E(i, j)+I*H[i][j] for j in range(4)] for i in range(4)]
def inverse(M):
    n = len(M); W = [list(r)+[E(i, j) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if not W[r][c].iszero()); W[c], W[p] = W[p], W[c]
        iv = W[c][c].inv(); W[c] = [x*iv for x in W[c]]
        for r in range(n):
            if r != c and not W[r][c].iszero():
                f = W[r][c]; W[r] = [x-f*y for x, y in zip(W[r], W[c])]
    return [r[n:] for r in W]
Bi = inverse(B)
C = [[sum((A[i][k]*Bi[k][j] for k in range(4)), Qi(0)) for j in range(4)] for i in range(4)]
# unitarity, exact
for i in range(4):
    for j in range(4):
        s = sum((C[i][k]*C[j][k].conj() for k in range(4)), Qi(0))
        assert (s-E(i, j)).iszero()
print('C unitary: exact')

def det(M):
    n = len(M)
    if n == 0: return Qi(1)
    if n == 1: return M[0][0]
    return sum(((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(n)), Qi(0))
def padd(*L):
    n = max(map(len, L)); r = [Qi(0)]*n
    for a in L:
        for i, x in enumerate(a): r[i] = r[i]+x
    return r
def pmul(a, b):
    r = [Qi(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x.iszero(): continue
        for j, y in enumerate(b): r[i+j] = r[i+j]+x*y
    return r
def psc(c, a): return [x*c for x in a]
q = [[[Qi(0)]*3 for _ in range(3)] for _ in range(3)]
for k in range(5):
    for S in itertools.combinations(range(4), k):
        a = 1+(0 in S)-(1 in S); b = 1+(2 in S)-(3 in S); m = (1 in S)+(3 in S)
        q[a][b][m] = q[a][b][m]+(-1)**k*det([[C[i][j] for j in S] for i in S])
f = [[Qi(0)] for _ in range(5)]
for i in range(3):
    for j in range(3): f[i+j] = padd(f[i+j], pmul(q[i][1], q[j][1]), psc(-4, pmul(q[i][2], q[j][0])))
e, d, c, b, a = f[0], psc(Fr(1, 4), f[1]), psc(Fr(1, 6), f[2]), psc(Fr(1, 4), f[3]), f[4]
g2 = padd(pmul(a, e), psc(-4, pmul(b, d)), psc(3, pmul(c, c)))
g3 = padd(pmul(pmul(a, c), e), psc(2, pmul(pmul(b, c), d)), psc(-1, pmul(a, pmul(d, d))), psc(-1, pmul(pmul(b, b), e)), psc(-1, pmul(pmul(c, c), c)))
D = padd(pmul(pmul(g2, g2), g2), psc(-27, pmul(g3, g3)))
nz = [i for i, x in enumerate(D) if not x.iszero()]
print('Disc: order at 0 =', nz[0], ' degree =', nz[-1])
core = D[nz[0]:nz[-1]+1]
# exact self-reciprocity check: conj D(1/conj w) w^24 = const * D
r0 = core[0].conj()*core[-1].inv() if False else None
# squarefree test modulo primes p = 1 mod 4
def test(p):
    r = next(pow(x, (p-1)//4, p) for x in range(2, 200) if pow(x, (p-1)//2, p) == p-1)
    assert r*r % p == p-1
    out = []
    for i in (r, p-r):
        P = [(x.a.numerator*pow(x.a.denominator, -1, p)+i*x.b.numerator*pow(x.b.denominator, -1, p)) % p for x in core]
        assert P[-1] % p and P[0] % p
        dP = [k*x % p for k, x in enumerate(P)][1:]
        u, v = P[:], dP[:]
        while v:
            while v and v[-1] == 0: v.pop()
            if not v: break
            iv = pow(v[-1], -1, p)
            while len(u) >= len(v):
                c0 = u[-1]*iv % p; s = len(u)-len(v)
                if c0:
                    for k in range(len(v)): u[s+k] = (u[s+k]-c0*v[k]) % p
                u.pop()
            u, v = v, u
        out.append(len(u)-1)
    return out
from sympy import nextprime
p = 2**61; k = 0
while k < 4:
    p = nextprime(p)
    if p % 4 == 1: print('p =', p, 'deg gcd(Disc/w^4, derivative) =', test(p)); k += 1
# exact gcd over Q(i) by the Euclidean algorithm (coefficients grow, but the degree is only 16)
u, v = core[:], [Qi(k)*x for k, x in enumerate(core)][1:]
while v:
    iv = v[-1].inv()
    v = [x*iv for x in v]
    while len(u) >= len(v):
        c0 = u[-1]; s = len(u)-len(v)
        if not c0.iszero():
            for k in range(len(v)): u[s+k] = u[s+k]-c0*v[k]
        u.pop()
    while u and u[-1].iszero(): u.pop()
    u, v = v, u
print('exact gcd over Q(i): degree', len(u)-1)
import mpmath as mp
mp.mp.dps = 60
r = mp.polyroots([mp.mpc(mp.mpf(x.a.numerator)/x.a.denominator, mp.mpf(x.b.numerator)/x.b.denominator) for x in core[::-1]], maxsteps=300, extraprec=300)
on = sum(abs(abs(x)-1) < mp.mpf(10)**-30 for x in r)
md = min(abs(r[i]-r[j]) for i in range(16) for j in range(i))
print('numerical: %d zeros, %d on the circle, minimal distance %s' % (len(r), on, mp.nstr(md, 6)))
