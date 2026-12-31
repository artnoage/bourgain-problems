"""Independent recomputation of the table for Phi_3, Phi_4, Phi_5 in Section 8.4, from (6.4), (6.5), (6.14) only.
monomial m1^-p1 m2^-p2 l1^-q1 l2^-q2 ;  delta(L) = (1/2pi) int_0^1 [PP mono](l=m=(L+log xi, L+log(1-xi))) d xi ;
solve P(L+2 pi i)-P(L)=delta(L) as a series in 1/L."""
import sympy as sp, itertools
pi, I = sp.pi, sp.I
z = sp.Symbol('z')                 # z = 1/L
a, b = sp.symbols('a b')           # a = log xi, b = log(1-xi)
N = 7                              # keep up to z^7 in delta (P up to z^6)

# moments  int_0^1 log^i(xi) log^j(1-xi) dxi  via Beta derivatives
x, y = sp.symbols('x y')
def moment(i, j, cache={}):
    if (i, j) in cache: return cache[(i, j)]
    # B(1+x,1+y)=Gamma(1+x)Gamma(1+y)/Gamma(2+x+y); expand via zeta values: log Gamma(1+x) = -g x + sum_{k>=2} zeta(k)(-x)^k/k
    n = i + j
    eps = sp.Symbol('eps')
    def lg1(u): return -sp.EulerGamma*u + sum(sp.zeta(k)*(-u)**k/k for k in range(2, n+2))
    X, Y = eps*x, eps*y
    logB = lg1(X) + lg1(Y) - lg1(X+Y)
    # Gamma(2+w)=(1+w)Gamma(1+w)
    ser = sp.series(sp.exp(sp.expand(logB)), eps, 0, n+1).removeO()
    ser = sp.expand(sp.series(ser*sum((-(X+Y))**k for k in range(n+1)), eps, 0, n+1).removeO())
    c = sp.Poly(sp.expand(ser.coeff(eps, n)), x, y).coeff_monomial(x**i*y**j) if n > 0 else sp.Integer(1)
    cache[(i, j)] = sp.simplify(c*sp.factorial(i)*sp.factorial(j))
    return cache[(i, j)]
assert sp.simplify(moment(2, 0) - 2) == 0 and sp.simplify(moment(1, 1) - (2 - pi**2/6)) == 0 and moment(1, 0) == -1

def shifted(p, base):
    """(L + base)^-p as polynomial in z up to z^N"""
    # (1/z + c)^-p = z^p (1+c z)^-p
    return sum(sp.binomial(-p, k)*base**k*z**(p+k) for k in range(0, N+1-p)) if p > 0 else sp.Integer(1)

def delta(p1, p2, q1, q2):
    # words: S(ABab - 1 + b - Aab + A - ABb);  S: l2 -> l2 + i pi, m2 -> m2 - i pi ; A,B,a,b shift by 2 pi i
    words = [(+1, 1, 1, 1, 1), (-1, 0, 0, 0, 0), (+1, 0, 0, 0, 1), (-1, 1, 0, 1, 1), (+1, 1, 0, 0, 0), (-1, 1, 1, 0, 1)]   # (sign, A, B, a, b)
    tot = 0
    for sg, A, B, aa, bb in words:
        l1 = a + 2*pi*I*A; l2 = b + I*pi + 2*pi*I*B; m1 = a + 2*pi*I*aa; m2 = b - I*pi + 2*pi*I*bb
        e = sp.expand(sp.expand(shifted(p1, m1)*shifted(p2, m2))*sp.expand(shifted(q1, l1)*shifted(q2, l2)))
        tot += sg*e
    tot = sp.expand(tot)
    out = {}
    for k in range(1, N+1):
        c = sp.Poly(tot.coeff(z, k), a, b) if tot.coeff(z, k) != 0 else None
        out[k] = sp.simplify(sum(co*moment(i, j) for (i, j), co in c.terms())/(2*pi)) if c is not None else sp.Integer(0)
    return out

def solveP(d):
    """P = sum Phi_k z^k, P(L+2 pi i)-P(L) = delta; (L+c)^-k - L^-k = sum_{j>=1} binom(-k,j) c^j z^{k+j}"""
    c = 2*pi*I; Phi = {}
    assert sp.simplify(d[1]) == 0
    for n in range(2, N+1):        # coefficient of z^n: sum_{k=1}^{n-1} Phi_k binom(-k,n-k) c^(n-k) = d[n]
        known = sum(Phi[k]*sp.binomial(-k, n-k)*c**(n-k) for k in Phi)
        Phi[n-1] = sp.simplify((d[n] - known)/(sp.binomial(-(n-1), 1)*c))
    return Phi

R = sp.Rational
text = {
 3: {(0,1,1,0): I/3},
 4: {(0,1,1,0): -pi/2+I, (0,1,1,1): I/4, (0,1,2,0): I/2, (0,2,1,0): I/2, (1,1,1,0): I/4},
 5: {(0,1,1,0): -2*pi-7*I*pi**2/15+4*I, (0,1,1,1): -2*pi/5+I, (0,1,2,0): -4*pi/5+2*I, (0,2,1,0): -6*pi/5+2*I, (1,1,1,0): -3*pi/5+I,
     (0,1,1,2): I/5, (0,1,2,1): 2*I/5, (0,1,3,0): 3*I/5, (0,2,1,1): 2*I/5, (0,2,2,0): 4*I/5, (0,3,1,0): 3*I/5, (1,1,2,0): 2*I/5, (1,2,1,0): 2*I/5, (2,1,1,0): I/5}}

def tab(k, e):
    """value according to the text: listed, conjugate partner (exponents (q,p) interchanged), or 0"""
    if e in text[k]: return text[k][e]
    sw = (e[2], e[3], e[0], e[1])
    if sw in text[k]: return sp.conjugate(text[k][sw])
    return sp.Integer(0)

bad = 0; cnt = 0
for tot in range(2, 5):
    for e in itertools.product(range(0, tot+1), repeat=4):
        if sum(e) != tot or e[0]+e[1] == 0 or e[2]+e[3] == 0: continue
        Phi = solveP(delta(*e))
        assert sp.simplify(Phi[1]) == 0 and sp.simplify(Phi[2]) == 0, (e, Phi)
        for k in (3, 4, 5):
            cnt += 1
            diff = sp.simplify(sp.expand(Phi[k] - tab(k, e)))
            if diff != 0:
                bad += 1; print("DIFFERENT", e, k, sp.simplify(Phi[k]), tab(k, e))
print("compared", cnt, "entries (all monomials of total degree 2,3,4 with at least one m and one l); mismatches:", bad)
