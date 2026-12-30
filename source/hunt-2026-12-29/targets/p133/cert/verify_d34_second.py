#!/usr/bin/env python3
"""Second, independent verification of certificate_d34.json.  Run: python3 verify_d34_second.py
All bounds are proved in METHOD_d34_second.md ("Lemma n" below refers to that file).

A piecewise polynomial U with integer coefficients is produced by any means (Section 3, NOT trusted).
Its defect D = U'' + (d-1)U'/r - U + f(U) is bounded by EXACT integer arithmetic, and the error
e = u_beta - U is propagated by the weighted energy E^2 = e'^2 + omega^2 e^2 (Sections 1, 2, 4: trusted).
Only Python integers and fractions are used: the integer x stands for the real number x/S, S = 2^B
(one unit = 1/S), and every bound is rounded outwards."""
import json, os, time
from fractions import Fraction as Fr
from math import comb, factorial, isqrt
from multiprocessing import Pool
from operator import mul

if not __debug__:
    raise SystemExit('the checks are assert statements: do not use python -O')
B = 200
S = 1 << B
ETA = S >> 30                                    # a-priori bound for |u - U|, verified on every step

# ------------------------------------------------ 1. exact and outward rounded tools (Lemma 6)
def cd(a, b):                                    # ceil(a/b), b > 0
    return -(-a // b)

def cbrt(n):                                     # floor of the cube root of n >= 0
    x = 1 << cd(n.bit_length(), 3)
    while n and (y := (2*x + n // (x*x)) // 3) < x:
        x = y
    x = x if n else 0
    assert x**3 <= n < (x + 1)**3
    return x

def pw(d, x, up):                                # lower (up=0) / upper (up=1) bound of x^(p-1), x >= 0
    return x if d == 4 else cbrt(x**4 // S) + up

def exp_up(x):                                   # upper bound of exp(x), 0 <= x <= 20
    assert 0 <= x <= 20*S
    t = s = S
    for n in range(1, 61):
        t = cd(t*x, n*S)
        s += t
    return s + t

def polymul(a, b):                               # exact product of two integer polynomials
    la, lb, br = len(a), len(b), b[::-1]
    return [sum(map(mul, a[max(0, k-lb+1):k+1], br[max(0, lb-1-k):])) for k in range(la+lb-1)]

def bounds(g):                                   # low <= sgn(g_0)*g(t) <= up for 0 <= t <= 1
    a = g if g[0] > 0 else [-x for x in g]
    return a[0] + sum(x for x in a[1:] if x < 0), a[0] + sum(x for x in a[1:] if x > 0)

# ------------------------------------------------ 2. rigorous verification of one step
def defect(d, c, h, v, g, G):
    """U = t^v g(t), r = c + h t^m, 0 <= t <= 1, m = max(v,1): upper bound of |D| (Lemmas 2 and 3)"""
    m, w, sg, (low, up) = max(v, 1), v*(d + 4)//d, 1 if g[0] > 0 else -1, bounds(g)
    assert low > 0 and v in ((0, 3) if d == 3 else (0, 1))
    assert (c > 0 and c + h > 0) or (c == 0 and v == 0 and h > 0)
    sq, A, at = polymul(g, g), [0]*v + g, lambda L, i: L[i] if 0 <= i < len(L) else 0
    F = [0]*w + ([sg*x for x in sq] if d == 4 else [sg*S*x for x in G])          # unit S^-2
    X = [at(F, j) - S*at(A, j) for j in range(max(len(F), len(A)))]              # F - U
    k2, S3, total = m*m*h*h, S**3, 0
    for n in range(len(X) + 3*m):                                                # R_n in unit S^-5
        R = c*(n*(n-m)*S3*at(A, n) + k2*at(X, n-2*m)) \
            + h*((n-m)*(n + (d-3)*m)*S3*at(A, n-m) + k2*at(X, n-3*m))
        assert R == 0 or n >= (2*m if c else 3)
        total += abs(R)
    D = cd(total, S*k2*(min(c, c+h) if c else h))
    if d == 3:                                                                   # + theta of Lemma 3
        assert G[0] == cbrt(abs(g[0])**7 // S**4)
        eps = sum(abs(x - y) for x, y in zip(polymul(g, [3*j*x for j, x in enumerate(G)]),
                                             polymul([7*j*x for j, x in enumerate(g)], G)))
        D += cd(up**3*(3*low + eps), 3*low**4)
    return D, sq, low, up

class State:
    """What is proved at the point r for ALL beta in [lo, hi]*10^-24: |u-U| <= eta, |u'-U'| <= E,
    u has exactly `zeros` zeros in (0, r], and I - dJ <= int_0^r u^2 s^(d-1) ds <= I + dI + dJ."""
    def __init__(self, d, lo, hi):
        self.d, self.r, self.u, self.v, self.E, self.om = d, 0, lo*S // 10**24, 0, 0, S
        self.db = cd(hi*S, 10**24) - self.u                                      # |beta - U(0)| <= db
        self.zeros = self.open = self.steps = self.I = self.dI = self.dJ = 0

    def step(self, c, h, v, g, G):
        d, m, ah = self.d, max(v, 1), abs(h)
        D, sq, low, up = defect(d, c, h, v, g, G)
        far = sum(g), sum((n+v)*x for n, x in enumerate(g))*S // (m*h)           # (U, U') at t = 1
        near = (g[0], g[1]*S // h) if v == 0 else (0, g[0]*S // h)               # (U, U') at t = 0
        a, b, left, right = (c, c+h, near, far) if h > 0 else (c+h, c, far, near)
        assert a == self.r
        # error propagation (Lemma 1); every omega > 0 is allowed
        q = (d+4)*pw(d, max(0, low - ETA) if v == 0 else 0, 0) // d, cd((d+4)*pw(d, up + ETA, 1), d)
        om = max(S, isqrt(max(0, (q[0] + q[1])//2 - S)*S))
        kappa = cd(max(abs((x - S)*S - om*om) for x in q), 2*om)
        E = cd(self.E*max(om, self.om), self.om) + cd(om*(abs(left[0] - self.u) + self.db), S) \
            + abs(left[1] - self.v) + 2
        E = cd((E + cd(ah*D, S))*exp_up(cd(kappa*ah, S)), S)
        eta = cd(E*S, om)
        assert eta < ETA and low > eta
        # zeros (Lemma 4): none if v = 0; if v > 0, u is monotone, one zero on [z-|h1|, z+h2]
        if v == 0:
            assert self.open == 0
        else:
            sg = 1 if g[0] > 0 else -1
            assert m*abs(g[0]) + sum((n+m)*min(0, sg*x) for n, x in enumerate(g) if n) > cd(m*ah*E, S)
            assert self.open == (0 if h < 0 else sg)
            self.open, self.zeros = (-sg, self.zeros) if h < 0 else (0, self.zeros + 1)
        # integral of U^2 r^(d-1), and of |u^2 - U^2| r^(d-1) (Lemma 5)
        for i in range(d):
            fac = m*ah*comb(d-1, i)*c**(d-1-i)*h**i
            self.I += sum(fac*x // (S**(d+1)*(n + 2*v + m*i + m)) for n, x in enumerate(sq))
            self.dI += len(sq)
        self.dJ += cd(ah*b**(d-1)*eta*(2*up + eta), S**(d+1))
        self.r, (self.u, self.v), self.E, self.om, self.eta, self.db = b, right, E, om, eta, 0
        self.steps += 1

# ------------------------------------------------ 3. construction of U (heuristic, not trusted)
def series(d, c, h, v, g, tol=S >> 150, nmax=150):
    """continue the coefficients g by the recursion R_n = 0, with G ~ |g|^p; None if not convergent"""
    m, w, sg = max(v, 1), v*(d + 4)//d, 1 if g[0] > 0 else -1
    g, G, Q, mh2, hc = list(g), [], [], m*m*h*h >> B, h*S // c if c else 0
    kg = [k*x for k, x in enumerate(g)]
    for n in range(2*m, m*nmax):
        j, i = n - 2*m, n - 2*m - w
        if i >= 0 and d == 4:
            G.append(sum(map(mul, g[:i+1], g[i::-1])) >> B)
        elif i == 0:
            G.append(cbrt(abs(g[0])**7 // S**4))
        elif i > 0:                                                              # from g G' = p g' G
            Gr = G[::-1]
            G.append((10*sum(map(mul, kg[1:i+1], Gr)) - 3*i*sum(map(mul, g[1:i+1], Gr))) // (3*i*g[0]))
        Q.append(mh2*((sg*G[i] if i >= 0 else 0) - (g[j-v] if j >= v else 0)) >> B)
        if c:
            x = (n-m)*(n + (d-3)*m)*(g[n-m-v] if n-m >= v else 0) + (Q[j-m] if j >= m else 0)
            g.append(-((hc*x >> B) + Q[j]) // (n*(n-m)))
        else:
            g.append(-Q[j] // (n*(n+d-2)))
        kg.append((n-v)*g[-1])
        if n > 6*m + w and max(map(abs, g[-2*m:]))*n*n < tol and max(map(abs, G[-2*m:]))*n < tol:
            return g, G

def find_zero(d, m, r, u, v):
    """Newton iteration: centre z > r and slope sl such that the expansion at z matches (u, v) at r"""
    z, sl, e = r - u*S // v, v, S >> 90
    def miss(z, sl):
        k = r - z
        g = series(d, z, k, m, [k*sl >> B] + [0]*(m-1))[0]
        return sum(g) - u, sum((n+m)*x for n, x in enumerate(g))*S // (m*k) - v
    for _ in range(9):
        a, b = miss(z, sl)
        if max(abs(a), abs(b)) < S >> (B - 14):
            break
        a1, b1, a2, b2 = [x - y for x, y in zip(miss(z + e, sl) + miss(z, sl + e), (a, b, a, b))]
        det = a1*b2 - a2*b1
        z, sl = z - e*(a*b2 - b*a2) // det, sl - e*(a1*b - b1*a) // det
    return z, sl

def integrate(s, R):
    """choose the steps from 0 to R; each of them is verified by s.step, nothing else changes s"""
    d, R, p, m = s.d, R*S, 1 + 4/s.d, 3 if s.d == 3 else 1
    h = int(1.9*S / (s.u/S)**(2/d))
    while s.r < R:
        x, y = s.u/S, s.v/S
        dist = -x/y if x*y < 0 else 9.0                                          # to the next zero
        ell = (1 + ((p+1)*y*y/2)**((p-1)/(p+1)))**-0.5                           # local length scale
        if dist < 0.4*ell:
            z, sl = find_zero(d, m, s.r, s.u, s.v)
            k, h = s.r - z, min(int(0.6*ell*S), R - z)
            s.step(z, k, m, *series(d, z, k, m, [k*sl >> B] + [0]*(m-1)))
            while not (t := series(d, z, h, m, [h*sl >> B] + [0]*(m-1))) or \
                    2*sum((n+m)*abs(x) for n, x in enumerate(t[0]) if n) > m*abs(t[0][0]):
                h = 3*h//4
            s.step(z, h, m, *t)
        else:
            h = min(h, int(0.6*dist*S), int(0.7*S), R - s.r)
            while not (t := series(d, s.r, h, 0, [s.u, h*s.v >> B])) or bounds(t[0])[0] < abs(t[0][0])//8:
                h = 3*h//4
            s.step(s.r, h, 0, *t)
        h = 3*h//2

# ------------------------------------------------ 4. the statements (METHOD_d34_second.md, Section 7)
def run(d, lo, hi, R):                           # verified run on [0, R] for beta in [lo, hi]*10^-24
    t0, s = time.time(), State(d, lo, hi)
    integrate(s, R)
    assert s.r == R*S and s.open == 0 and s.steps > 0
    s.time = time.time() - t0
    return s

def dec(x, n, up):                               # x rounded down / up to n decimals
    k = cd(x.numerator*10**n, x.denominator) if up else x.numerator*10**n // x.denominator
    return f"{'-' if k < 0 else ''}{abs(k) // 10**n}.{abs(k) % 10**n:0{n}d}"

def box(lo, hi, n):
    return f"[{dec(lo, n, 0)}, {dec(hi, n, 1)}]"

def show(s, n):
    return f"u in {box(Fr(s.u-s.eta, S), Fr(s.u+s.eta, S), n)}, u' in {box(Fr(s.v-s.E, S), Fr(s.v+s.E+1, S), n)}"

def claim(q, key, lo, hi):                       # [lo, hi] strictly inside the claimed interval q[key]?
    if key not in q:
        return 'no interval claimed, check skipped'
    a, b = map(Fr, q[key])                       # decimal strings, converted exactly
    assert a < lo <= hi < b
    return f"strictly inside the claimed [{q[key][0]}, {q[key][1]}]"

if __name__ == '__main__':
    t0, mass = time.time(), {}
    cert = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'certificate_d34.json')))
    rows = [(q['d'], q['zeros'], int(q['m']), q['r1'], q['r_minus'], q['r_plus']) for q in cert['states']]
    assert cert['digits'] == 24 and [w[:2] for w in rows] == [(3, 0), (3, 1), (3, 2), (4, 0), (4, 1), (4, 2)]
    assert all(type(x) is int for w in rows for x in w)
    assert all(M > 0 and r1 > 0 and rm >= r1 and rp >= r1 for d, k, M, r1, rm, rp in rows)
    with Pool(4) as pool:
        res = pool.starmap(run, [j for d, k, M, r1, rm, rp in rows for j in
                                 ((d, M, M+1, r1), (d, M, M, rm), (d, M+1, M+1, rp))], chunksize=1)
    atan = lambda q, N: sum(Fr((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(N))   # Machin's formula
    pi = 16*atan(5, 40) - 4*atan(239, 41), 16*atan(5, 41) - 4*atan(239, 40)
    for (d, k, M, r1, rm, rp), q, a, b, c in zip(rows, cert['states'], res[::3], res[1::3], res[2::3]):
        print(f"d = {d}, k = {k}, beta_- = {dec(Fr(M, 10**24), 24, 0)}, beta_+ = beta_- + 1e-24")
        assert a.zeros == k and a.eta < abs(a.u) < S - a.eta and abs(a.v) > a.E + 1 and a.u*a.v < 0
        I, u16 = (Fr(a.I - a.dJ, S), Fr(a.I + a.dI + a.dJ, S)), abs(a.u) + a.eta
        assert 0 < I[0] and (I[1] - I[0])*10**8 < I[0]
        kap = Fr(isqrt((S - cd(d*pw(d, u16, 1), d+2))*S), S)                     # 2/(p+1) = d/(d+2)
        tail = Fr(u16, S)**2*sum(comb(d-1, j)*factorial(j)*r1**(d-1-j)/(2*kap)**(j+1) for j in range(d))
        Sd = [4*x if d == 3 else 2*x*x for x in pi]
        mass[d, k] = Sd[0]*I[0], Sd[1]*(I[1] + tail)
        print(f"  (A) all beta: exactly {k} zeros in (0,{r1}], 0 < |u({r1})| < 1, u u' < 0  ({a.steps} steps,"
              f" {a.time:.2f} s)\n      at {r1}: {show(a, 22)}\n      I in {box(*I, 20)}, tail <= {dec(tail, 16, 1)}")
        assert b.zeros == k and b.eta < abs(b.u) < S - b.eta
        H = Fr(3*S*((abs(b.v) + 1 + b.E)**2 - (abs(b.u) - b.eta)**2) + 2*(abs(b.u) + b.eta)**3, 6*S**3)
        assert H < 0
        print(f"  (B) beta_-: exactly {k} zeros in (0,{rm}], H({rm}) <= {dec(H, 34, 1)} < 0  ({b.steps} steps,"
              f" {b.time:.2f} s)\n      at {rm}: {show(b, 28)}")
        assert c.zeros >= k + 1
        print(f"  (C) beta_+: {c.zeros} zeros in (0,{rp}]  ({c.steps} steps, {c.time:.2f} s)\n"
              f"      at {rp}: {show(c, 28)}\n"
              f"  mass in {box(*mass[d, k], 18)}\n       {claim(q, 'mass', *mass[d, k])}")
    for q in [q for q in cert['states'] if q['zeros']]:
        d, k = q['d'], q['zeros']
        lo, hi = mass[d, k][0]/mass[d, 0][1], mass[d, k][1]/mass[d, 0][0]
        assert (n := lo.numerator // lo.denominator) < lo <= hi < n + 1
        print(f"d = {d}: mass_{k}/mass_0 in {box(lo, hi, 18)}, strictly between {n} and {n+1}\n"
              f"       {claim(q, 'ratio', lo, hi)}")
    n = sum(('mass' in q) + ('ratio' in q and q['zeros'] > 0) for q in cert['states'])
    print(f"ALL STATEMENTS (A), (B), (C), THE INTEGER BOUNDS FOR THE RATIOS AND {n} CLAIMED INTERVALS (mass, ratio)"
          f"\nARE VERIFIED ({time.time()-t0:.1f} s, 4 processes)")
