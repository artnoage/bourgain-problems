"""Own library of the auditor (written before reading the author's programs).
Conventions: X = zx = d1, Y = zy = d3, d2 = w/X, d4 = w/Y, det C = 1.
q = XY p_C(X,Y;w) is a (2,2)-form; F(X) = disc_Y q quartic with invariants g2(w), g3(w);
eta = Res(dk1 dk2/P_C), P_C = p_C/w, has the lattice of y^2 = 4x^3 - G2 x - G3, G2 = g2/w^4, G3 = g3/w^6.
"""
import numpy as np, itertools
from numpy.polynomial import polynomial as Pl

# ---------------------------------------------------------------- coins
def haar(rng, n=4):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))
    Q, R = np.linalg.qr(A)
    d = np.diag(R)
    return normalise(Q*(d/abs(d)))

def normalise(C):
    return C*np.exp(-1j*np.angle(np.linalg.det(C))/4)

def cayley(H):
    I = np.eye(4)
    return np.linalg.solve((I + 1j*H).T, (I - 1j*H).T).T

SUBS = [S for k in range(5) for S in itertools.combinations(range(4), k)]

def qcoef(C):
    """q[a][b][m] = coefficient of X^a Y^b w^m"""
    q = np.zeros((3, 3, 3), complex)
    for S in SUBS:
        m = np.linalg.det(C[np.ix_(S, S)]) if S else 1.0
        a = 1 + (0 in S) - (1 in S)
        b = 1 + (2 in S) - (3 in S)
        k = (1 in S) + (3 in S)
        q[a, b, k] += (-1)**len(S)*m
    return q

def g23(q, w):
    """g2, g3 at the point(s) w (vectorised)"""
    w = np.asarray(w, complex)
    c = q[:, :, 0][..., None] + q[:, :, 1][..., None]*w.ravel() + q[:, :, 2][..., None]*w.ravel()**2
    A = c[:, 2]; B = c[:, 1]; D = c[:, 0]          # polynomials in X (index 0..2)
    f = np.zeros((5, w.size), complex)
    for i in range(3):
        for j in range(3):
            f[i+j] += B[i]*B[j] - 4*A[i]*D[j]
    e, d, cc, b, a = f[0], f[1]/4, f[2]/6, f[3]/4, f[4]
    g2 = a*e - 4*b*d + 3*cc**2
    g3 = a*cc*e + 2*b*cc*d - a*d*d - b*b*e - cc**3
    return g2.reshape(w.shape), g3.reshape(w.shape)

def discpoly(q):
    """coefficients (ascending) of g2, g3 and Disc = g2^3-27 g3^2 as polynomials in w"""
    N = 32
    w = np.exp(2j*np.pi*np.arange(N)/N)
    g2, g3 = g23(q, w)
    a = np.fft.fft(g2)/N; b = np.fft.fft(g3)/N
    p2 = a[:9]; p3 = b[:13]
    D = Pl.polysub(Pl.polymul(Pl.polymul(p2, p2), p2), 27*Pl.polymul(p3, p3))
    return p2, p3, D

def levels(q, tol=1e-7, C=None):
    """the 16 levels: real ones (sorted by angle in [0,2pi)), and those with |w|<1"""
    p2, p3, D = discpoly(q)
    if C is not None:
        import mplev, mpmath as mp
        r, lo, hi = mplev.levels_mp(C, 50)
        eps = mp.mpf(10)**(-20)
        real = np.sort(np.array([float(mp.arg(x)) for x in r if abs(abs(x)-1) < eps]) % (2*np.pi))
        ins = np.array([complex(x) for x in r if abs(x) < 1-eps])
        return real, ins, D
    core = D[4:21]
    r = np.roots(core[::-1])
    # Newton polish
    d1 = Pl.polyder(core)
    for _ in range(3):
        r = r - Pl.polyval(r, core)/Pl.polyval(r, d1)
    real = np.sort(np.angle(r[abs(abs(r)-1) < tol]) % (2*np.pi))
    ins = r[abs(r) < 1-tol]
    return real, ins, D

# ---------------------------------------------------------------- lattices
def agm(a, b):
    """'right choice' complex AGM, vectorised"""
    a = np.asarray(a, complex); b = np.asarray(b, complex)
    b = np.where(abs(a-b) > abs(a+b), -b, b)
    for _ in range(60):
        a1 = (a+b)/2; b1 = np.sqrt(a*b)
        b1 = np.where(abs(a1-b1) > abs(a1+b1), -b1, b1)
        a, b = a1, b1
        if np.all(abs(a-b) <= 1e-16*abs(a)): break
    return a

def lattice(G2, G3):
    """basis of the period lattice of dx/y, y^2 = 4x^3-G2 x-G3 (complex numbers)"""
    e = np.roots([4, 0, -G2, -G3])
    e1, e2, e3 = e
    a0 = np.sqrt(e1-e3+0j); b0 = np.sqrt(e1-e2+0j); c0 = np.sqrt(e2-e3+0j)
    w1 = np.pi/agm(a0, b0); w2 = 1j*np.pi/agm(a0, c0)
    if (np.conj(w1)*w2).imag < 0: w2 = -w2
    # Gauss reduction
    while True:
        n = np.round((w2/w1).real); w2 = w2 - n*w1
        if abs(w2) < abs(w1)*(1-1e-14): w1, w2 = w2, -w1
        else: break
    return w1, w2

def g2_of_lattice(w1, w2):
    tau = w2/w1; q = np.exp(2j*np.pi*tau)
    E4 = 1 + 240*sum(n**3*q**n/(1-q**n) for n in range(1, 80))
    E6 = 1 - 504*sum(n**5*q**n/(1-q**n) for n in range(1, 80))
    return 4*np.pi**4/3/w1**4*E4, 8*np.pi**6/27/w1**6*E6

def nearest(L, t):
    """lattice vector nearest to t"""
    w1, w2 = L
    A = (np.conj(w1)*w2).imag
    m = (np.conj(t)*w2).imag/A; n = (np.conj(w1)*t).imag/A
    best = None
    for i in (np.floor(m), np.floor(m)+1):
        for j in (np.floor(n), np.floor(n)+1):
            v = i*w1+j*w2
            if best is None or abs(v-t) < abs(best-t): best = v
    return best

def realperiods(G2, G3):
    """primitive real period > 0, primitive imaginary period /i > 0, g = <r,v>; vectorised over real G2, G3"""
    G2 = np.atleast_1d(np.real(G2)); G3 = np.atleast_1d(np.real(G3))
    R = np.empty(G2.shape); V = np.empty(G2.shape); g = np.empty(G2.shape, int)
    for i in range(G2.size):
        a2, a3 = G2.flat[i], G3.flat[i]
        D = a2**3-27*a3**2
        rt = np.roots([4, 0, -a2, -a3])
        if D > 0:
            e = np.sort(rt.real)[::-1]
            R.flat[i] = (np.pi/agm(np.sqrt(e[0]-e[2]), np.sqrt(e[0]-e[1]))).real
            V.flat[i] = (np.pi/agm(np.sqrt(e[0]-e[2]), np.sqrt(e[1]-e[2]))).real
            g.flat[i] = 1
        else:
            k = np.argmin(abs(rt.imag)); e2 = rt[k].real
            oth = [rt[j] for j in range(3) if j != k]
            z = oth[0] if oth[0].imag > 0 else oth[1]
            # y^2 = 4 (x-e2) |x-z|^2 : real period = 2 pi/agm(2 sqrt(h), sqrt(2h + 3e2))  with h = |e2-z|
            h = abs(e2-z)
            R.flat[i] = (2*np.pi/agm(2*np.sqrt(h), np.sqrt(2*h+3*e2))).real
            V.flat[i] = (2*np.pi/agm(2*np.sqrt(h), np.sqrt(2*h-3*e2))).real
            g.flat[i] = 2
    return R, V, g

def circ(q, th):
    """per(r), per(v)/i, g on the circle at the angles th"""
    th = np.atleast_1d(np.asarray(th, float)); w = np.exp(1j*th)
    g2, g3 = g23(q, w)
    G2 = g2/w**4; G3 = g3/w**6
    assert np.max(abs(G2.imag)) < 1e-9*max(1, np.max(abs(G2))) and np.max(abs(G3.imag)) < 1e-9*max(1, np.max(abs(G3)))
    return realperiods(G2.real, G3.real)

# ---------------------------------------------------------------- the period f = int_{delta_0} eta and J
KAPPA0 = 2j*np.pi            # f = kappa_0 w W(w); the sign of eta is a convention (Omega -> -Omega)

def W_direct(C, w, N=400):
    """W(w) = mean of 1/p_C over the torus, |w| < 1 (trapezoidal rule)"""
    z = np.sqrt(w+0j); k = 2*np.pi*np.arange(N)/N
    X = (z*np.exp(1j*k))[:, None]; Y = (z*np.exp(1j*k))[None, :]
    q = qcoef(C); s = 0
    for a in range(3):
        for b in range(3):
            c = q[a, b, 0]+q[a, b, 1]*w+q[a, b, 2]*w*w
            s = s + c*X**(a-1)*Y**(b-1)
    return np.mean(1/s)

GLx, GLw = np.polynomial.legendre.leggauss(20)

class Ray:
    """f and J along the segment from 0 to w1 by tracking the lattice vector"""
    def __init__(self, q, w1, nseg=24, grade=True):
        self.q = q
        # panels graded towards both ends
        t = np.linspace(0, 1, nseg+1)
        if grade: t = (1-np.cos(np.pi*t))/2
        prev = []            # last points for extrapolation
        J = 0
        self.t = []; self.f = []
        for i in range(nseg):
            a, b = t[i], t[i+1]
            s = (a+b)/2+(b-a)/2*GLx
            w = s*w1
            g2, g3 = g23(q, w)
            fw = np.empty(len(s), complex)     # f/w = kappa_0 W  (lattice of g2,g3 without the factor w)
            for j in range(len(s)):
                L = lattice(g2[j], g3[j])
                if not prev:
                    guess = KAPPA0
                elif len(prev) == 1:
                    guess = prev[-1][1]
                else:
                    m = min(len(prev), 4); xs = [p[0] for p in prev[-m:]]; ys = [p[1] for p in prev[-m:]]
                    guess = 0
                    for u in range(m):
                        l = 1.0
                        for v in range(m):
                            if v != u: l *= (s[j]-xs[v])/(xs[u]-xs[v])
                        guess += l*ys[u]
                fw[j] = nearest(L, guess)
                self.maxerr = max(getattr(self, 'maxerr', 0), abs(fw[j]-guess)/abs(L[0]))
                prev.append((s[j], fw[j]))
            J += np.sum(GLw*fw)*(b-a)/2*w1
            self.t += list(s); self.f += list(fw*w)
        self.J = J
        self.fend = None

def Jval(q, w1, nseg=24):
    return Ray(q, w1, nseg).J

# ---------------------------------------------------------------- word
class Coin:
    def __init__(self, C, nseg=24):
        self.C = C; self.q = q = qcoef(C)
        self.real, self.ins, self.D = levels(q, C=C)
        th = self.real; self.r = len(th)
        w = np.exp(1j*th); g2, g3 = g23(q, w)
        self.letter = ['s' if x < 0 else 'e' for x in (g3/w**6).real]   # double root x0>0 <=> G3<0 <=> v vanishes
        n = self.r
        self.arcs = [(th[i], th[(i+1) % n]+(2*np.pi if i == n-1 else 0)) for i in range(n)]  # arc i from letter i to i+1
        mid = [(a+b)/2 for a, b in self.arcs]
        R, V, g = circ(q, mid)
        self.g = g
        self.type = []
        for i in range(n):
            l0, l1 = self.letter[i], self.letter[(i+1) % n]
            if g[i] == 2: self.type.append('O')
            elif l0 == l1 == 's': self.type.append('N')
            elif l0 == l1 == 'e': self.type.append('G')
            else: self.type.append('D')
        self.mid = mid; self.Rm = R; self.Vm = V
    def word(self):
        return ''.join(l+t for l, t in zip(self.letter, self.type))
    def f_at_mid(self, nseg=24):
        """f at the midpoints of the arcs, by tracking along the ray; returns (x,y) with f = x per(r) + y per(v)"""
        out = []
        for i in range(self.r):
            ray = Ray(self.q, np.exp(1j*self.mid[i]), nseg)
            # extrapolate to the end: take the nearest vector at the end point
            w = np.exp(1j*self.mid[i]); g2, g3 = g23(self.q, np.array([w]))
            L = lattice(g2[0]/w**4, g3[0]/w**6)
            fe = nearest(L, ray.f[-1])
            out.append((fe.real/self.Rm[i], fe.imag/self.Vm[i], ray.J))
        return out
