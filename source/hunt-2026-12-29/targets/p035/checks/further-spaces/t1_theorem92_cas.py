"""
Test 1 (exact, sympy): Theorem 9.2 of NOTE-DUNFORD-PETTIS-FURTHER-SPACES for d = 2, all 0 <= j < k <= KMAX.

F g (x,t) = t^j/j! * G(x,t)   (near t = 0, chi = 1),  G(x,t) = int g(x - t y) m(y) dy,  n = k - j.

m is a polynomial bump on [-1,1], NOT even, int m = 1, smooth enough for all derivatives used.

(A) The formulas for the derivatives of H, and (3.1) with the recursion
        d/dx :  psi -> psi'                 (power t^{n-l} -> t^{n-l-1})
        d/dt :  psi -> (n-l) psi - (y psi)' (power t^{n-l} -> t^{n-l-1})
    are tested on g(x) = exp(lam x): then d_x^a d_t^b G = lam^{a+b} e^{lam x} M^{(b)}(lam t), M(s) = int e^{-s y} m(y) dy,
    and (3.1) says   s^{l-n} M^{(b)}(s) = int e^{-s y} psi_{a,b}(y) dy,  l = a+b >= n.
    Compared as power series in s (moments), exactly, up to order NSER.   (By superposition of exponentials this is
    equivalent to the identity for all g.)

(B) Homogeneous worst case g(x) = x_+^n  (g^{(n)} = n! 1_{x>0}, a jump: exactly the class C^{n-1,1}).
    Then G is homogeneous of degree n in (x,t), polynomial in each of the sectors
        x > |t|,  -|t| < x < |t| (t > 0 and t < 0 separately),  x < -|t| .
    Checked exactly:
      (B1) all partial derivatives of order <= k-1 of F g agree on the common boundary rays of the sectors and on t = 0
           (so F g is C^{k-1}; it is homogeneous of degree k, so the derivatives of order k are homogeneous of degree 0),
      (B2) the derivatives of order k are bounded: sup over the sectors of the polynomials in s = x/t (or t/x),
      (B3) d_t^j F g (x,0) = g(x), and every single term t^{j-i} D^{(l-i)} G with i<j vanishes at t = 0 for l<k.
"""
import sympy as sp, itertools, sys, time
x, t, y, s, lam = sp.symbols('x t y s lambda', real=True)
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5
NSER = 14
t0 = time.time()

def bump(p):
    w = (1 - y**2)**p * (1 + y/2 + y**3/3)          # not even
    return sp.expand(w / sp.integrate(w, (y, -1, 1)))

def moments(psi, N):
    psi = sp.Poly(sp.expand(psi), y)
    out = []
    for r in range(N):
        tot = sp.Rational(0)
        for (e,), c in psi.terms():
            q = e + r
            if q % 2 == 0: tot += c*sp.Rational(2, q+1)
        out.append(tot)
    return out          # int y^r psi dy

ok_all = True
# ---------------------------------------------------------------- (A)
cntA = 0
for k in range(1, KMAX+1):
    m = bump(KMAX+3)
    for j in range(0, k):
        n = k - j
        mm = moments(m, NSER + 2*KMAX + 4)
        # M(s) = sum_r (-1)^r mm[r] s^r / r!
        def Mder(b, r):   # coefficient of s^r in M^{(b)}
            R = r + b
            return sp.Integer(-1)**R * mm[R] / sp.factorial(r)     # d^b/ds^b s^R/R! = s^{R-b}/(R-b)!
        for l in range(n, k+1):
            for b in range(0, l+1):
                a = l - b
                # construct psi_{a,b}: start with order n: b0 = min(b,n) t-derivatives, a0 = n-b0 x-derivatives, then the rest
                for order in (0, 1):
                    if order == 0:   # t-derivatives first
                        b0 = min(b, n); a0 = n - b0
                    else:            # x-derivatives first
                        a0 = min(a, n); b0 = n - a0
                    psi = (-y)**b0 * m
                    ll = n
                    rest = ['t']*(b-b0) + ['x']*(a-a0) if order == 0 else ['x']*(a-a0) + ['t']*(b-b0)
                    for op in rest:
                        if op == 'x': psi = sp.diff(psi, y)
                        else:         psi = (n-ll)*psi - sp.diff(y*psi, y)
                        psi = sp.expand(psi); ll += 1
                    assert ll == l
                    mu = moments(psi, NSER)
                    for r in range(NSER):
                        rhs = sp.Integer(-1)**r * mu[r]/sp.factorial(r)            # coefficient of s^r of int e^{-sy} psi
                        # lhs = s^{l-n} M^{(b)}(s)
                        lhs = Mder(b, r-(l-n)) if r >= l-n else 0
                        if sp.simplify(lhs - rhs) != 0:
                            ok_all = False; print("FAIL A", k, j, l, a, b, order, r)
                    cntA += 1
print(f"(A) identity (3.1) and the recursion: {cntA} derivatives (k<={KMAX}, all j<k, n<=l<=k, two orders of differentiation), "
      f"{NSER} Taylor coefficients each, exact:", "OK" if ok_all else "FAIL", f"[{time.time()-t0:.1f}s]")

# ---------------------------------------------------------------- (B)
okB = True
for k in range(1, KMAX+1):
    m = bump(KMAX+3)
    mom = moments(m, KMAX+1)
    for j in range(0, k):
        n = k - j
        # sectors: R: x>|t| ; L: x<-|t| ; Up: t>0,|x|<t ; Dn: t<0,|x|<-t
        P = sum(sp.binomial(n, i)*x**(n-i)*(-t)**i*mom[i] for i in range(n+1))
        # t>0: x-ty>0 iff y<x/t:  G = t^n int_{-1}^{s}(s-y)^n m dy, s = x/t
        Phi_up = sp.integrate(sp.expand((s-y)**n*m), (y, -1, s))
        Phi_dn = sp.integrate(sp.expand((s-y)**n*m), (y, s, 1))       # t<0: x-ty>0 iff y > x/t;   (x-ty)^n = t^n (s-y)^n
        G = {'R': sp.expand(P), 'L': sp.Integer(0),
             'Up': sp.expand(sp.expand(Phi_up).subs(s, x/t)*t**n), 'Dn': sp.expand(sp.expand(Phi_dn).subs(s, x/t)*t**n)}
        F = {key: sp.expand(t**j/sp.factorial(j)*v) for key, v in G.items()}
        mx = 0
        for l in range(0, k+1):
            for b in range(0, l+1):
                a = l - b
                D = {key: sp.diff(v, x, a, t, b) if v != 0 else sp.Integer(0) for key, v in F.items()}
                D = {key: sp.expand(v) for key, v in D.items()}
                if l < k:
                    # (B1) continuity across the rays x = t, x = -t (t>0 and t<0); inside R and L the function is polynomial (also across t=0)
                    tests = [D['R'].subs(x, t) - D['Up'].subs(x, t), D['L'] - D['Up'].subs(x, -t),
                             D['R'].subs(x, -t) - D['Dn'].subs(x, -t), D['L'] - D['Dn'].subs(x, t)]
                    if any(sp.simplify(q) != 0 for q in tests):
                        okB = False; print("FAIL B1", k, j, l, a, b)
                else:
                    # (B2) bounded: homogeneous of degree 0
                    for key in ('Up', 'Dn'):
                        q = sp.simplify(D[key].subs(x, s*t)); q = sp.expand(q)
                        if q.has(t): okB = False; print("FAIL B2 homog", k, j, a, b, key, q)
                        if q != 0:
                            f = sp.lambdify(s, q, 'math'); mx = max(mx, max(abs(f(-1 + 2*i/400)) for i in range(401)))
                    q = sp.expand(sp.simplify(D['R'].subs(t, s*x)))
                    if q.has(x): okB = False; print("FAIL B2 homog R", k, j, a, b)
                    if q != 0:
                        f = sp.lambdify(s, q, 'math'); mx = max(mx, max(abs(f(-1 + 2*i/400)) for i in range(401)))
        # (B3)
        left = sp.diff(F['R'], t, j).subs(t, 0)
        if sp.expand(left - x**n) != 0 or sp.diff(F['L'], t, j) != 0: okB = False; print("FAIL B3", k, j)
        for l in range(0, k):
            for i in range(0, min(j, l)+1):
                if i < j:
                    for b in range(0, l-i+1):
                        a = l - i - b
                        for key in G:
                            term = sp.expand(t**(j-i)*sp.diff(G[key], x, a, t, b)) if G[key] != 0 else sp.Integer(0)
                            if key in ('R',):
                                if term != 0 and sp.expand(term.subs(t, 0)) != 0: okB = False; print("FAIL B3 term R", k, j, l, i, a, b)
                            elif term != 0:
                                q = sp.expand(sp.simplify(term.subs(x, s*t)/t**(k-l)))      # must be t^{k-l} * bounded function of s
                                if q.has(t): okB = False; print("FAIL B3 term", k, j, l, i, a, b, key)
        print(f"(B) k={k} j={j} n={n}: C^(k-1) across all rays, derivatives of order k homogeneous of degree 0, "
              f"max |D^k Fg| = {float(mx):.4g}, ratio to |g^(n)|=n!: {float(mx/sp.factorial(n)):.4g}", "OK" if okB else "FAIL", f"[{time.time()-t0:.1f}s]", flush=True)
print("ALL OK" if (ok_all and okB) else "SOME TEST FAILED")
