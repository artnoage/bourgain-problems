"""
Independent implementation of the construction in Section 1.3 of RESULT-RARE-REGIONS.md.

Polynomials: dict {(alpha,beta): coeff}, alpha,beta tuples of exponents on the 2n+2 sites of I_n(y).
Coefficients are Gaussian rationals, stored as pairs (re, im) of gmpy2.mpq.
Sites of I_n(y) are numbered 0..2n+1; site n is y (last site of the "b" half), site n+1 is y+1.

Checks (exact):
  C1  Psi_s, Z_s, Gamma_s: degree in [2, 2ps+2], |k|_1 <= 2s, sum k = 0, reality
  C2  Gamma_s (all s), Psi_s, Z_s (s>=2) live on J_s
  C3  |f_k| >= Delta/2 for every monomial of Psi_s with non-zero charge
  C4  {N+U, H0+P} = {U_n, P} as polynomials
  C5  {N, H0+P} = 2 eps Im(conj(u_y) u_{y+1})
"""
import sys, random, itertools, math
from gmpy2 import mpq
from collections import defaultdict

ZERO = mpq(0)

def cadd(a, b): return (a[0]+b[0], a[1]+b[1])
def cmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cscale(a, s): return (a[0]*s, a[1]*s)

def padd(F, G, s=mpq(1)):
    H = dict(F)
    for m, c in G.items():
        d = H.get(m)
        c = cscale(c, s)
        if d is None: H[m] = c
        else:
            e = cadd(d, c)
            if e[0] == 0 and e[1] == 0: del H[m]
            else: H[m] = e
    return H

def pscale(F, s):
    return {m: cscale(c, s) for m, c in F.items() if s != 0}

def bracket(F, G):
    """{F,G} = -i sum_x (d_u F d_ubar G - d_ubar F d_u G)"""
    H = {}
    # index G by sites
    size = None
    for m in F:
        size = len(m[0]); break
    if size is None: return {}
    Gb = [[] for _ in range(size)]   # monomials containing ubar_x
    Ga = [[] for _ in range(size)]
    for (a, b), c in G.items():
        for x in range(size):
            if b[x]: Gb[x].append((a, b, c))
            if a[x]: Ga[x].append((a, b, c))
    for (a, b), c in F.items():
        for x in range(size):
            if a[x]:
                for (a2, b2, c2) in Gb[x]:
                    na = list(map(int.__add__, a, a2)); na[x] -= 1
                    nb = list(map(int.__add__, b, b2)); nb[x] -= 1
                    w = cscale(cmul(c, c2), mpq(a[x]*b2[x]))
                    # times -i : (re,im) -> (im,-re)
                    w = (w[1], -w[0])
                    key = (tuple(na), tuple(nb))
                    d = H.get(key)
                    H[key] = w if d is None else cadd(d, w)
            if b[x]:
                for (a2, b2, c2) in Ga[x]:
                    na = list(map(int.__add__, a, a2)); na[x] -= 1
                    nb = list(map(int.__add__, b, b2)); nb[x] -= 1
                    w = cscale(cmul(c, c2), mpq(b[x]*a2[x]))
                    w = (-w[1], w[0])     # times +i
                    key = (tuple(na), tuple(nb))
                    d = H.get(key)
                    H[key] = w if d is None else cadd(d, w)
    return {m: c for m, c in H.items() if c[0] != 0 or c[1] != 0}

def is_real(F):
    for (a, b), c in F.items():
        d = F.get((b, a))
        if d is None or d[0] != c[0] or d[1] != -c[1]: return False
    return True

class Barrier:
    def __init__(self, n, p, V, eps, lam, Delta, check=True):
        self.n, self.p, self.V, self.eps, self.lam, self.Delta = n, p, V, eps, lam, Delta
        S = 2*n+2; self.S = S
        z = (0,)*S
        def e(*xs):
            v = [0]*S
            for x in xs: v[x] += 1
            return tuple(v)
        one = mpq(1)
        self.H0 = {(e(x), e(x)): (mpq(V[x]), ZERO) for x in range(S) if V[x] != 0}
        P = {}
        for x in range(S-1):
            if eps != 0:
                P[(e(x+1), e(x))] = (mpq(eps), ZERO)
                P[(e(x), e(x+1))] = (mpq(eps), ZERO)
        for x in range(S):
            if lam != 0:
                v = tuple((p+1) if j == x else 0 for j in range(S))
                P[(v, v)] = (mpq(lam)/(p+1), ZERO)
        self.P = P
        self.N = {(e(x), e(x)): (one, ZERO) for x in range(n+1)}
        self.minf = {}
        self.run(check)

    def charge(self, m):
        a, b = m
        return sum(a[x]-b[x] for x in range(self.n+1))
    def f(self, m):
        a, b = m
        return sum(((a[x]-b[x])*self.V[x] for x in range(self.S)), mpq(0))
    def sites(self, F):
        s = set()
        for (a, b) in F:
            for x in range(self.S):
                if a[x] or b[x]: s.add(x)
        return s
    def J(self, s):  # y-s+1..y+s ; y has number n
        return set(range(self.n-s+1, self.n+s+1))

    def run(self, check):
        n, p = self.n, self.p
        self.Gam = {}; self.Z = {}; self.Psi = {}
        self._E = {}     # cache for E_m applied to named polynomials
        for s in range(1, n+1):
            if s == 1: Psi = dict(self.P)
            else:
                Psi = pscale(bracket(self.P, self.Gam[s-1]), mpq(-(s-1), s))
                for i in range(1, s):
                    Psi = padd(Psi, self.E(s-i, ('Z', i)), mpq(-i, s))
            Z = {m: c for m, c in Psi.items() if self.charge(m) == 0}
            G = {}
            mf = None
            for m, c in Psi.items():
                if self.charge(m) != 0:
                    f = self.f(m)
                    if mf is None or abs(f) < mf: mf = abs(f)
                    # c/(i f) = -i c / f
                    G[m] = (c[1]/f, -c[0]/f)
            self.minf[s] = mf
            self.Psi[s], self.Z[s], self.Gam[s] = Psi, Z, G
            if check:
                for F in (Psi, Z, G):
                    assert is_real(F)
                    for (a, b) in F:
                        d = sum(a)+sum(b)
                        assert 2 <= d <= 2*p*s+2, (d, s)
                        k = [a[x]-b[x] for x in range(self.S)]
                        assert sum(map(abs, k)) <= 2*s and sum(k) == 0
                assert self.sites(G) <= self.J(s)
                if s >= 2:
                    assert self.sites(Psi) <= self.J(s)
                assert mf is None or mf >= self.Delta/2, (mf, self.Delta)
        self.U = {}
        self.Um = {}
        for m in range(1, n+1):
            self.Um[m] = self.E(m, 'N')
            self.U = padd(self.U, self.Um[m])
        self.R = bracket(self.Um[n], self.P)
        if check:
            H = padd(self.H0, self.P)
            lhs = bracket(padd(self.N, self.U), H)
            diff = padd(lhs, self.R, mpq(-1))
            assert not diff, "C4 fails"
            assert is_real(self.U) and is_real(self.R)
            assert self.sites(self.U) <= self.J(n)
            cur = bracket(self.N, H)
            S = self.S
            e = lambda x: tuple(1 if j == x else 0 for j in range(S))
            y = n
            want = {}
            if self.eps != 0:
                # 2 eps Im(conj(u_y)u_{y+1}) = -i eps (conj(u_y)u_{y+1} - c.c.)
                want[(e(y+1), e(y))] = (ZERO, -mpq(self.eps))
                want[(e(y), e(y+1))] = (ZERO, mpq(self.eps))
            assert cur == want, "C5 fails"

    def E(self, m, name):
        key = (m, name)
        if key in self._E: return self._E[key]
        if m == 0:
            r = self.N if name == 'N' else self.H0 if name == 'H0' else self.Z[name[1]]
        else:
            r = {}
            for j in range(1, m+1):
                r = padd(r, bracket(self.E(m-j, name), self.Gam[j]), mpq(j, m))
        self._E[key] = r
        return r

def evaluate(F, u):
    """F(u) for complex vector u (floating point)"""
    tot = 0j
    for (a, b), c in F.items():
        t = complex(float(c[0]), float(c[1]))
        for x in range(len(a)):
            if a[x]: t *= u[x]**a[x]
            if b[x]: t *= u[x].conjugate()**b[x]
        tot += t
    return tot

def make_V(n, a, Delta, mode, rng):
    """V on the 2n+2 sites; the two end sites are arbitrary (chosen huge)"""
    S = 2*n+2; tol = mpq(Delta)/(4*n)
    V = [None]*S
    for x in range(S):
        base = a+Delta if x <= n else a
        if mode == 'exact': d = mpq(0)
        elif mode == 'inner': d = -tol if x <= n else tol
        elif mode == 'alt': d = tol*(-1)**x
        else: d = tol*mpq(rng.randint(-1000, 1000), 1000)
        V[x] = mpq(base)+d
    V[0] = mpq(rng.randint(-10**6, 10**6), 7)
    V[S-1] = mpq(rng.randint(-10**6, 10**6), 11)
    return V

if __name__ == '__main__':
    rng = random.Random(12345)
    cases = [(1,1),(1,2),(1,3),(1,4),(2,1),(2,2),(2,3),(3,1),(3,2)]
    if len(sys.argv) > 1: cases = [tuple(map(int, c.split(','))) for c in sys.argv[1:]]
    for (n, p) in cases:
        for mode in ('exact', 'inner', 'alt', 'random'):
            V = make_V(n, mpq(-3, 7), mpq(2), mode, rng)
            B = Barrier(n, p, V, mpq(3, 100), mpq(-7, 100), mpq(2))
            print(f"n={n} p={p} V={mode:6s}: C1-C5 ok; #monomials Psi_n={len(B.Psi[n])}, U={len(B.U)}, R={len(B.R)}; "
                  f"min|f_k|/Delta by order: {[round(float(B.minf[s]/2),4) for s in range(1,n+1)]}", flush=True)
