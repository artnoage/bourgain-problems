"""PART OF THE PROOF (Lemma 12.1(b) of the paper, Lemma 10.3(b) of the note SQUARE-LATTICE.md: d(pi) is not identically 0). Exact calculation modulo a prime; needs only Python.

Normal form ((6.2) in the paper, (3.1) in the note) with Re T_2 = 0: T = [[0, i tau, x1+i y1], [-i tau, 0, x2+i y2], [x1-i y1, x2-i y2, T00]],
C = phi phi^* + (T+i)(T-i)^{-1}, phi = (a,a,b,b)/sqrt2, a^2+b^2 = 1.  All entries of C lie in Q(i) for rational data.
q(X,Y,w) = XY p_C with x = zX, y = zY, w = z^2; quartic(X) = disc_Y q; Disc(w) = 4 g2^3 - g3^2-type discriminant of the quartic.
We reduce modulo a prime P = 1 mod 4 (sqrt(-1) in F_P).  If Disc/(w^4 (w-1)^4) has degree 12 and is squarefree
modulo P, prime to w (w-1), the same holds over Q(i), hence for all parameters outside a proper algebraic subset.
"""
import sys
from fractions import Fraction as Fr

P = 1000033 if len(sys.argv) < 2 else int(sys.argv[1])
while True:                                   # next prime = 1 mod 4
    if P % 4 == 1 and all(P % q for q in range(2, int(P**.5)+1)): break
    P += 1
g = next(pow(t, (P-1)//4, P) for t in range(2, 100) if pow(t, (P-1)//2, P) == P-1)
assert g*g % P == P-1
inv = lambda u: pow(u % P, P-2, P)
fr = lambda f: Fr(f).numerator*inv(Fr(f).denominator) % P

# ---- parameters (rational)
a, b = Fr(3, 5), Fr(4, 5)
tau, x1, x2, y1, y2, T00 = Fr(1, 2), Fr(1, 3), Fr(-2, 5), Fr(3, 4), Fr(5, 7), Fr(-1, 6)

def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) % P for j in range(len(B[0]))] for i in range(len(A))]
def minv(A):
    n = len(A); M = [list(r)+[int(i == j) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] % P); M[c], M[p] = M[p], M[c]
        f = inv(M[c][c]); M[c] = [v*f % P for v in M[c]]
        for r in range(n):
            if r != c and M[r][c]: f = M[r][c]; M[r] = [(u-f*v) % P for u, v in zip(M[r], M[c])]
    return [r[n:] for r in M]
c = lambda re, im: (fr(re)+g*fr(im)) % P
T = [[0, c(0, tau), c(x1, y1)], [c(0, -tau), 0, c(x2, y2)], [c(x1, -y1), c(x2, -y2), fr(T00)]]
I3 = [[int(i == j) for j in range(3)] for i in range(3)]
Tp = [[(T[i][j]+g*I3[i][j]) % P for j in range(3)] for i in range(3)]
Tm = [[(T[i][j]-g*I3[i][j]) % P for j in range(3)] for i in range(3)]
V = mm(Tp, minv(Tm))
# columns e1, e2, e0, phi times sqrt2; products of two of them get the factor 1/2
ba = [[1, 0, fr(b), fr(a)], [P-1, 0, fr(b), fr(a)], [0, 1, fr(-a), fr(b)], [0, P-1, fr(-a), fr(b)]]
K = [[V[i][j] if i < 3 and j < 3 else int(i == j) for j in range(4)] for i in range(4)]
h = inv(2)
C = [[h*v % P for v in r] for r in mm(mm(ba, K), [list(r) for r in zip(*ba)])]

# ---- polynomials in w over F_P (lists, low degree first)
def tr(p):
    while p and p[-1] % P == 0: p = p[:-1]
    return [v % P for v in p]
def ad(p, q, s=1):
    n = max(len(p), len(q)); return tr([((p[i] if i < len(p) else 0)+s*(q[i] if i < len(q) else 0)) % P for i in range(n)])
def mu(p, q):
    if not p or not q: return []
    r = [0]*(len(p)+len(q)-1)
    for i, u in enumerate(p):
        for j, v in enumerate(q): r[i+j] = (r[i+j]+u*v) % P
    return tr(r)
def dm(p, q):
    p = list(p); q = tr(q); f = inv(q[-1]); Q = [0]*max(0, len(p)-len(q)+1)
    for i in range(len(p)-len(q), -1, -1):
        t = p[i+len(q)-1]*f % P; Q[i] = t
        for j, v in enumerate(q): p[i+j] = (p[i+j]-t*v) % P
    return tr(Q), tr(p)
def gcd(p, q):
    while q: p, q = q, dm(p, q)[1]
    return p
sc = lambda k, p: tr([k*v % P for v in p])

def det(A):
    n = len(A)
    if n == 0: return 1
    if n == 1: return A[0][0] % P
    return sum((-1)**j*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]]) for j in range(n)) % P
# d = (wX, 1/X, wY, 1/Y); q = XY p_C = sum q[i][j](w) X^i Y^j
q = [[[] for _ in range(3)] for _ in range(3)]
for S in range(16):
    s = [i for i in range(4) if S >> i & 1]; m = det([[C[i][j] for j in s] for i in s])*(-1)**len(s)
    i = 1+(0 in s)-(1 in s); j = 1+(2 in s)-(3 in s); k = (0 in s)+(2 in s)
    q[i][j] = ad(q[i][j], [0]*k+[m % P])
# disc_Y: B^2 - 4AC with A, B, C quadratic in X
def px(j): return [q[i][j] for i in range(3)]
def mx(u, v):
    r = [[] for _ in range(5)]
    for i in range(3):
        for j in range(3): r[i+j] = ad(r[i+j], mu(u[i], v[j]))
    return r
BB, AC = mx(px(1), px(1)), mx(px(2), px(0))
Q = [ad(BB[i], sc(4, AC[i]), -1) for i in range(5)]     # quartic e + d X + c X^2 + b X^3 + a X^4
e, d, cc, bb, aa = Q
Ii = ad(ad(sc(12, mu(aa, e)), sc(3, mu(bb, d)), -1), mu(cc, cc))
Jj = ad(ad(ad(ad(sc(72, mu(mu(aa, cc), e)), sc(9, mu(mu(bb, cc), d))), sc(27, mu(mu(aa, d), d)), -1), sc(27, mu(mu(e, bb), bb)), -1), sc(2, mu(mu(cc, cc), cc)), -1)
Disc = ad(sc(4, mu(mu(Ii, Ii), Ii)), mu(Jj, Jj), -1)
lo = next(i for i, v in enumerate(Disc) if v)
print('prime', P, ' degrees of I, J:', len(Ii)-1, len(Jj)-1, ' Disc: lowest exponent', lo, ' degree', len(Disc)-1)
R = Disc[lo:]; m1 = 0
while True:
    qq, rr = dm(R, [P-1, 1])
    if rr: break
    R = qq; m1 += 1
dR = tr([i*v % P for i, v in enumerate(R)][1:])
print('order of Disc at w = 1:', m1, ' residual degree', len(R)-1, ' gcd(residual, derivative) has degree', len(gcd(R, dR))-1)
