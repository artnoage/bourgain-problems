# Own library of auditor 3 (Part 10C).  Nothing is taken from the author's tests/.
# Defocusing NLS, period 1, i u_t = -u_xx + 2|u|^2 u, L(u) f = lambda f as in 60.1.
#
# A  Period integrals.  Branch points e[0]<e[1]<...<e[2N-1]; gap number j (j=0..N-1) is (e[2j],e[2j+1]) and carries the index idx[j].
#    w' = P/sqrt(R), P monic of degree N, all gap integrals zero, w = lambda + O(1/lambda), quantization w(e[2j]) = pi*idx[j].
# B  The potential with these branch points, from the stationary (Novikov) equations: polynomial matrix V with V_x=[U,V], det V = R.
# C  The discriminant of this potential, by integrating f_x = U f (Taylor series), and from it: band edges, actions, critical points.
import gmpy2, itertools
from gmpy2 import mpfr, mpc
import mpmath as mp

BITS = 170
gmpy2.get_context().precision = BITS
mp.mp.prec = BITS
PI = gmpy2.const_pi()

def solve_lin(A, b):
    """Gauss elimination with pivoting, entries mpfr/mpc."""
    n = len(b); A = [list(r) + [b[i]] for i, r in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(A[i][c])); A[c], A[p] = A[p], A[c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            for k in range(c, n + 1): A[r][k] -= f * A[c][k]
    x = [None] * n
    for r in range(n - 1, -1, -1):
        s = A[r][n]
        for k in range(r + 1, n): s -= A[r][k] * x[k]
        x[r] = s / A[r][r]
    return x

def polyval(c, x):           # c[0]+c[1]x+...
    s = c[-1]
    for a in reversed(c[:-1]): s = s * x + a
    return s

def polymul(a, b):
    r = [mpfr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

def polyder(c): return [k * c[k] for k in range(1, len(c))]

_cheb = {}
def cheb(M):
    if M not in _cheb: _cheb[M] = [gmpy2.cos(PI * (2 * m + 1) / (2 * M)) for m in range(M)]
    return _cheb[M]

def seg_nodes(e, i, j, M):
    """nodes x and weights of int_{e_i}^{e_j} f(x) dx/sqrt|R(x)|"""
    a, b = e[i], e[j]; out = []
    for c in cheb(M):
        x = (a + b) / 2 + (b - a) / 2 * c; r = mpfr(1)
        for l, el in enumerate(e):
            if l != i and l != j: r *= abs(x - el)
        out.append((x, PI / (M * gmpy2.sqrt(r))))
    return out

class Curve:
    def __init__(self, e, M=120):
        self.e = e = [mpfr(x) for x in e]; self.N = N = len(e) // 2; self.M = M
        self.gn = [seg_nodes(e, 2 * j, 2 * j + 1, M) for j in range(N)]
        self.bn = [seg_nodes(e, 2 * j + 1, 2 * j + 2, M) for j in range(N - 1)]
        self.mom = [[sum(w * x**d for x, w in g) for d in range(N + 2)] for g in self.gn]
        A = [[self.mom[j][d] for d in range(N)] for j in range(N)]
        self.P = solve_lin(A, [-self.mom[j][N] for j in range(N)]) + [mpfr(1)]
        s = sum(e)
        # E' = 2Q/sqrt R without constant term at infinity: Q = lambda^{N+1} - (s/2) lambda^N + ...
        self.Q = solve_lin(A, [-self.mom[j][N + 1] + s / 2 * self.mom[j][N] for j in range(N)]) + [-s / 2, mpfr(1)]
        R = [mpfr(1)]
        for x in e: R = polymul(R, [-x, mpfr(1)])
        self.R = R
        self.sgn = [1 if (N - 1 - j) % 2 == 0 else -1 for j in range(N)]   # sign of P_(j) in gap j; sqrt R in the band to the right of gap j has the same sign

    def at_infinity(self, num, sub, L=170):
        """num/sqrt(R) = polynomial part + sum c_n lambda^-n ; returns c_1.. c_L of num/sqrt R minus the polynomial 'sub'"""
        N = self.N; R = self.R; t = [R[2 * N - k] for k in range(2 * N + 1)]        # R = lambda^{2N}(1+t1/l+...)
        inv = [mpfr(1)]                                                            # (1+...)^(-1/2) by the ODE recursion
        for n in range(1, L + N + 3):
            s = mpfr(0)
            for k in range(1, min(n, 2 * N) + 1): s += (mpfr(-1) / 2 * k - (n - k)) * t[k] * inv[n - k]
            inv.append(s / n)
        d = len(num) - 1; ser = []
        for n in range(0, L + d - N + 1):                      # coefficient of lambda^{d-N-n}
            ser.append(sum(num[d - k] * inv[n - k] for k in range(0, min(d, n) + 1)))
        # ser[n] is the coefficient of lambda^{d-N-n}
        return ser, d - N

    def value_at_last(self, num, main, dmain):
        """primitive W of num/sqrt R with W = main(lambda)+o(1) at infinity, evaluated at e[-1]"""
        e = self.e; b = e[-1]; rad = max(abs(x) for x in e); L0 = 4 * rad + 1
        ser, top = self.at_infinity(num, None)
        W = polyval(main, L0)
        for n, c in enumerate(ser):
            deg = top - n
            if deg < -1: W += c * L0**(deg + 1) / (deg + 1)
        # minus int_b^{L0} num/sqrt R, x = b + (L0-b) y^2 , Gauss-Legendre
        s = mpfr(0)
        for y, wt in GL(NGL):
            x = b + (L0 - b) * y * y; r = mpfr(1)
            for el in e[:-1]: r *= (x - el)
            s += wt * 2 * gmpy2.sqrt(L0 - b) * polyval(num, x) / gmpy2.sqrt(r)
        return W - s

    def wE(self):
        N = self.N
        w = [None] * N; E = [None] * N
        w[N - 1] = self.value_at_last(self.P, [mpfr(0), mpfr(1)], None)
        E[N - 1] = self.value_at_last([2 * q for q in self.Q], [mpfr(0), mpfr(0), mpfr(1)], None)
        for j in range(N - 2, -1, -1):
            sg = -self.sgn[j + 1]                               # sign of sqrt R in the band between gap j and gap j+1
            w[j] = w[j + 1] - sg * sum(wt * polyval(self.P, x) for x, wt in self.bn[j])
            E[j] = E[j + 1] - sg * 2 * sum(wt * polyval(self.Q, x) for x, wt in self.bn[j])
        return w, E

    def actions(self):
        # I = (2/pi) int |w-pi k| = -(2/pi) s int (lambda) P/sqrt|R|   (integration by parts), sign fixed by positivity
        out = []
        for j in range(self.N):
            v = 2 / PI * sum(wt * x * polyval(self.P, x) for x, wt in self.gn[j]); out.append(abs(v))
        return out

    def expansion(self):
        ser, top = self.at_infinity(self.P, None, L=8)          # w' = 1 + ser[1]/l + ser[2]/l^2 ...
        return [-ser[2], -ser[3] / 2, -ser[4] / 3], ser[1]      # c1,c2,c3 and the coefficient that has to vanish

    def crit(self):
        mus = []
        for j in range(self.N):
            a, b = self.e[2 * j], self.e[2 * j + 1]
            fa = polyval(self.P, a)
            for _ in range(60):
                c = (a + b) / 2; fc = polyval(self.P, c)
                if (fc > 0) == (fa > 0): a = c
                else: b = c
            x = (a + b) / 2; dP = polyder(self.P)
            for _ in range(6): x -= polyval(self.P, x) / polyval(dP, x)
            mus.append(x)
        return mus

    def p_of(self, h):
        """polynomial p with contour integrals -i pi h_j: contracted to the gap, int_G p/|R|^(1/2) = (pi/2) s_j h_j with a sign s_j"""
        A = [[self.mom[j][d] for d in range(self.N)] for j in range(self.N)]
        # w = pi k + i|w-pi k| on the upper side; dot w = p/sqrt R; sqrt R on the upper side of gap j is i*sgn_j*|R|^(1/2)
        # contour (ccw) = 2 int_(lower side) ; sqrt R(lower) = -i sgn_j |R|^(1/2): 2 int p/(-i sgn |R|^1/2) = 2 i sgn int p/|R|^(1/2) = -i pi h
        return solve_lin(A, [-PI / 2 * self.sgn[j] * h[j] for j in range(self.N)])

    def hess(self, h):
        """right side of (60.5)"""
        p = self.p_of(h); dP = polyder(self.P); s = mpfr(0); rho = []
        for m in self.crit():
            r = polyval(self.Q, m) / polyval(dP, m); rho.append(r)
            s += r * polyval(p, m)**2 / abs(polyval(self.R, m))
        return 4 * sum(h)**2 + 16 * s, rho, p

    def hess_edges(self, h):
        """second derivation: 16 sum_e Q(e) p(e)^2 / (P(e) R'(e))"""
        p = self.p_of(h); dR = polyder(self.R)
        return 16 * sum(polyval(self.Q, x) * polyval(p, x)**2 / (polyval(self.P, x) * polyval(dR, x)) for x in self.e)

NGL = 90          # nodes of the Gauss-Legendre rule in value_at_last (more are needed if the last gap is very small)
_GL = {}
def GL(n=90):
    if n in _GL: return _GL[n]
    out = []
    for i in range(1, n + 1):
        x = mpfr(mp.nstr(mp.cos(mp.pi * (i - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2)), 45))
        for _ in range(8):
            p0, p1 = mpfr(1), x
            for k in range(2, n + 1): p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1); x -= p1 / dp
        out.append(((x + 1) / 2, 1 / ((1 - x * x) * dp * dp)))
    _GL[n] = out; return out

def newton_branch(e, idx, I, tol=mpfr('1e-42'), M=120, verbose=False):
    """branch points with quantization w = pi idx and actions I"""
    n = len(e); N = n // 2
    def F(e):
        c = Curve(e, M); w, _ = c.wE(); a = c.actions()
        return [w[j] - PI * idx[j] for j in range(N)] + [a[j] - I[j] for j in range(N)]
    e = [mpfr(x) for x in e]; f0 = F(e)
    for it in range(40):
        J = []; dl = mpfr('1e-22')
        for i in range(n):
            e2 = list(e); e2[i] += dl; f = F(e2); J.append([(f[k] - f0[k]) / dl for k in range(n)])
        d = solve_lin([[J[i][k] for i in range(n)] for k in range(n)], [-x for x in f0])
        t = mpfr(1)
        while True:
            e2 = [a + t * b for a, b in zip(e, d)]
            if all(e2[i] < e2[i + 1] for i in range(n - 1)):
                f = F(e2)
                if max(map(abs, f)) < max(map(abs, f0)) or max(map(abs, f0)) < mpfr('1e-30'): break
            t /= 2
            if t < mpfr('1e-9'): raise RuntimeError('Newton stuck')
        e, f0 = e2, f; m = max(map(abs, f0))
        if verbose: print('  newton', it, gmpy2.mpfr(m, 20))
        if m < tol: return e
    return e

# ---------- B: potential
class Potential:
    """N-gap potential from the branch points (even one, u(-x)=conj u(x)); Taylor pieces on [i/n,(i+1)/n]"""
    def __init__(self, e, steps=64, K=44, phase=None):
        N = len(e) // 2; self.N = N; self.steps = steps; self.K = K; h = mpfr(1) / steps; self.h = h
        R1 = [mpfr(1)]; R2 = [mpfr(1)]
        for j in range(N): R1 = polymul(R1, [-e[2 * j], mpfr(1)]); R2 = polymul(R2, [-e[2 * j + 1], mpfr(1)])
        al = [mpc((a + b) / 2) for a, b in zip(R1, R2)]; be = [mpc((b - a) / 2) for a, b in zip(R1, R2)][:N]
        self.start = (list(al), list(be)); self.pieces = []; self.upieces = []
        two_i = mpc(0, 2)
        for st in range(steps):
            a = [[x] for x in al[:N]]; b = [[x] for x in be]
            for k in range(K):
                u = b[N - 1]; na = []; nb = []
                for j in range(N):
                    s = mpc(0)
                    for l in range(k + 1): s += u[l].conjugate() * b[j][k - l]
                    na.append(mpc(2 * s.imag) / (k + 1))
                    s = mpc(0)
                    for l in range(k + 1): s += u[l] * a[j][k - l]
                    if j > 0: s -= b[j - 1][k]
                    nb.append(two_i * s / (k + 1))
                for j in range(N): a[j].append(na[j]); b[j].append(nb[j])
            self.upieces.append(b[N - 1])
            al = [polyval(a[j], h) for j in range(N)] + [mpc(1)]; be = [polyval(b[j], h) for j in range(N)]
        self.end = (al, be)
    def period_defect(self):
        return max(max(abs(x - y) for x, y in zip(self.start[0], self.end[0])), max(abs(x - y) for x, y in zip(self.start[1], self.end[1])))
    def integrals(self, sub=4):
        """trapezoidal rule (periodic analytic integrand): int |u|^2, int |u_x|^2+|u|^4"""
        m = mpfr(0); H = mpfr(0); n = 0; h = self.h
        for u in self.upieces:
            du = polyder(u)
            for s in range(sub):
                y = h * s / sub; v = polyval(u, y); dv = polyval(du, y); a = v.real**2 + v.imag**2
                m += a; H += dv.real**2 + dv.imag**2 + a * a; n += 1
        return m / n, H / n
    def Delta(self, lam, deriv=False):
        """trace of the monodromy for real lambda: 2 Re f1(1), f(0)=(1,0)  (GKP Lemma 5.1: M = [[a,b],[bbar,abar]])"""
        lam = mpfr(lam); f1 = mpc(1); f2 = mpc(0); g1 = mpc(0); g2 = mpc(0); il = mpc(0, 1) * lam; I1 = mpc(0, 1); h = self.h
        for u in self.upieces:
            a = [f1]; b = [f2]; c = [g1]; d = [g2]; L = len(u) - 1
            for k in range(L):
                s = mpc(0); t = mpc(0)
                for l in range(k + 1): s += u[l] * b[k - l]; t += u[l].conjugate() * a[k - l]
                a.append((I1 * s - il * a[k]) / (k + 1)); b.append((il * b[k] - I1 * t) / (k + 1))
                if deriv:
                    s = mpc(0); t = mpc(0)
                    for l in range(k + 1): s += u[l] * d[k - l]; t += u[l].conjugate() * c[k - l]
                    c.append((I1 * s - il * c[k] - I1 * a[k]) / (k + 1)); d.append((il * d[k] - I1 * t + I1 * b[k]) / (k + 1))
            f1 = polyval(a, h); f2 = polyval(b, h)
            if deriv: g1 = polyval(c, h); g2 = polyval(d, h)
        return (2 * f1.real, 2 * g1.real) if deriv else 2 * f1.real

def edge_from_Delta(pot, k, guess):
    """zero of Delta - 2(-1)^k near guess, Newton with the lambda-derivative (simple zero at an open gap)"""
    x = mpfr(guess); s = 2 * (-1)**(k % 2)
    for _ in range(12):
        D, dD = pot.Delta(x, True); st = (D - s) / dD; x -= st
        if abs(st) < mpfr('1e-40'): break
    return x

def action_from_Delta(pot, k, a, b, M=34):
    """I_k = (2/pi) int_a^b arccosh((-1)^k Delta/2) dlambda, Gauss-Chebyshev of the second kind"""
    s = mpfr(0)
    for j in range(1, M + 1):
        th = PI * j / (M + 1); x = (a + b) / 2 + (b - a) / 2 * gmpy2.cos(th)
        v = (-1)**(k % 2) * pot.Delta(x) / 2
        s += PI / (M + 1) * gmpy2.sin(th) * gmpy2.acosh(v) if v > 1 else 0
    return 2 / PI * s * (b - a) / 2
