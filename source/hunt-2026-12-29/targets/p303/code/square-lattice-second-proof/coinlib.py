"""Library of the author of the second proof: critical levels, words, phases of the coined walk K3 surface.
Conventions: d1 = X = z x, d2 = w/X, d3 = Y = z y, d4 = w/Y,  p = det(1 - diag(d) C),  q = X Y p."""
import numpy as np, itertools, sys

def haar(rng, n=4):
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    Q, R = np.linalg.qr(A)
    d = np.diag(R)
    return Q * (d / abs(d))

def normalise(C):
    """det C = 1 by a global phase"""
    d = np.linalg.det(C)
    return C * np.exp(-1j * np.angle(d) / 4)

SUBS = [S for r in range(5) for S in itertools.combinations(range(4), r)]

def minors(C):
    out = {}
    for S in SUBS:
        out[S] = 1.0 + 0j if len(S) == 0 else np.linalg.det(C[np.ix_(S, S)])
    return out

def qcoef(C):
    """q[a,b,l] coefficient of X^a Y^b w^l"""
    m = minors(C)
    q = np.zeros((3, 3, 3), complex)
    for S, v in m.items():
        a = 1 + (0 in S) - (1 in S)
        b = 1 + (2 in S) - (3 in S)
        l = (1 in S) + (3 in S)
        q[a, b, l] += (-1) ** len(S) * v
    return q

def polymul2(A, B):
    """2D polynomial product (X-degree, w-degree)"""
    n = np.zeros((A.shape[0] + B.shape[0] - 1, A.shape[1] + B.shape[1] - 1), complex)
    for i in range(A.shape[0]):
        for j in range(A.shape[1]):
            if A[i, j] != 0:
                n[i:i + B.shape[0], j:j + B.shape[1]] += A[i, j] * B
    return n

def quartic(q):
    """discriminant of q w.r.t. Y : Delta[a,l], X^a w^l, a<=4, l<=4"""
    A, B, Cc = q[:, 2, :], q[:, 1, :], q[:, 0, :]
    return polymul2(B, B) - 4 * polymul2(A, Cc)

def pm(*ps):
    r = np.array([1.0 + 0j])
    for p in ps:
        r = np.convolve(r, p)
    return r

def padd(ps):
    n = max(len(p) for p in ps)
    r = np.zeros(n, complex)
    for p in ps:
        r[:len(p)] += p
    return r

def IJ(D):
    e, d, c, b, a = [D[i] for i in range(5)]
    I = padd([12 * pm(a, e), -3 * pm(b, d), pm(c, c)])
    J = padd([72 * pm(a, c, e), 9 * pm(b, c, d), -27 * pm(a, d, d), -27 * pm(e, b, b), -2 * pm(c, c, c)])
    return I, J

def disc_poly(q):
    I, J = IJ(quartic(q))
    return padd([4 * pm(I, I, I), -pm(J, J)]) / 27

EX = np.arange(3)

def qeval(q, X, Y, w):
    """value, gradient and hessian w.r.t. (X,Y,w)"""
    def pw(t):
        return np.array([1, t, t * t]), np.array([0, 1, 2 * t]), np.array([0, 0, 2.0])
    a, a1, a2 = pw(X); b, b1, b2 = pw(Y); c, c1, c2 = pw(w)
    f = lambda u, v, t: np.einsum('ijk,i,j,k', q, u, v, t)
    val = f(a, b, c)
    g = np.array([f(a1, b, c), f(a, b1, c), f(a, b, c1)])
    H = np.array([[f(a2, b, c), f(a1, b1, c), f(a1, b, c1)],
                  [f(a1, b1, c), f(a, b2, c), f(a, b1, c1)],
                  [f(a1, b, c1), f(a, b1, c1), f(a, b, c2)]])
    return val, g, H

def newton(q, X, Y, w, it=40):
    for _ in range(it):
        v, g, H = qeval(q, X, Y, w)
        F = np.array([v, g[0], g[1]])
        J = np.array([g, H[0], H[1]])
        try:
            s = np.linalg.solve(J, F)
        except np.linalg.LinAlgError:
            return X, Y, w, np.inf
        X, Y, w = X - s[0], Y - s[1], w - s[2]
        if max(abs(s)) < 1e-15 * (1 + abs(X) + abs(Y) + abs(w)):
            break
    v, g, H = qeval(q, X, Y, w)
    return X, Y, w, max(abs(v), abs(g[0]), abs(g[1]))

def critical_points(C, q=None):
    """list of all 16 critical points (X,Y,w), refined"""
    if q is None:
        q = qcoef(C)
    P = disc_poly(q)
    P = P[4:21]                        # orders 4 at 0 and at infinity removed
    roots = np.roots(P[::-1])
    D = quartic(q)
    out = []
    for w in roots:
        wp = w ** np.arange(D.shape[1])
        co = D @ wp                    # quartic in X
        r = np.roots(co[::-1])
        # double root: closest pair
        best = None
        for i in range(len(r)):
            for j in range(i):
                d = abs(r[i] - r[j]) / (1 + abs(r[i]) + abs(r[j]))
                if best is None or d < best[0]:
                    best = (d, (r[i] + r[j]) / 2)
        X = best[1]
        wq = w ** np.arange(3); Xp = X ** np.arange(3)
        abc = np.einsum('ijk,i,k->j', q, Xp, wq)
        Y = -abc[1] / (2 * abc[2])
        X, Y, w2, err = newton(q, X, Y, w)
        out.append((X, Y, w2, err))
    return out

def realP(m, w):
    """P(k1,k2) = p_C z^{-2} for |z|=1, det C=1 : returns function alpha(k1), beta(k1) with
       P = alpha e^{ik2} + conj(alpha) e^{-ik2} + beta ; z = sqrt(w)"""
    z = np.exp(1j * np.angle(w) / 2)
    return z

class Coin:
    def __init__(self, C):
        self.C = normalise(np.array(C, complex))
        self.q = qcoef(self.C)
        self.m = minors(self.C)
        self.cp = critical_points(self.C, self.q)

    def ab(self, k1, z):
        """alpha(k1), beta(k1) (arrays)"""
        k1 = np.asarray(k1, float)
        X = z * np.exp(1j * k1)
        w = z * z
        q = self.q
        wp = np.array([1, w, w * w])
        co = np.einsum('ijk,k->ij', q, wp)      # X^i Y^j
        Xp = np.array([np.ones_like(X), X, X * X])
        abc = np.tensordot(co.T, Xp, axes=(1, 0))   # abc[j] coefficient of Y^j
        # q = X Y p,  P = p / z^2 ;  P = (abc0/Y + abc1 + abc2 Y)/(X z^2)
        al = abc[2] * z / (X * w)
        be = abc[1] / (X * w)
        ga = abc[0] / z / (X * w)
        return al, be, ga

    def P(self, k1, k2, z):
        al, be, ga = self.ab(k1, z)
        return al * np.exp(1j * k2) + be + ga * np.exp(-1j * k2)

    def ovals(self, w, n=720):
        """real curve at level w (|w|=1): list of dicts(kind, class, sign)"""
        z = np.exp(1j * np.angle(w) / 2)
        k = np.arange(n) * 2 * np.pi / n
        al, be, ga = self.ab(k, z)
        Dk = 4 * abs(al) ** 2 - be.real ** 2
        # exact zeros of D: trig polynomial of degree 2 -> refine by interpolation
        # Fourier
        c = np.fft.fft(Dk) / n
        co = np.array([c[-2], c[-1], c[0], c[1], c[2]])
        r = np.roots(co[::-1])
        rk = sorted(np.angle(t) % (2 * np.pi) for t in r if abs(abs(t) - 1) < 1e-7)
        f = lambda t: (co[0] * np.exp(-2j * t) + co[1] * np.exp(-1j * t) + co[2] + co[3] * np.exp(1j * t) + co[4] * np.exp(2j * t)).real
        res = []
        def sgnPw(k1, k2):
            h = 1e-6
            z1 = z * np.exp(1j * h); z2 = z * np.exp(-1j * h)
            # normalisation P = p/z^2 real on the torus for |z|=1
            return np.sign(((self.P(k1, k2, z1) - self.P(k1, k2, z2)) / (2 * h)).real)
        if len(rk) == 0:
            if f(0.3) > 0:
                # two graphs
                a2 = np.append(al, al[0])
                wind = int(round(np.sum(np.angle(a2[1:] / a2[:-1])) / (2 * np.pi)))
                for s in (1, -1):
                    k1 = 0.3
                    A, B, G = self.ab(k1, z)
                    k2 = -np.angle(A) + s * np.arccos(-B.real / (2 * abs(A)))
                    res.append(dict(cls=(1, -wind), sg=sgnPw(k1, k2), pt=(k1, k2)))
            return res
        for i in range(len(rk)):
            a = rk[i]; b = rk[(i + 1) % len(rk)]
            if i == len(rk) - 1:
                b += 2 * np.pi
            mid = (a + b) / 2
            if f(mid) > 0:
                ends = []
                for t in (a, b):
                    A, B, G = self.ab(t, z)
                    ends.append(np.sign(-B.real))
                nc = ends[0] != ends[1]
                A, B, G = self.ab(mid, z)
                k2 = -np.angle(A) + np.arccos(np.clip(-B.real / (2 * abs(A)), -1, 1))
                res.append(dict(cls=(0, 1) if nc else (0, 0), sg=sgnPw(mid, k2), pt=(mid, k2)))
        return res

    def phase_type(self, w):
        ov = self.ovals(w)
        if len(ov) == 0:
            return 'G', ov
        if len(ov) == 1:
            return ('O' if ov[0]['cls'] == (0, 0) else '?1nc'), ov
        if len(ov) == 2:
            nc = [o['cls'] != (0, 0) for o in ov]
            if all(nc):
                return 'N', ov
            if any(nc):
                return '?mixed', ov
            return ('D' if ov[0]['sg'] == ov[1]['sg'] else 'G'), ov
        return '?', ov

    def real_crit(self, tol=1e-6):
        out = []
        for X, Y, w, err in self.cp:
            if abs(abs(w) - 1) < tol and abs(abs(X) - 1) < tol and abs(abs(Y) - 1) < tol:
                z = np.exp(1j * np.angle(w) / 2)
                x = X / z; y = Y / z
                # hessian of omega (lambda = 1/z = e^{i omega}) from p(k,z)=0
                d = np.array([z * x, z / x, z * y, z / y])
                e = np.array([[1, -1, 0, 0], [0, 0, 1, -1]])
                pk = np.zeros((2, 2), complex); pz = 0
                for S, v in self.m.items():
                    t = (-1) ** len(S) * v * np.prod(d[list(S)])
                    u = np.array([sum(e[0][i] for i in S), sum(e[1][i] for i in S)]) * 1j
                    pk += t * np.outer(u, u)
                    pz += t * len(S)
                H = -1j * pk / pz
                out.append((np.angle(w) % (2 * np.pi), 's' if np.linalg.det(H.real) < 0 else 'e', X, Y, w, H))
        out.sort(key=lambda t: t[0])
        return out

    def complex_crit(self, tol=1e-6):
        return [(X, Y, w) for X, Y, w, err in self.cp if not (abs(abs(w) - 1) < tol and abs(abs(X) - 1) < tol and abs(abs(Y) - 1) < tol)]

    def word(self):
        rc = self.real_crit()
        th = [t[0] for t in rc]
        n = len(rc)
        L = []
        for i in range(n):
            a = th[i]; b = th[(i + 1) % n] + (2 * np.pi if i == n - 1 else 0)
            ty, ov = self.phase_type(np.exp(1j * (a + b) / 2))
            L.append((rc[i][1], ty, (a, b)))
        return L

def word_string(L):
    return ''.join(l + ('' if t == 'O' else '[' + t + ']') if t != 'O' else l + '.' for l, t, _ in L)

ALLOWED = {('N', 's', 'O'), ('O', 's', 'D'), ('O', 'e', 'G'), ('D', 'e', 'O'), ('G', 'e', 'O'), ('O', 'e', 'D'), ('D', 's', 'O'), ('O', 's', 'N')}

if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    ntest = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    from collections import Counter
    cnt = Counter(); bad = 0
    for t in range(ntest):
        K = Coin(haar(rng))
        err = max(e for _, _, _, e in K.cp)
        L = K.word()
        # rotate so that the word starts with an N phase
        ty = [x[1] for x in L]
        n = len(L)
        ok = ty.count('N') == 2 and all((ty[i - 1], L[i][0], ty[i]) in ALLOWED for i in range(n))
        # canonical form
        idx = [i for i in range(n) if ty[i] == 'N']
        forms = []
        for i in idx:
            forms.append('N ' + ' '.join(L[(i + 1 + j) % n][0] + (L[(i + 1 + j) % n][1] if L[(i + 1 + j) % n][1] in 'NGD' else '') for j in range(n)))
        cnt[(n, min(forms) if forms else 'none')] += 1
        if not ok:
            bad += 1
            print('BAD', t, n, err, [(l, tt) for l, tt, _ in L])
    for k, v in sorted(cnt.items()):
        print(v, k)
    print('bad', bad, 'of', ntest)
