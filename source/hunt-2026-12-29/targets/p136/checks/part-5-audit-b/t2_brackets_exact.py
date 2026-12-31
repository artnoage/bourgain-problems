"""Exact test (Gaussian rationals) of the algebraic identities of 30.1, 30.4 (Step 2) and of my second derivation.

Finite set A of modes in Z^2.  h_2 has random coefficients on ALL resonant octic monomials (S=0) with
indices in A (harmonics with eight indices, with six indices times |z_l|^2, and harmonic 0), h_1^0 is a
random function of the actions of degree 3, h_3 random resonant monomials of degree ten.
Identities, at random points z in Q(i)^A, for random J*, random weights w and a random set N*:
 (1) {Q,h_2}+{Q_1,h_0} = -i sum_{kappa not in N*} (kappa.J*) h_2^kappa                          (30.2)
 (2) Q,Q_1 commute with Lambda; Q commutes with h_0,h_1^0; {Q_1,h_1^0} is not 0
 (3) {W,h_2} = -i sum (kappa.w) h_2^kappa, {W,h_0}={W,h_1^0}={W,Lambda}=0
 (4) 1/2 {|J-J*|^2,H} = eta^2/lam {h_2-G_2,H} + i eta^3 sum_{not N*}(kappa.J*)h_2^kappa
       - eta^2/lam ( eta^2{h_2-G_2,h_1^0} + eta^3{h_2-G_2,h_2} + eta^4{h_2-G_2,h_3} )
       + eta^4 1/2{|J-J*|^2,h_3},      G_2 = sum_{N*} rho_kappa h_2^kappa
     (second derivation of (30.3): no energy relation (28.5) is used)
"""
import itertools, random
from fractions import Fraction as Fr
from collections import defaultdict

class C:
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): o = o if isinstance(o, C) else C(o); return C(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return C(-s.a, -s.b)
    def __sub__(s, o): o = o if isinstance(o, C) else C(o); return C(s.a-o.a, s.b-o.b)
    def __mul__(s, o):
        if not isinstance(o, C): return C(s.a*o, s.b*o)
        return C(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def conj(s): return C(s.a, -s.b)
    def zero(s): return s.a == 0 and s.b == 0
    def __repr__(s): return f"({float(s.a):.4g},{float(s.b):.4g})"
I = C(0, 1)

def cpow(z, k):
    r = C(1)
    for _ in range(k): r = r*z
    return r

class F:
    """sum of terms  coef * rho * z^a zbar^b;  rho = 1 or kappa.J*/kappa.J"""
    def __init__(s, terms): s.t = terms         # list of (coef C, kappa or None, a tuple, b tuple)

def value_grad(f, z, Js):
    n = len(z); zb = [x.conj() for x in z]; J = [(x*y).a for x, y in zip(z, zb)]
    val = C(0); gz = [C(0)]*n; gb = [C(0)]*n
    P = [[cpow(z[i], k) for k in range(12)] for i in range(n)]
    Pb = [[p.conj() for p in q] for q in P]
    for co, kap, a, b in f.t:
        idx = [i for i in range(n) if a[i] or b[i]]
        rho = Fr(1); kJ = None
        if kap is not None:
            kJ = sum(k*j for k, j in zip(kap, J)); rho = sum(k*j for k, j in zip(kap, Js))/kJ
        m = co
        for i in idx: m = m*P[i][a[i]]*Pb[i][b[i]]
        val = val + m*rho
        for i in idx:
            rest = co
            for l in idx:
                if l != i: rest = rest*P[l][a[l]]*Pb[l][b[l]]
            if a[i]: gz[i] = gz[i] + rest*P[i][a[i]-1]*Pb[i][b[i]]*(a[i]*rho)
            if b[i]: gb[i] = gb[i] + rest*P[i][a[i]]*Pb[i][b[i]-1]*(b[i]*rho)
        if kap is not None:
            for i in range(n):
                if kap[i]:
                    gz[i] = gz[i] - m*zb[i]*(rho*kap[i]/kJ)
                    gb[i] = gb[i] - m*z[i]*(rho*kap[i]/kJ)
    return val, gz, gb

def br(A, B):   # {A,B} = -i sum (A_z B_zb - A_zb B_z)
    s = C(0)
    for i in range(len(A[1])): s = s + A[1][i]*B[2][i] - A[2][i]*B[1][i]
    return C(0, -1)*s

def lin(*cs):   # linear combination of (coef, value_grad)
    n = len(cs[0][1][1]); v = C(0); gz = [C(0)]*n; gb = [C(0)]*n
    for c, (x, y, w) in cs:
        v = v + x*c; gz = [p+q*c for p, q in zip(gz, y)]; gb = [p+q*c for p, q in zip(gb, w)]
    return v, gz, gb

def run(A, G, seed, npoints):
    rnd = random.Random(seed); n = len(A)
    om = [G[0]*a*a + 2*G[1]*a*b + G[2]*b*b for a, b in A]
    rr = lambda: Fr(rnd.randint(-9, 9), rnd.randint(1, 9))
    def resonant(k, maxn=None):
        g = defaultdict(list)
        for c in itertools.combinations_with_replacement(range(n), k):
            key = tuple(sum(f(A[i]) for i in c) for f in (lambda p: p[0], lambda p: p[1], lambda p: p[0]**2, lambda p: p[0]*p[1], lambda p: p[1]**2))
            g[key].append(c)
        pairs = [(x, y) for L in g.values() for x in L for y in L if x < y]
        diag = [x for L in g.values() for x in L]
        if maxn and len(pairs) > maxn: pairs = rnd.sample(pairs, maxn)
        return pairs, diag
    def ex(c):
        e = [0]*n
        for i in c: e[i] += 1
        return tuple(e)
    lam = Fr(-7, 5)
    Lam = F([(C(om[i]), None, ex((i,)), ex((i,))) for i in range(n)])
    h0 = F([(C(lam), None, ex((i, j)), ex((i, j))) for i in range(n) for j in range(n)] +
           [(C(-lam/2), None, ex((i, i)), ex((i, i))) for i in range(n)])
    h10 = F([(C(rr()), None, ex(c), ex(c)) for c in itertools.combinations_with_replacement(range(n), 3)])
    pairs, diag = resonant(4)
    by = defaultdict(list)
    for x, y in pairs:
        a, b = ex(x), ex(y); c = C(rr(), rr()); kap = tuple(p-q for p, q in zip(b, a))
        by[kap].append((c, None, a, b)); by[tuple(-k for k in kap)].append((c.conj(), None, b, a))
    # harmonic kappa = sum e_m - e_n (z^n zbar^m)
    diagterms = [(C(rr()), None, ex(c), ex(c)) for c in rnd.sample(diag, min(len(diag), 60))]
    kaps = [k for k in by if any(k)]
    zero = [t for k in by if not any(k) for t in by[k]]
    h2 = F([t for k in kaps for t in by[k]] + diagterms + zero)
    p3, d3 = resonant(5, 60)
    t3 = []
    for x, y in p3:
        c = C(rr(), rr()); t3 += [(c, None, ex(x), ex(y)), (c.conj(), None, ex(y), ex(x))]
    h3 = F(t3 + [(C(rr()), None, ex(c), ex(c)) for c in rnd.sample(d3, 20)])
    six = [k for k in kaps if sum(map(abs, k)) == 6]
    ok = True; nonzero = 0
    for _ in range(npoints):
        z = [C(rr(), rr()) for _ in range(n)]
        J = [(x*x.conj()).a for x in z]
        Js = [Fr(rnd.randint(0, 4), rnd.choice([1, 2])) for _ in range(n)]; w = [rr() for _ in range(n)]
        dot = lambda k, v: sum(a*b for a, b in zip(k, v))
        # N* must be closed under kappa -> -kappa to have real functions
        Ns = set()
        for k in kaps:
            if tuple(-a for a in k) in Ns: Ns.add(k)
            elif k not in Ns and dot(k, J) != 0 and rnd.random() < .6: Ns.add(k)
        Ns = {k for k in Ns if tuple(-a for a in k) in Ns}
        g = lambda f: value_grad(f, z, Js)
        gL, g0, g1, g2, g3 = map(g, (Lam, h0, h10, h2, h3))
        gQ = g(F([(C(Js[i]), None, ex((i,)), ex((i,))) for i in range(n)]))
        gW = g(F([(C(w[i]), None, ex((i,)), ex((i,))) for i in range(n)]))
        gG = g(F([(t[0], k, t[2], t[3]) for k in Ns for t in by[k]]) if Ns else F([(C(0), None, ex((0,)), ex((0,)))]))
        gQ1 = lin((-1/lam, gG))
        hk = {k: g(F(by[k]))[0] for k in kaps}
        out = C(0)
        for k in kaps:
            if k not in Ns: out = out + hk[k]*dot(k, Js)
        e1 = br(gQ, g2) + br(gQ1, g0) + I*out
        e2 = [br(gQ, gL), br(gQ1, gL), br(gQ, g0), br(gQ, g1)]
        nz = not br(gQ1, g1).zero()
        sW = C(0)
        for k in kaps: sW = sW + hk[k]*dot(k, w)
        e3 = [br(gW, g2) + I*sW, br(gW, g0), br(gW, g1), br(gW, gL)]
        eta = Fr(1, rnd.randint(2, 20))
        H = lin((Fr(1), gL), (eta, g0), (eta**2, g1), (eta**3, g2), (eta**4, g3))
        zb = [x.conj() for x in z]
        half = (C(sum((a-b)**2 for a, b in zip(J, Js))/2), [zb[i]*(J[i]-Js[i]) for i in range(n)], [z[i]*(J[i]-Js[i]) for i in range(n)])
        D = lin((Fr(1), g2), (Fr(-1), gG))
        e4 = br(half, H) - (eta**2/lam)*br(D, H) - (I*out)*eta**3 \
             + (eta**2/lam)*(eta**2*br(D, g1) + eta**3*br(D, g2) + eta**4*br(D, g3)) - eta**4*br(half, g3)
        good = e1.zero() and all(x.zero() for x in e2) and all(x.zero() for x in e3) and e4.zero()
        ok &= good; nonzero += nz and not out.zero()
    print(f"modes {n}, harmonics {len(kaps)} ({len(six)} with six indices), terms of h_2 {len(h2.t)}, points {npoints}: "
          f"(1)-(4) exact: {ok}; {{Q_1,h_1^0}} != 0 and right side != 0 at {nonzero} points", flush=True)
    return ok

if __name__ == "__main__":
    ok = True
    # octet of Prop. 26.1(i) and sextuple (26.6) both inside
    A1 = [(0, 0), (0, 2), (1, 1), (0, 1), (1, 0), (1, 2), (2, 1), (2, 0)]
    ok &= run(A1, (Fr(1), Fr(1, 3), Fr(5, 2)), 1, 6)
    A2 = [(3, 1), (-1, 2), (-2, -3), (2, -1), (1, 3), (-3, -2), (0, 0)]
    ok &= run(A2, (Fr(2), Fr(3, 7), Fr(5, 3)), 2, 6)
    A3 = [(0, 0), (0, 1), (1, 0), (1, 1), (0, 2), (2, 0), (1, 2), (2, 1), (2, 2)]
    ok &= run(A3, (Fr(3, 2), Fr(-2, 5), Fr(4, 3)), 3, 3)
    print("ALL TESTS PASSED" if ok else "FAILED")
