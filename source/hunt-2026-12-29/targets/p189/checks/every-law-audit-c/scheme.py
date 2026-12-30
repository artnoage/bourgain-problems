"""Independent implementation of the scheme of Lemma 10 (p189-every, audit c).

All polynomials are stored as dictionaries {(A,B): coefficient}, A and B sorted tuples of mode indices
(A: the factors a_i, B: the factors conj(a_i)).  Arithmetic is generic: python floats or mpmath numbers.
Only the definitions of the text are used: (6.8), (6.12), the recursion of Step 4.  The identity (6.15) and
the bounds (6.7), (6.13), (6.14) are then tested at random points u.
The parameters r, K are free, theta/gamma_0/kappa are *measured* for the given potential: the proof of the
lemma uses only the inequalities (L), (G), (N) with these numbers (and kappa<1).
"""
import itertools, math, random, sys
from collections import defaultdict
import mpmath as mp


def eig(V):
    n = len(V)
    A = mp.matrix(n, n)
    for i in range(n):
        A[i, i] = mp.mpf(V[i])
        if i + 1 < n:
            A[i, i + 1] = A[i + 1, i] = mp.mpf(1)
    E, Q = mp.eigsy(A)
    E = [E[i] for i in range(n)]
    phi = [[Q[y, i] for y in range(n)] for i in range(n)]
    return E, phi


class Box:
    def __init__(self, V, p, K, r, lam, conv=mp.mpf):
        self.p, self.K, self.r = p, K, r
        self.R = R = (4 * K + 2) * r
        self.n = n = 2 * R + 1
        assert len(V) == n
        self.V = [conv(v) for v in V]
        self.lam = conv(lam)
        E, phi = eig(V)
        self.E = [conv(e) for e in E]
        self.phi = [[conv(x) for x in f] for f in phi]
        self.conv = conv
        # sites are 0..n-1, b=R
        self.b = R
        self.cent = []
        for f in self.phi:
            m = max(abs(x) for x in f)
            # smallest point with |phi| maximal (up to rounding)
            self.cent.append(min(y for y in range(n) if abs(f[y]) >= m * (1 - conv('1e-12') if conv is mp.mpf else m * (1 - 1e-12))))
        self.theta = max([abs(self.phi[i][y]) for i in range(n) for y in range(n) if abs(y - self.cent[i]) >= r])
        self.gamma0 = min(abs(self.E[i] - self.E[l]) for i in range(n) for l in range(i))
        self.N = [[i for i in range(n) if abs(self.cent[i] - self.b) <= (2 * j + 1) * r] for j in range(K + 2)]

    def f(self, A, B):
        return sum((self.E[i] for i in A), self.conv(0)) - sum((self.E[i] for i in B), self.conv(0))

    def h_poly(self, i, modes):
        """h_i restricted to the given modes, dictionary (A,B)->coef, bidegree (p+1,p)."""
        p, n = self.p, self.n
        out = defaultdict(lambda: self.conv(0))
        As = list(itertools.combinations_with_replacement(modes, p + 1))
        Bs = list(itertools.combinations_with_replacement(modes, p))
        def mult(T):
            c = math.factorial(len(T))
            for v in set(T):
                c //= math.factorial(T.count(v))
            return c
        phi = self.phi
        for A in As:
            pa = [phi[i][y] for y in range(n)]
            for l in A:
                pa = [pa[y] * phi[l][y] for y in range(n)]
            ma = mult(A)
            for B in Bs:
                pb = pa
                for l in B:
                    pb = [pb[y] * phi[l][y] for y in range(n)]
                out[(A, B)] = ma * mult(B) * sum(pb, self.conv(0))
        return out

    def J0(self, x):
        """near part of the current, J_0 = -i * (returned real polynomial)."""
        phi, b = self.phi, self.b
        out = {}
        for i in self.N[0]:
            for l in self.N[0]:
                out[((l,), (i,))] = phi[i][b] * phi[l][x] - phi[l][b] * phi[i][x]
        return out

    def build(self, x):
        """returns lists J (real polys, J_j=-i*J[j], j<=K) and U (real)"""
        self.x = x
        J = [self.J0(x)]
        U = []
        self.denoms = []
        self.maxdiag = self.conv(0)
        for j in range(self.K + 1):
            Uj = {}
            for (A, B), c in J[j].items():
                # cancel common factors: k = alpha - beta
                if A == B:
                    self.maxdiag = max(self.maxdiag, abs(c))
                    continue
                f = self.f(A, B)
                # U = -i * J / f = -i * (-i c)/f = -c/f
                if c != 0:
                    self.denoms.append((abs(f), j, A, B))
                    Uj[(A, B)] = -c / f
            U.append(Uj)
            if j == self.K:
                break
            Jn = defaultdict(lambda: self.conv(0))
            hs = {i: self.h_poly(i, self.N[j + 1]) for i in self.N[j]}
            for (A, B), c in Uj.items():
                for i in set(A):
                    mA = A.count(i)
                    A1 = list(A); A1.remove(i)
                    for (HA, HB), hc in hs[i].items():
                        key = (tuple(sorted(A1 + list(HA))), tuple(sorted(list(B) + list(HB))))
                        Jn[key] += self.lam * c * mA * hc
                for i in set(B):
                    mB = B.count(i)
                    B1 = list(B); B1.remove(i)
                    for (HA, HB), hc in hs[i].items():
                        key = (tuple(sorted(list(A) + list(HB))), tuple(sorted(B1 + list(HA))))
                        Jn[key] -= self.lam * c * mB * hc
            J.append(dict(Jn))
        self.J, self.U = J, U
        return J, U

    def norm(self, F):
        return sum((abs(c) for c in F.values()), self.conv(0))

    def swap_defect(self, F, sign):
        """max |F_{BA} - sign*F_{AB}|"""
        return max([abs(F.get((B, A), self.conv(0)) - sign * c) for (A, B), c in F.items()] + [self.conv(0)])

    # ---- evaluation -----------------------------------------------------------------------------
    def modes(self, u):
        """u: list of complex numbers on [-1..n] (n+2 entries, u[0] is the site left of the box)"""
        n = self.n
        uu = u[1:n + 1]
        a = [sum((self.phi[i][y] * uu[y] for y in range(n)), 0 * uu[0]) for i in range(n)]
        h = [sum((self.phi[i][y] * abs(uu[y]) ** (2 * self.p) * uu[y] for y in range(n)), 0 * uu[0]) for i in range(n)]
        e = [self.phi[i][0] * u[0] + self.phi[i][n - 1] * u[n + 1] for i in range(n)]
        return a, h, e

    def grad(self, F, a):
        """value, derivative with respect to a_i, derivative with respect to conj(a_i) (as independent)"""
        n = self.n
        ac = [z.conjugate() for z in a]
        val = 0 * a[0]
        da = [0 * a[0]] * n
        db = [0 * a[0]] * n
        for (A, B), c in F.items():
            pa = 1
            for i in A:
                pa = pa * a[i]
            pb = 1
            for i in B:
                pb = pb * ac[i]
            val += c * pa * pb
            for i in set(A):
                t = 1
                A1 = list(A); A1.remove(i)
                for l in A1:
                    t = t * a[l]
                da[i] += c * A.count(i) * t * pb
            for i in set(B):
                t = 1
                B1 = list(B); B1.remove(i)
                for l in B1:
                    t = t * ac[l]
                db[i] += c * B.count(i) * pa * t
        return val, da, db

    def h_restricted(self, i, a, modes):
        """h_i^{(j)}: all 2p+1 indices in `modes`"""
        n, p = self.n, self.p
        s = 0 * a[0]
        for y in range(n):
            uy = sum((a[l] * self.phi[l][y] for l in modes), 0 * a[0])
            s += self.phi[i][y] * abs(uy) ** (2 * p) * uy
        return s

    def test_point(self, u):
        """returns a dictionary with both sides of (6.15) and the sizes of all terms"""
        I = mp.mpc(0, 1) if self.conv is mp.mpf else 1j
        n, K, lam = self.n, self.K, self.lam
        a, h, e = self.modes(u)
        adot = [-I * (self.E[i] * a[i] + lam * h[i] + e[i]) for i in range(n)]
        j = 2 * (u[self.b + 1].conjugate() * u[self.x + 1]).imag
        J0v, _, _ = self.grad(self.J[0], a)
        J0v = -I * J0v
        Uval, dU = 0 * a[0], 0 * a[0]
        FF = []; GG = []; JK1 = None
        for jj in range(K + 1):
            v, da, db = self.grad(self.U[jj], a)
            Uval += v
            dU += sum(da[i] * adot[i] + db[i] * adot[i].conjugate() for i in range(n))
            hr = {i: self.h_restricted(i, a, self.N[jj + 1]) for i in self.N[jj]}
            FF.append(-I * lam * sum((da[i] * (h[i] - hr[i]) - db[i] * (h[i] - hr[i]).conjugate() for i in self.N[jj]), 0 * a[0]))
            GG.append(-I * sum((da[i] * e[i] - db[i] * e[i].conjugate() for i in self.N[jj]), 0 * a[0]))
            if jj == K:
                JK1 = -I * lam * sum((da[i] * hr[i] - db[i] * hr[i].conjugate() for i in self.N[jj]), 0 * a[0])
        lhs = j + dU
        rhs = (j - J0v) + JK1 + sum(FF) + sum(GG)
        mb = sum(abs(z) ** 2 for z in u)
        return dict(lhs=lhs, rhs=rhs, j=j, J0=J0v, U=Uval, dU=dU, JK1=JK1, F=FF, G=GG, mb=mb)
