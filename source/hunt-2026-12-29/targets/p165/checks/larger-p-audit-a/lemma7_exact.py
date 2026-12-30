"""Audit A, own exact check of Lemma 7 (written without looking at check_exponents.py again).

Everything is written as an exponent of Lambda (not of E), as an affine function of the small
number q = delta:  value = v0(p) + v1(p)*q  at the vertices of the parameter region.
The region is polygonal for fixed p, all exponents are affine in the free parameters,
so the extreme values are attained at the vertices.

Free parameters
  long cells (i>=1):  D' = log_L d_{i-1} in [15/8 e , (p+3)/2 e + 40 q],  D = log_L d_i in [D', D'+q]
  short cells (i=0):  mu = log_L m in [-q, 2e/(p+3)],  xi = log_L 2^j in [0, e - (p+3)/2 mu]
"""
import sympy as sp
from sympy import Rational as Q

p, q = sp.symbols('p q')


def region(e, nu_mode):
    """yield (name, target - value) for all conditions at all vertices, as expressions in p, q."""
    ep = (p - 5) / (2 * (p - 1))
    rho = -e - 10 * q
    S = (3 * p + 5) / 4 * e + 60 * q
    nmax = 1 - 2 * q
    r0 = -2 / (p - 1)
    nu = ep - 1 if nu_mode == 'true' else e - 1   # E^{1-lambda} = Lambda^{e-1}
    a = (p - 1) / (p + 1)
    h = 2 / (p + 1)

    def B(d, n):
        # sum of M^{3/2} Yhat^{1/2},  M = d^a e_c^h + r0 d,  Yhat = e_c + nu d^2, sum of e_c <= E
        return [Q(3, 2) * a * d + (1 - (Q(3, 2) * h + Q(1, 2))) * n + (Q(3, 2) * h + Q(1, 2)) * e,
                Q(3, 2) * a * d + (nu + 2 * d) / 2 + (1 - Q(3, 2) * h) * n + Q(3, 2) * h * e,
                Q(3, 2) * (r0 + d) + Q(1, 2) * n + Q(1, 2) * e,
                Q(3, 2) * (r0 + d) + (nu + 2 * d) / 2 + n]

    def N(d, n):
        # (1/d) * sum M * nu d^2
        return [nu + d + a * d + (1 - h) * n + h * e, nu + d + r0 + d + n]

    out = []
    # ---------------- long cells
    lo = Q(15, 8) * e
    hi = (p + 3) / 2 * e + 40 * q
    for nm, Dp in (('short end', lo), ('long end', hi)):
        n = Q(3, 2) * e + S - (p + 2) / 2 * rho - Q(5, 2) * Dp
        out.append((f'(5.2)<=nmax/2 [{nm}]', nmax - n))
        for nn, nm2 in ((n, 'n=max'), (sp.Integer(0), 'n=1')):
            for k, b in enumerate(B(Dp + q, nn), 1):
                out.append((f'(5.7) B{k} [{nm},{nm2}]', S - 6 * q - b))
            for k, b in enumerate(B(Dp, nn), 1):
                out.append((f'(5.7) B{k}/d^2, d=d_(i-1) [{nm},{nm2}]', -6 * q - (b - 2 * Dp)))
            for k, b in enumerate(B(Dp + q, nn), 1):
                out.append((f'(5.7) B{k}/d^2, d=d_i max [{nm},{nm2}]', -6 * q - (b - 2 * (Dp + q))))
            for k, b in enumerate(N(Dp + q, nn), 1):
                out.append((f'(5.7) N{k} [{nm},{nm2}]', -6 * q - b))
    # ---------------- short cells
    top = 2 * e / (p + 3)
    V = [('m min, j=0', -q, sp.Integer(0)),
         ('m min, j max', -q, e + (p + 3) / 2 * q),
         ('m max, j=0', top, sp.Integer(0))]
    d0 = Q(15, 8) * e
    for nm, mu, xi in V:
        n = e + S + Q(3, 2) * xi + (p - 5) / 2 * mu
        out.append((f'(5.5)<=nmax/2 [{nm}]', nmax - n))
        gain = xi + (9 - p) / 2 * mu
        for nn, nm2 in ((n, 'n=max'), (sp.Integer(0), 'n=1')):
            for k, b in enumerate(B(d0, nn), 1):
                out.append((f'(5.8) B{k} [{nm},{nm2}]', gain + S - 6 * q - b))
                out.append((f'(5.8) B{k}/d0^2 [{nm},{nm2}]', gain - 6 * q - (b - 2 * d0)))
            for k, b in enumerate(N(d0, nn), 1):
                out.append((f'(5.8) N{k} [{nm},{nm2}]', gain - 6 * q - b))
    # ---------------- (d) and scales
    out.append(('(d) S E^{2(p-1)/(p+3)} <= L^{1-3q}', 1 - 3 * q - S - 2 * (p - 1) / (p + 3) * e))
    out.append(('d_{I0} <= L^{1/2}', Q(1, 2) - (p + 3) / 2 * e - 41 * q))
    out.append(('nu d_{I0}^2 <= E', e - nu - 2 * ((p + 3) / 2 * e + 41 * q)))
    out.append(('Step 2: d^a E^h << rho d (i=I0)', rho - q - (-(h) * hi + h * e)))
    out.append(('Step 2: r0 << rho', rho - q - r0))
    out.append(('Step 3: tau_i <= S L^{-5q}', S - 5 * q - (Q(3, 2) * hi + rho / 2 - e / 2)))
    out.append(('Step 3: rho E (d/d\')^{1/2} <= L^{-9q}', -9 * q - (rho + e + q / 2)))
    out.append(('Step 3: rho^{(p+1)/2} d\' >> r0^{(p+1)/2} d', (p + 1) / 2 * (rho - r0) - q))
    out.append(('Step 3: d^-2 E << rho d\' ', rho + lo + 2 * lo - e))
    out.append(('Step 4: d0^-1 E^{2(p-1)/(p+3)} << 1/r_m', Q(15, 8) * e - 2 * (p - 1) / (p + 3) * e - Q(5, 2) * q))
    out.append(('Step 4: nu d0^2 << L^{-5q}', -5 * q - (nu + 2 * Q(15, 8) * e)))
    return out


def sign_on(expr, lo, hi):
    """exact: expr rational function in p without poles in [lo,hi]. returns 'pos','nonneg','zero' or 'neg'."""
    expr = sp.together(sp.simplify(expr))
    if expr == 0:
        return 'zero'
    num, den = sp.fraction(expr)
    num = sp.Poly(sp.expand(num), p)
    den = sp.Poly(sp.expand(den), p)
    if den.degree() > 0:
        assert den.count_roots(lo, hi) == 0
    mid = (lo + hi) / 2
    s = expr.subs(p, mid)
    r = num.count_roots(lo, hi) if num.degree() > 0 else 0
    if r == 0:
        return 'pos' if s > 0 else 'neg'
    # allow roots at the end points only
    rl = 1 if num.eval(lo) == 0 else 0
    rh = 1 if num.eval(hi) == 0 else 0
    if r == rl + rh and s > 0:
        return 'nonneg'
    return 'neg'


def run(nu_mode):
    print('==== nu mode:', nu_mode)
    best = None
    for (lo, hi, e) in ((Q(5), Q(21, 4), Q(1, 34)), (Q(21, 4), Q(6), (p - 5) / (2 * (p - 1)))):
        rows = region(e, nu_mode)
        for name, ex in rows:
            ex = sp.expand(sp.simplify(ex))
            v0 = sp.simplify(ex.subs(q, 0))
            v1 = sp.simplify(sp.diff(ex, q))
            assert sp.simplify(ex - v0 - v1 * q) == 0
            s0 = sign_on(v0, lo, hi)
            s1 = sign_on(v1, lo, hi)
            ok = s0 == 'pos' or (s0 in ('zero', 'nonneg') and s1 == 'pos')
            # the only non-strict condition: tau_i <= S L^{-5 delta} is an identity for d' = E^{(p+3)/2} L^{40 delta}
            equality = name.startswith('Step 3: tau_i') and s0 == s1 == 'zero'
            ok = ok or equality
            # largest admissible delta: min over p of v0/(-v1) where v1<0 ; sampled exactly at rational points
            dmax = None
            for kk in range(0, 61):
                pp = lo + (hi - lo) * Q(kk, 60)
                a0, a1 = v0.subs(p, pp), v1.subs(p, pp) if v1.free_symbols else v1
                if a1 < 0:
                    c = a0 / (-a1)
                    if dmax is None or c < dmax:
                        dmax = c
            if (not ok) or s0 != 'pos' or (dmax is not None and dmax < Q(1, 2000)):
                print(f'  p in [{lo},{hi}] {name:48s} m0:{s0:7s} min m0~{float(min(v0.subs(p, lo + (hi-lo)*Q(kk,20)) for kk in range(21))):.5f}'
                      f' m1:{s1:7s} m1 in [{float(v1.subs(p,lo)):.1f},{float(v1.subs(p,hi)):.1f}] dmax~{float(dmax) if dmax is not None else None}  {"OK (equality; not a strict condition)" if equality else "OK" if ok else "*** FAIL ***"}')
            if dmax is not None and (best is None or dmax < best[0]):
                best = (dmax, name, lo, hi)
        print('  number of conditions checked on this p-interval:', len(rows))
    print('  smallest delta threshold (sampled in p):', float(best[0]), best[1:])


run('bound')
run('true')
