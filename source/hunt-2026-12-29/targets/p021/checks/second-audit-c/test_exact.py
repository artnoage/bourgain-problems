"""Exact tests of  P h = F * E_nu(conj(F) h | theta),  theta(0) = 0, g = F G in H^2 - theta H^2, d nu = |g|^2 dm.

All arithmetic is in Q(i) (pairs of Fractions); nothing is rounded.  This is a test, not a proof.

Two independent ways to compute P h at a point z1 of the circle:
  (D) from the DEFINITION: the points z_k with theta(z_k) = theta(z1) and the conditional probabilities
      p_k = |g(z_k)|^2/|theta'(z_k)| / (sum of these),   P h(z1) = F(z1) * sum p_k conj(F(z_k)) h(z_k);
  (S) as an ANALYTIC function: F * (j o theta) with j a rational function (or polynomial) found by algebra.
"""
from fractions import Fraction as Fr
import itertools, random, sys

class C:
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    def __add__(s, o): o = c(o); return C(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return C(-s.a, -s.b)
    def __sub__(s, o): return s + (-c(o))
    def __rsub__(s, o): return c(o) - s
    def __mul__(s, o): o = c(o); return C(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def conj(s): return C(s.a, -s.b)
    def n2(s): return s.a * s.a + s.b * s.b
    def __truediv__(s, o): o = c(o); n = o.n2(); t = s * o.conj(); return C(t.a / n, t.b / n)
    def __rtruediv__(s, o): return c(o) / s
    def __pow__(s, k):
        if k < 0: return 1 / (s ** (-k))
        r = C(1)
        for _ in range(k): r = r * s
        return r
    def __eq__(s, o): o = c(o); return s.a == o.a and s.b == o.b
    def __hash__(s): return hash((s.a, s.b))
    def __repr__(s): return f"({s.a}+{s.b}i)"

def c(x): return x if isinstance(x, C) else C(x)

# polynomials: lists of C, index = power
def padd(p, q): return [ (p[k] if k < len(p) else C(0)) + (q[k] if k < len(q) else C(0)) for k in range(max(len(p), len(q)))]
def pmul(p, q):
    r = [C(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i + j] = r[i + j] + x * y
    return r
def pval(p, z):
    r = C(0)
    for x in reversed(p): r = r * z + x
    return r
def pder(p): return [k * p[k] for k in range(1, len(p))] or [C(0)]

I = C(0, 1)
# points of the circle with rational coordinates
PTS = [C(Fr(x, h), Fr(y, h)) for (x, y, h) in [(3, 4, 5), (5, 12, 13), (8, 15, 17), (-20, 21, 29), (7, -24, 25), (-9, -40, 41)]]
CHECKS = 0
def ok(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        print("FAILED:", msg); sys.exit(1)

def blaschke_parts(zeros, const=C(1)):
    """g_num = const*prod(z - b); returns (F_num, F_den, G_num) with g_num = F*G_num, zeros in D go to F."""
    Fn, Fd, G = [C(1)], [C(1)], [const]
    for b in zeros:
        if b.n2() < 1:
            Fn = pmul(Fn, [-b, C(1)]); Fd = pmul(Fd, [C(1), -b.conj()]); G = pmul(G, [C(1), -b.conj()])
        else:
            G = pmul(G, [-b, C(1)])
    return Fn, Fd, G

# ---------------------------------------------------------------- 1. theta = z^n, n = 2 and 4
def test_power(n, zeros, const, nH=9):
    assert len(zeros) <= n - 1
    Fn, Fd, G = blaschke_parts(zeros, const)
    g = [const]
    for b in zeros: g = pmul(g, [-b, C(1)])
    F = lambda z: pval(Fn, z) / pval(Fd, z)
    nrm = sum((x.n2() for x in g), Fr(0))
    roots = {2: [C(1), C(-1)], 4: [C(1), I, C(-1), -I]}[n]
    ip = lambda p, q: sum((p[k] * q[k].conj() for k in range(min(len(p), len(q)))), C(0))      # (p,q) in H^2
    for h in ([C(0)] * k + [C(1)] for k in range(nH)):
        hG = pmul(h, G)
        # Fourier coefficients of j: j_m = (h G, z^{nm} g)/|g|^2, m >= 0
        j = [ip(hG, [C(0)] * (n * m) + g) / nrm for m in range(len(hG) // n + 1)]
        # negative ones: int h G conj(g) z^{nm} dm = (z^{nm} h G, g) = 0 for m >= 1
        for m in range(1, 4): ok(ip([C(0)] * (n * m) + hG, g) == 0, "negative frequency")
        for z1 in PTS:
            zs = [r * z1 for r in roots]
            wt = [pval(g, z).n2() / n for z in zs]                      # |theta'| = n
            ok(sum(wt) == nrm, "sum of the weights = |g|^2, i.e. theta carries nu to m")
            for z in zs: ok(F(z).n2() == 1, "|F| = 1")
            D = F(z1) * sum((C(w) * F(z).conj() * pval(h, z) for w, z in zip(wt, zs)), C(0)) / nrm
            S = F(z1) * pval(j, z1 ** n)
            ok(D == S, f"definition = analytic formula, n={n}")
    # P(F * theta^l) = F * theta^l from the definition
    for l in range(4):
        for z1 in PTS[:3]:
            zs = [r * z1 for r in roots]; wt = [pval(g, z).n2() / n for z in zs]
            D = F(z1) * sum((C(w) * F(z).conj() * (F(z) * z ** (n * l)) for w, z in zip(wt, zs)), C(0)) / nrm
            ok(D == F(z1) * z1 ** (n * l), "P is the identity on F*(H^inf o theta)")

half = Fr(1, 2)
test_power(2, [], C(1)); test_power(2, [C(0)], C(1)); test_power(2, [C(half)], C(1)); test_power(2, [C(half, half)], C(2, 1)); test_power(2, [C(3)], C(1))
test_power(4, [C(half), C(0, Fr(-1, 3)), C(Fr(1, 4), half)], C(1, 1)); test_power(4, [C(half), C(2, 1)], C(1)); test_power(4, [C(0), C(0), C(Fr(2, 3))], C(1))
print("1. theta = z^2, z^4 (F constant and F a Blaschke product of degree 1, 2, 3):", CHECKS, "exact checks passed"); last = CHECKS

# explicit example for the report: theta = z^2, g = (z - a)/s
def example_z2(a):
    s2 = 1 + a.n2()
    F = lambda z: (z - a) / (1 - a.conj() * z)
    for z1 in PTS:
        zs = [z1, -z1]; wt = [(z - a).n2() / 2 for z in zs]
        for m in range(8):
            D = F(z1) * sum((C(w) * F(z).conj() * z ** m for w, z in zip(wt, zs)), C(0)) / s2
            S = F(z1) * (z1 ** (m - 1) + a.conj() ** 2 * z1 ** (m + 1)) / s2 if m % 2 else F(z1) * (-2) * a.conj() * z1 ** m / s2
            ok(D == S, "closed formula for theta = z^2")
for a in [C(half), C(0, Fr(2, 3)), C(Fr(1, 3), Fr(-1, 2)), C(0)]: example_z2(a)
print("   closed formula P z^m = F (z^(m-1) + conj(a)^2 z^(m+1))/(1+|a|^2) (m odd), -2 conj(a) F z^m/(1+|a|^2) (m even):", CHECKS - last, "checks"); last = CHECKS

# ---------------------------------------------------------------- 2. theta = z (z-a)/(1 - conj(a) z)
class Rat:
    """rational function num/den over Q(i)"""
    def __init__(s, n, d): s.n = n; s.d = d
    def __call__(s, z): return pval(s.n, z) / pval(s.d, z)

def test_blaschke2(a, b, const=C(1), nH=6):
    """g = const (z - b)/(1 - conj(a) z)  (b = None: g = const/(1 - conj(a) z)), F = Blaschke factor of b if |b| < 1"""
    ac = a.conj()
    th = lambda z: z * (z - a) / (1 - ac * z)
    def dth(z):                                            # theta'(z)
        N, D = [C(0), -a, C(1)], [C(1), -ac]
        return (pval(pder(N), z) * pval(D, z) - pval(N, z) * pval(pder(D), z)) / pval(D, z) ** 2
    zeros = [] if b is None else [b]
    Fn, Fd, G0 = blaschke_parts(zeros, const)
    F = lambda z: pval(Fn, z) / pval(Fd, z)
    gn = [const] if b is None else [-(b * const), const]
    g = lambda z: pval(gn, z) / (1 - ac * z)
    # |g|_2^2 by residues: for g = (g0 + g1 z)/(1 - ac z), |g|^2 = |g0|^2 + |g1 + ac g0|^2/(1-|a|^2)
    g0, g1 = gn[0], (gn[1] if len(gn) > 1 else C(0))
    nrm = g0.n2() + (g1 + ac * g0).n2() / (1 - a.n2())
    # j as an analytic function: power series j_m = (h G, theta^m g)/|g|^2 is not finite; use instead the trace:
    # j(t) = sum over the roots z of z^2 - (a - ac t) z - t = 0 of R(z), R(z) = h(z)G(z) g#(1/z) theta(z)/(z theta'(z)) / |g|^2.
    # G = G0/(1-ac z), g#(1/z) = (conj(g0) z + conj(g1))/(z - a), theta/(z theta') = (z-a)(1-ac z)/ (num of theta') :
    N, D = [C(0), -a, C(1)], [C(1), -ac]
    dn = padd(pmul(pder(N), D), [-x for x in pmul(N, pder(D))])            # theta' = dn/D^2
    # R = h G0/(D) * (conj g0 z + conj g1)/(z-a) * [z(z-a)/D] * D^2/(z dn)/nrm = h G0 (conj g0 z + conj g1)/(dn nrm)
    for k in range(nH):
        h = [C(0)] * k + [C(1)]
        Rn = pmul(pmul(h, G0), [g1.conj(), g0.conj()]); Rd = [x * C(nrm) for x in dn]
        # trace of R over Q(i)(t): work with 2x2 companion matrix; entries are polynomials in t
        e1, e0 = [a, -ac], [C(0), C(1)]                                    # z^2 = e1(t) z + e0(t)
        def red(p):                                                        # p(z) -> (u(t), v(t)) with p = u + v z
            u, v = [C(0)], [C(0)]
            for x in reversed(p):                                          # Horner: (u+vz) z + x
                u, v = padd(pmul(v, e0), [x]), padd(u, pmul(v, e1))
            return u, v
        u1, v1 = red(Rn); u2, v2 = red(Rd)
        # trace((u1+v1 z)/(u2+v2 z)) = trace((u1+v1 z)(u2+v2 z')) / norm(u2+v2 z), z+z' = e1, z z' = -e0
        mul = lambda p, q: pmul(p, q)
        neg = lambda p: [-x for x in p]
        tr = padd(padd([2 * x for x in mul(u1, u2)], mul(e1, padd(mul(u1, v2), mul(v1, u2)))), [-2 * x for x in mul(mul(v1, v2), e0)])
        no = padd(padd(mul(u2, u2), mul(mul(u2, v2), e1)), neg(mul(mul(v2, v2), e0)))
        # cancel common factors by exact Euclid
        j = cancel(tr, no)
        ok(no_zero_in_disc(j.d), "j has no pole in the closed disc")
        for z1 in PTS:
            t = th(z1); z2 = -t / z1
            ok(th(z2) == t and z2.n2() == 1 and not (z2 == z1), "second preimage")
            zs = [z1, z2]; wt = []
            for z in zs:
                d = z * dth(z) / t; ok(d.b == 0 and d.a > 0, "|theta'| = z theta'/theta > 0"); wt.append(g(z).n2() / d.a)
            ok(sum(wt) == nrm, "theta carries nu to |g|^2 m")
            Dv = F(z1) * sum((C(w) * F(z).conj() * pval(h, z) for w, z in zip(wt, zs)), C(0)) / nrm
            ok(Dv == F(z1) * j(t), "definition = F*(j o theta)")
        yield k, j
    # conditional expectation for m:  Pi(z) = E_m(z | theta) = conj(theta'(0)) theta  (step 6 of the printed proof, k = 1)
    if not (a == 0):
        for z1 in PTS:
            t = th(z1); z2 = -t / z1
            v = sum((z / (z * dth(z) / t) for z in (z1, z2)), C(0))
            ok(v == (-a).conj() * t, "E_m(z|theta) = conj(theta'(0)) theta")

def pdeg(p):
    d = len(p) - 1
    while d >= 0 and p[d] == 0: d -= 1
    return d
def pdivmod(p, q):
    p = p[:]; dq = pdeg(q); out = [C(0)] * max(1, len(p))
    while pdeg(p) >= dq and pdeg(p) >= 0:
        k = pdeg(p) - dq; co = p[pdeg(p)] / q[dq]; out[k] = out[k] + co
        for i in range(dq + 1): p[i + k] = p[i + k] - co * q[i]
    return out, p
def cancel(n, d):
    p, q = d[:], n[:]
    while pdeg(q) >= 0: p, q = q, pdivmod(p, q)[1]
    n2, r1 = pdivmod(n, p); d2, r2 = pdivmod(d, p)
    ok(pdeg(r1) < 0 and pdeg(r2) < 0, "exact division")
    lead = d2[pdeg(d2)]
    return Rat([x / lead for x in n2[:max(1, pdeg(n2) + 1)]], [x / lead for x in d2[:pdeg(d2) + 1]])
def no_zero_in_disc(p):
    """Schur-Cohn test in exact arithmetic: True if p has no zero in |z| <= 1."""
    p = p[:pdeg(p) + 1]
    while len(p) > 1:
        if not (p[0].n2() > p[-1].n2()): return False
        q = [p[0].conj() * p[k] - p[-1] * p[len(p) - 1 - k].conj() for k in range(len(p))]
        ok(q[-1] == 0, "Schur step"); p = q[:-1]
        while len(p) > 1 and p[-1] == 0: p = p[:-1]
    return not (p[0] == 0)

show = {}
for a in [C(half), C(Fr(1, 3), half), C(0, Fr(-3, 4))]:
    for b in [None, C(0), C(Fr(1, 3)), C(Fr(-1, 2), Fr(1, 2)), a, C(2), C(1)]:
        for k, j in test_blaschke2(a, b, C(1, 2)): show[(a, b, k)] = j
print("2. theta = z(z-a)/(1-conj(a)z), g = (z-b)/(1-conj(a)z) or 1/(1-conj(a)z):", CHECKS - last, "exact checks passed"); last = CHECKS
j = show[(C(half), C(Fr(1, 3)), 1)]
print("   example a = 1/2, b = 1/3, h = z: j =", j.n, "/", j.d)

# ---------------------------------------------------------------- 3. the range does not determine P
for cc in [C(0), C(half), C(0, 1), C(Fr(3, 5), Fr(4, 5))]:                  # g = (1 + c z)/s, |c| <= 1: F = 1, range H^inf(z^2)
    s2 = 1 + cc.n2()
    for z1 in PTS:
        for m in range(6):
            D = sum((C((1 + cc * z).n2() / 2) * z ** m for z in (z1, -z1)), C(0)) / s2
            S = z1 ** m if m % 2 == 0 else (cc.conj() * z1 ** (m + 1) + cc * z1 ** (m - 1)) * C(1) / s2
            S2 = z1 ** m if m % 2 == 0 else (cc * z1 ** (m + 1) + cc.conj() * z1 ** (m - 1)) / s2
            ok(D == S2, "theta = z^2, g = (1+cz)/s")
print("3. theta = z^2, g = (1+cz)/s, |c| <= 1: F = 1, same range H^inf(z^2), P z^(2l+1) = z^(2l)(conj(c) + c z^2)/(1+|c|^2):", CHECKS - last, "checks"); last = CHECKS

# the measure does not determine F: |z-a| = |1-conj(a)z| on the circle, so nu = |z-a|^2 m/s^2 belongs to F = (z-a)/(1-conj(a)z) and to F = 1
for a in [C(half), C(Fr(1, 3), Fr(-1, 2))]:
    for z1 in PTS:
        w = [(z - a).n2() for z in (z1, -z1)]
        ok(w == [(1 - a.conj() * z).n2() for z in (z1, -z1)], "|z-a| = |1-conj(a)z|")
        D = sum((C(x) * z for x, z in zip(w, (z1, -z1))), C(0)) / sum(w)
        ok(D == (-1) * (a + a.conj() * z1 ** 2) / (1 + a.n2()), "E_nu(z|z^2) is analytic: F = 1 is also admissible for this nu")
print("   the same nu with F = 1 and with F = (z-a)/(1-conj(a)z):", CHECKS - last, "checks"); last = CHECKS

# ---------------------------------------------------------------- 4. negative controls
# (a) g = 1 + c z^3 is not orthogonal to z^2 H^2:  E_nu(z|z^2) = c (z^4 + z^-2)/(1+c^2) (c real) has the frequency -1 in theta
cc = Fr(1, 3); bad = 0
for z1 in PTS:
    w = [(1 + C(cc) * z ** 3).n2() for z in (z1, -z1)]
    D = sum((C(x) * z for x, z in zip(w, (z1, -z1))), C(0)) / sum(w)
    ok(D == C(cc) * (z1 ** 4 + z1 ** (-2)) / (1 + cc * cc), "control (a)"); bad += 1
# (b) the wrong inner factor F = z for g = (z-a)/s: E_nu(conj(z)|z^2) has the frequency -1 in theta
a = C(half)
for z1 in PTS:
    w = [(z - a).n2() for z in (z1, -z1)]
    D = sum((C(x) * z.conj() for x, z in zip(w, (z1, -z1))), C(0)) / sum(w)
    ok(D == (-1) * (a.conj() + a * z1 ** (-2)) / (1 + a.n2()), "control (b)")
print("4. negative controls (g not orthogonal to theta H^2; wrong inner factor): the operator leaves H^inf, as predicted:", CHECKS - last, "checks")
print("ALL", CHECKS, "EXACT CHECKS PASSED")
