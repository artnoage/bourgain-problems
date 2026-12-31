# Independent recomputation of the constants of Lemma 7.10 and of the zeros in Lemma 7.9 (mpmath, 60 digits).
# Series in xi and tau with sigma = xi^6, eps = tau xi^4; formulas (7.21)-(7.25) of the paper re-derived by hand.
from mpmath import mp, mpf, mpc, gamma, pi, binomial, exp, j as I, rgamma, conj, matrix, det, nstr
mp.dps = 60
A, B = 7, 14                       # tau^0..A-1 ; xi-exponent range
def k(q, s):
    return 2*pi*I/3 * mpf(4)**(-mpf(q+1)/3) * exp(-2*pi*I*(q+1)/3) * gamma(s-mpf(q+1)/3) * rgamma(s) * rgamma(1-mpf(q+1)/3)
class Ser:                         # dict (m,k) -> coeff of xi^m tau^k, truncated at m < M, k < A
    M = 14
    def __init__(s, d=None): s.d = {a: v for a, v in (d or {}).items() if v != 0 and a[0] < Ser.M and a[1] < A}
    def __add__(s, o):
        d = dict(s.d)
        for a, v in o.d.items(): d[a] = d.get(a, 0) + v
        return Ser(d)
    def scale(s, c): return Ser({a: c*v for a, v in s.d.items()})
    def __sub__(s, o): return s + o.scale(-1)
    def __mul__(s, o):
        d = {}
        for (m, k1), v in s.d.items():
            for (n, k2), w in o.d.items():
                if m+n < Ser.M and k1+k2 < A: d[(m+n, k1+k2)] = d.get((m+n, k1+k2), 0) + v*w
        return Ser(d)
def inv(f):                        # f = xi^m0 * (c0(tau) + ...), c0(0) != 0
    m0 = min(m for m, _ in f.d); c = f.d[(m0, 0)]
    g = Ser({(m-m0, kk): v/c for (m, kk), v in f.d.items()}); r = g - Ser({(0, 0): mpf(1)})
    out = Ser({(0, 0): mpf(1)}); p = Ser({(0, 0): mpf(1)})
    for _ in range(Ser.M + A + 2):
        p = (p*r).scale(-1); out = out + p
    return Ser({(m-m0, kk): v/c for (m, kk), v in out.d.items()})
def X(jj, c):
    d = {}
    for al in range(A):
        for be in range(0, (Ser.M+2)//2+2):
            if be and not c: break
            v = binomial(mpf(-1)/2, al+be)*binomial(al+be, al)*(-c)**be*k(jj+al+4*be, mpf(1)/2+al+be)
            d[(2*jj-1+2*be, al)] = v
    return Ser(d)
def S(F, G, kap):                  # coefficient of eps^kap in S[F,G]
    t = mpc(0)
    for (m, k1), v in F.d.items():
        for (n1, k2), w in G.d.items():
            if k1+k2 == kap and (m-4*k1)+(n1-4*k2) == -6:
                n = n1-4*k2; t += (1-exp(I*pi*n/3))*conj(v)*w
    return t
one = Ser({(0, 0): mpf(1)})
for c in (0, 1):
    X0 = X(0, c); g0 = inv(X0)
    print('c =', c, ' S[g0,g0] eps^2, eps^3:', nstr(abs(S(g0, g0, 2)), 5), nstr(abs(S(g0, g0, 3)), 5), ' arg x0/pi', nstr(mp.arg(X0.d[(-1, 0)])/pi, 8))
X1 = X(1, 1); X2 = X(2, 1)
J0 = X0; J1 = X0 + X1 - one.scale(pi); J2 = X0 + X1.scale(2) + X2
J3 = J1.scale(3) + J0.scale(-2) + J0*Ser({(4, 1): mpf(1)/4})
g1 = J1*g0; g2 = J2 - J1*J1*g0; g3 = J3 - J1*J2*g0; r = J2*g0
Z = {'g0g1': (g0, g1), 'g1g1': (g1, g1), 'g0r': (g0, r), 'g1r': (g1, r), 'rr': (r, r)}
for n, (a, b) in Z.items(): print(n, [nstr(abs(S(a, b, q)), 5) for q in (2, 3)])
gs = [g1, g2, g3]; Sm = matrix(3, 3)
for i in range(3):
    for l in range(3):
        Sm[i, l] = S(gs[i], gs[l], 3)
        if i <= l: print('S_%d%d' % (i+1, l+1), nstr(Sm[i, l], 18))
print('order eps^2:', [nstr(abs(S(gs[i], gs[l], 2)), 5) for i in range(3) for l in range(3)])
print('det', nstr(det(Sm), 12))
