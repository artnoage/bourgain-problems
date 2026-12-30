"""Item (e) and (a): exact arithmetic (Fractions).  Basis (delta_0, f) of H_1, <delta_0,f> = 1.
A real structure is a 2x2 matrix c with c^2 = 1, det c = -1.  Start in N_1: c delta_0 = delta_0.
Checks: letters as c' = T_kappa c with kappa = v (s) or r (e); which letters are allowed; table (1.3); kappa(c) + 1/2 at every letter of an
alternating string; (5.2); Mon = T^-N c_a T^N c_b has trace nu/nu'+nu'/nu-nu nu'(N+q/2)^2 <= 5/2-(N+q/2)^2; the corner product of R7."""
from fractions import Fraction as F
import itertools
def mul(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def app(A, x): return tuple(sum(A[i][k]*x[k] for k in range(2)) for i in range(2))
def pair(x, y): return x[0]*y[1]-x[1]*y[0]                       # <delta_0,f> = 1
def T(k):                                                        # T(a) = a + <k,a> k
    return tuple(tuple((1 if i == j else 0)+pair(k, (1, 0) if j == 0 else (0, 1))*k[i] for j in range(2)) for i in range(2))
def inv(A):
    d = A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return ((A[1][1]/d, -A[0][1]/d), (-A[1][0]/d, A[0][0]/d))
from math import gcd
def prim(x):
    g = gcd(int(x[0]), int(x[1])); return (x[0]//g, x[1]//g)
def eig(c, s):                                                   # primitive integral eigenvector for the eigenvalue s
    a, b = c[0][0]-s, c[0][1]; a2, b2 = c[1][0], c[1][1]-s
    if (a, b) != (0, 0): x = (-b, a)
    else: x = (-b2, a2)
    return prim(x)
D0 = (1, 0)
def state(c):
    """(x,y,g) up to the simultaneous orientation; r, v oriented with <r,v> > 0 and the sign fixed by the caller"""
    r, v = eig(c, 1), eig(c, -1)
    g = pair(r, v)
    if g < 0: v = (-v[0], -v[1]); g = -g
    # D0 = x r + y v
    x = F(pair(D0, v), g); y = F(pair(r, D0), g)
    return r, v, x, y, g
ALLOWED = {(1, 0, 1), (F(1, 2), F(1, 2), 2), (1, 1, 1), (0, 1, 1)}
def ok(st): return (abs(st[2]), abs(st[3]), st[4]) in ALLOWED
def typ(st): return {(1, 0, 1): 'N', (F(1, 2), F(1, 2), 2): 'O', (1, 1, 1): 'D', (0, 1, 1): 'G'}[(abs(st[2]), abs(st[3]), st[4])]
def step(c, l):
    r, v, x, y, g = state(c)
    k = v if l == 's' else r
    return mul(T(k), c)
# start: c with c delta_0 = delta_0 and two ovals: c = diag(1,-1) (g = 1)
start = ((1, 0), (0, -1))
seen = {}; tab = set()
def key(st): return (typ(st), st[2]*st[3] > 0 if st[2]*st[3] else None)
front = [start]; depth = 0
trans = {}
while depth < 12:
    new = []
    for c in front:
        st = state(c)
        for l in 'se':
            c2 = step(c, l); s2 = state(c2)
            a = key(st); b = key(s2) if ok(s2) else 'FORBIDDEN'
            trans.setdefault((a, l), set()).add(b)
            if ok(s2): new.append(c2)
    front = list(set(new)); depth += 1
print('transitions (type, sign of xy) -letter-> :')
for k in sorted(trans, key=str): print('  ', k, '->', trans[k])
# kappa steps and traces
def pn(c): return F(c[0][0]), F(c[1][0])                          # c delta_0 = p delta_0 + nu f
def kap(c): p, nu = pn(c); return p/nu
bad = 0; cnt = 0; mx = None
for i in range(0, 7):
    for half in range(2):
        # quadrant N -> G: s (se)^i e ; quadrant G -> N: e (es)^i s ; start in N or G
        if half == 0: c = start; w = 's'+'se'*i+'e'
        else:
            c = start
            for l in 'se': c = step(c, l)
            w = 'e'+'es'*i+'s'
        cs = []
        for l in w[:-1]:
            c = step(c, l); cs.append(c)                          # structures of the types O, D inside the quadrant
        inner = w[1:-1]                                           # letters between consecutive structures (alternating string)
        for a in range(len(cs)):
            for b in range(a, len(cs)):
                q = b-a; ca, cb = cs[a], cs[b]
                alt = all(inner[m] != inner[m+1] for m in range(a, b-1))
                if not alt: bad += 1
                if kap(cb) != kap(ca)+F(q, 2): bad += 1
                pa_, na = pn(ca); pb, nb = pn(cb)
                if na*nb <= 0 or abs(na) not in (1, 2) or abs(nb) not in (1, 2): bad += 1
                m = mul(ca, cb); tr = m[0][0]+m[1][1]
                if tr != na/nb+nb/na-na*nb*(kap(ca)-kap(cb))**2: bad += 1
                for N in range(4, 9):
                    Tn = ((1, N), (0, 1))                         # T^N: delta_0 -> delta_0, f -> f + N delta_0
                    M = mul(mul(inv(tuple(tuple(F(x) for x in r) for r in Tn)), ca), mul(Tn, cb))
                    t = M[0][0]+M[1][1]; d = M[0][0]*M[1][1]-M[0][1]*M[1][0]
                    if d != 1 or t != na/nb+nb/na-na*nb*(N+F(q, 2))**2 or t > F(5, 2)-(N+F(q, 2))**2 or t >= -2: bad += 1
                    cnt += 1; mx = t if mx is None else max(mx, t)
print('trace formula: cases', cnt, 'bad', bad, 'largest trace', mx)
# corner: v with <delta_0,v> = 1
v = (0, 1); e = (2, -1)
P = mul(mul(T(e), T(v)), mul(T(D0), T(D0)))
print('T_{2d-v} T_v T_d^2 =', P, ' -T_d^-2 =', tuple(tuple(-x for x in r) for r in inv(mul(T(D0), T(D0)))), 'trace', P[0][0]+P[1][1])
# corner through the real structures: c_N = N-type before, c_G = G-type after one letter s and one letter e
c = start
for l in 'se': c = step(c, l)
print('c_G delta_0 =', app(c, D0), ' Mon = c_G c_N =', mul(c, start), 'trace', mul(c, start)[0][0]+mul(c, start)[1][1])
for i in range(1, 6):
    c = start
    for l in 's'+'se'*i+'e': c = step(c, l)
    M = mul(c, start); print('i_q =', i, 'Mon =', M, 'trace', M[0][0]+M[1][1], 'number of real letters', 2+2*i)
