"""
Test 2: Theorem 9.2.
(A) d = 3, exact: G(x,t) = int_{R^2} g(x - t y) m(y) dy with g(x) = exp(l1 x1 + l2 x2).  For |a| + b = l >= n the text claims (3.1)
        D = t^{n-l} sum_{|gamma|=n} int (d^gamma g)(x - t y) psi_gamma(y) dy
    with psi_gamma obtained by  d/dx_i: psi -> d_i psi,  d/dt: psi -> (n-l) psi - div(y psi),
    and at order n:  (d/dt)^b (d/dx)^a : gamma = a + beta, |beta| = b, psi_gamma += (b!/beta!) (-y)^beta m.
    Compared as polynomials in (l1,l2) degree by degree (Taylor in lambda), exact rational arithmetic.
(B) periodic, numerical: g_N(x) = N^{-n} cos(2 pi N x), d = 2, with the cut-off chi; sup of ALL derivatives of order <= k of F g_N over a grid
    adapted to N (t = tau/N, geometric), divided by ||g_N||_{W^{n,inf}}; the ratio has to stay bounded for N = 1,2,4,...,2^12.
    G = N^{-n} Re( e^{2 pi i N x} M(2 pi i N t) ),   M(s) = int e^{-s y} m(y) dy.  All derivatives in closed form.
(C) numerical: C^(k): the derivatives of order k of F g at (x,t), t -> 0+ and t -> 0-, for g in C^(n) with g^(n) continuous but nowhere smooth
    (lacunary series g^(n) = sum 2^{-i/2}... cos(2 pi 2^i x)), have the same limit, and the modulus tends to 0.
"""
import sympy as sp, numpy as np, itertools, math, time
t0 = time.time()
y1, y2, l1, l2 = sp.symbols('y1 y2 l1 l2', real=True)

# ---------------------------------------------------------------------------- (A)
def mom2(psi, N):
    """dict (r1,r2)-> int over [-1,1]^2 of y1^r1 y2^r2 psi"""
    P = sp.Poly(sp.expand(psi), y1, y2)
    out = {}
    for r1 in range(N+1):
        for r2 in range(N+1-r1):
            tot = sp.Rational(0)
            for (e1, e2), c in P.terms():
                q1, q2 = e1+r1, e2+r2
                if q1 % 2 == 0 and q2 % 2 == 0: tot += c*sp.Rational(4, (q1+1)*(q2+1))
            out[r1, r2] = tot
    return out
def series_int(psi, N):
    """Taylor polynomial (degree <= N in lambda) of int e^{-(l.y)} psi(y) dy, as dict"""
    mu = mom2(psi, N)
    return {(r1, r2): sp.Integer(-1)**(r1+r2)*v/(sp.factorial(r1)*sp.factorial(r2)) for (r1, r2), v in mu.items()}
p = 6
m = (1-y1**2)**p*(1-y2**2)**p*(1+y1/2+y2/3+y1*y2/5)
m = sp.expand(m/sp.integrate(sp.integrate(m, (y1, -1, 1)), (y2, -1, 1)))
NS = 7
Mser = series_int(m, NS+8)
okA = True; cnt = 0
for n in (1, 2):
    for l in range(n, n+3):
        for b in range(0, l+1):
            for a1 in range(0, l-b+1):
                a2 = l-b-a1
                # order n first with as many t-derivatives as possible, then the rest
                b0 = min(b, n); r = n-b0
                a01 = min(a1, r); a02 = r-a01
                psis = {}
                for be1 in range(b0+1):
                    be2 = b0-be1
                    g = (a01+be1, a02+be2)
                    psis[g] = psis.get(g, 0) + sp.binomial(b0, be1)*(-y1)**be1*(-y2)**be2*m
                ll = n
                for op in ['1']*(a1-a01)+['2']*(a2-a02)+['t']*(b-b0):
                    new = {}
                    for g, psi in psis.items():
                        if op == '1': q = sp.diff(psi, y1)
                        elif op == '2': q = sp.diff(psi, y2)
                        else: q = (n-ll)*psi - sp.diff(y1*psi, y1) - sp.diff(y2*psi, y2)
                        new[g] = sp.expand(q)
                    psis = new; ll += 1
                assert ll == l
                # lhs at x=0, t=1:  l1^a1 l2^a2 (d/dt)^b M(t lambda)|_{t=1};  M(t lam) = sum M_r t^{|r|} lam^r
                lhs = {}
                for (r1, r2), v in Mser.items():
                    R = r1+r2
                    if R >= b:
                        c = v*sp.ff(R, b)
                        lhs[(r1+a1, r2+a2)] = lhs.get((r1+a1, r2+a2), 0) + c
                rhs = {}
                for (g1, g2), psi in psis.items():
                    if psi == 0: continue
                    for (r1, r2), v in series_int(psi, NS).items():
                        rhs[(r1+g1, r2+g2)] = rhs.get((r1+g1, r2+g2), 0) + v
                for deg1 in range(NS+n+1):
                    for deg2 in range(NS+n+1-deg1):
                        if deg1+deg2 <= NS+n:
                            if sp.nsimplify(lhs.get((deg1, deg2), 0) - rhs.get((deg1, deg2), 0)) != 0:
                                okA = False; print("FAIL A", n, l, a1, a2, b, deg1, deg2)
                cnt += 1
print(f"(A) d=3, (3.1) with div(y psi), {cnt} derivatives, n=1,2, n<=l<=n+2, all monomials of degree <= n+{NS} in lambda, exact:", "OK" if okA else "FAIL", f"[{time.time()-t0:.1f}s]", flush=True)

# ---------------------------------------------------------------------------- (B)
# smooth bump by quadrature: m(y) = c exp(-1/(1-y^2)) (1 + y/2)
yy, ww = np.polynomial.legendre.leggauss(2000)
mm = np.exp(-1/(1-yy**2))*(1+yy/2); mm /= (ww*mm).sum()
SMAX = 1200.0                          # 2000 Gauss nodes resolve e^{-i sigma y} for |sigma| <= SMAX; |M^{(b)}(i sigma)| <= C exp(-sqrt(sigma)) ...
def Mder(b, s):                        # d^b/ds^b int e^{-s y} m dy at purely imaginary s = i sigma
    s = np.atleast_1d(s)               # ... so the value is set to 0 for |sigma| > SMAX (checked below against 6000 nodes)
    return np.array([(ww*mm*(-yy)**b*np.exp(-1j*si*yy)).sum() if abs(si) <= SMAX else 0.0 for si in s])
def _check_tail():
    y3, w3 = np.polynomial.legendre.leggauss(6000); m3 = np.exp(-1/(1-y3**2))*(1+y3/2); m3 /= (w3*m3).sum()
    worst = 0
    for sg in (1200., 1700., 2500., 3500., 4500.):
        for b in range(5): worst = max(worst, abs((w3*m3*(-y3)**b*np.exp(-1j*sg*y3)).sum()))
    a = max(abs((w3*m3*(-y3)**b*np.exp(-1j*sg*y3)).sum() - (ww*mm*(-yy)**b*np.exp(-1j*sg*yy)).sum()) for b in range(5) for sg in (1., 10., 100., 700., 1200.))
    print(f"    tail check: |M^(b)(i sigma)| for sigma in [1200,4500], 6000 nodes: <= {worst:.1e}; 2000 against 6000 nodes for sigma <= 1200: {a:.1e}")
# chi: smooth, 1 for |t|<=1/4, 0 for |t|>=0.45, derivatives by sympy up to order KM
T = sp.symbols('T')
KM = 5
u = (T-sp.Rational(1, 4))/sp.Rational(1, 5)
chi_expr = sp.exp(-1/(1-u))/(sp.exp(-1/(1-u))+sp.exp(-1/u))
chi_d = [sp.lambdify(T, sp.diff(chi_expr, T, i), 'numpy') for i in range(KM+1)]
def chi(i, t):
    a = np.abs(t); out = np.zeros_like(a)
    if i == 0: out[a <= 0.25] = 1
    mid = (a > 0.2505) & (a < 0.4495)
    out[mid] = chi_d[i](a[mid])*(np.sign(t[mid])**i)
    return out
def all_derivs_ratio(k, j, N):
    n = k-j
    tau = np.concatenate([np.geomspace(1e-6, 3, 90)/N, np.linspace(3/N, 0.4499, 160)]); tau = tau[tau < 0.4499]
    tt = np.concatenate([-tau[::-1], tau])
    om = 2*np.pi*N
    Mb = [Mder(b, om*tt)*(1j*om)**b for b in range(k+1)]       # d_t^b M(i om t)
    norm_g = max(om**r*N**(-n) for r in range(n+1))
    best = 0
    for l in range(k+1):
        for b in range(l+1):
            a = l-b
            tot = np.zeros(len(tt), complex)
            # d_t^b [chi(t) t^j/j! M(i om t)]
            for c1 in range(b+1):
                for c2 in range(b-c1+1):
                    c3 = b-c1-c2
                    if c2 > j: continue
                    coef = math.factorial(b)/(math.factorial(c1)*math.factorial(c2)*math.factorial(c3))
                    tot += coef*chi(c1, tt)*tt**(j-c2)/math.factorial(j-c2)*Mb[c3]
            val = N**(-n)*om**a*np.abs(tot)                    # sup over x of |Re(e^{i om x} z)| = |z|
            best = max(best, val.max())
    return best/norm_g
_check_tail()
print("(B) sup_{order<=k} |D F g_N| / ||g_N||_{W^{n,inf}},  g_N = N^-n cos(2 pi N x), N = 2^0..2^12:")
for k in range(1, 5):
    for j in range(k):
        r = [all_derivs_ratio(k, j, 2**e) for e in range(0, 13, 2)]
        print(f"    k={k} j={j}: " + "  ".join(f"{v:9.3g}" for v in r), flush=True)
print(f"    [{time.time()-t0:.1f}s]")

# ---------------------------------------------------------------------------- (C)
def Dk(k, j, a, b, x, t, L=34):
    """derivative d_x^a d_t^b (a+b=k) of t^j/j! G at (x,t), g^(n) = sum_{i<L} (i+1)^-2 cos(2 pi 2^i x)  (continuous, in C^(n))"""
    n = k-j; tot = 0
    for i in range(L):
        om = 2*np.pi*2.0**i
        # g = Re( c e^{i om x} ), g^(n) coefficient (i+1)^-2  => c = (i+1)^-2 / (i om)^n
        s = 0
        for c2 in range(min(b, j)+1):
            c3 = b-c2
            coef = math.comb(b, c2)*t**(j-c2)/math.factorial(j-c2)
            s += coef*(1j*om)**(a+c3-n)*Mder(c3, np.array([om*t]))[0]
        tot += ((i+1.0)**-2*np.exp(1j*om*x)*s).real
    return tot
print("(C) g^(n)(x) = sum (i+1)^-2 cos(2 pi 2^i x): D^k F g at (x0,t), t = +-2^-e; oscillation must tend to 0 (slowly: modulus of continuity ~ 1/log)")
x0 = 0.3137
for k, j in ((1, 0), (2, 1), (3, 1), (3, 2)):
    rows = []
    for e in (4, 10, 16, 22, 28):
        vals = []
        for b in range(k+1):
            vp, vm = Dk(k, j, k-b, b, x0, 2.0**-e), Dk(k, j, k-b, b, x0, -2.0**-e)
            vals.append((vp, vm))
        rows.append(max(abs(p-q) for p, q in vals))
    print(f"    k={k} j={j}: max_b |D(x0,+t)-D(x0,-t)| for t=2^-4,2^-10,...,2^-28: " + "  ".join(f"{v:8.2e}" for v in rows), flush=True)
print(f"done [{time.time()-t0:.1f}s]")
