"""Lemma 34.5 in the regime of (A4) for u, w, K, Lambda (the lattice step 2 pi 2^m is replaced by a longer one, so that
only the consequence  l >= 4 L_1  of the last condition of (A4) is used).
Hamiltonians H = h(P) - V(P,X) with P-dependent, non-even U_j, W_j that satisfy (A1)-(A3).
The excess of the first half of the test curve is  int_0^{L_1} [ L(gamma,gamma') - P_i.gamma' ] ds.
The phase varsigma' is fast, so the integral is estimated by random sampling in s (60 digits for the integrand).
Numerical experiment, not a proof."""
import sys, random
from mpmath import mp, mpf, matrix, lu_solve, cos, sin, sqrt, pi, norm
mp.dps = 60
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
m = int(sys.argv[1]); K = m + 2; n = 2*m + 3
ncase = int(sys.argv[3]) if len(sys.argv) > 3 else 6
nsamp = int(sys.argv[4]) if len(sys.argv) > 4 else 300

D = lambda j: j
Yi = lambda j: m + 1 + j
def form(lst):
    v = [mpf(0)]*n
    for i, c in lst: v[i] += c
    return v
E = [form([(D(j), 1), (D(j+1), -2)]) for j in range(m)] + [form([(Yi(m+1), 1)])]
A = [form([(Yi(j+1), 1), (Yi(j), -1)]) for j in range(m+1)]
B = [form([(Yi(j+1), 1), (Yi(j), 1), (D(j), -1)]) for j in range(m+1)]
dot = lambda a, b: sum(x*y for x, y in zip(a, b))

def theta(x):
    t = [x]
    for j in range(m+1): t.append(min(t[-1], mpf(2)**(-j) - t[-1]))
    return t

def rvec(r):
    v = [random.gauss(0, 1) for _ in range(n)]
    s = sum(x*x for x in v)**0.5
    return [mpf(r*x/s) for x in v]

worst = 0
for case in range(ncase):
    Lam = 2
    u = mpf(10)**(-3)/(K*Lam) * mpf(10)**(-random.uniform(0, 3))
    w = min(u*mpf(20*K)**(-4), (mpf(10)**(-8)/(K*Lam))**2) * mpf(10)**(-random.uniform(0, 4))
    re = (w/u)**mpf('0.25')
    L1, Le = 1/sqrt(w), 1/sqrt(u)
    q = rvec(1.0); al = mpf('0.006'); ph = mpf(random.uniform(0, 6))
    nu = [rvec(0.25) for _ in range(2*m+2)]; phs = [mpf(random.uniform(0, 6)) for _ in range(2*m+2)]
    def coeffs(X):
        ce = [u*(1-cos(dot(E[j], X))) for j in range(m+1)]
        cw = [w*(1-cos(dot(A[j], X)))*(1-cos(dot(B[j], X))) for j in range(m+1)]
        return ce + cw
    def Hder(P, c):
        t = dot(q, P) + ph
        H = dot(P, P)/2 + al*sin(t)
        g = [P[k] + al*cos(t)*q[k] for k in range(n)]
        S = matrix(n, n)
        for k in range(n):
            for l in range(n):
                S[k, l] = (1 if k == l else 0) - al*sin(t)*q[k]*q[l]
        for r in range(2*m+2):
            if c[r] == 0: continue
            t = dot(nu[r], P) + phs[r]
            H -= c[r]*(mpf(3)/2 + sin(t)/2)
            for k in range(n):
                g[k] -= c[r]*cos(t)/2*nu[r][k]
                for l in range(n): S[k, l] += c[r]*sin(t)/2*nu[r][k]*nu[r][l]
        return H, g, S
    def maxi(v, c, P0, lam0):
        P, lam = list(P0), lam0
        for it in range(60):
            H, g, S = Hder(P, c)
            R = [g[k] - lam*v[k] for k in range(n)] + [H - mpf(1)/2]
            size = max(abs(x) for x in R)
            M = matrix(n+1, n+1); rhs = matrix(n+1, 1)
            for k in range(n):
                for l in range(n): M[k, l] = S[k, l]
                M[k, n] = -v[k]; M[n, k] = g[k]
            for k in range(n+1): rhs[k] = -R[k]
            dx = lu_solve(M, rhs)
            for k in range(n): P[k] += dx[k]
            lam += dx[n]
            if size < mpf(10)**(-50): break
        return P, lam
    N = 2**(m-1); i = random.randint(0, N)
    th = theta(mpf(i)/2**m)
    vi = [mpf(2)**(-j) for j in range(m+1)] + th
    nv = sqrt(dot(vi, vi)); nh = [x/nv for x in vi]
    Pi, lami = maxi(nh, [mpf(0)]*(2*m+2), nh, mpf(1))
    fe = random.choice([0, 1, 1, 0.3]); fy = random.choice([1, 1, 0.3, 0]) if fe else 1
    e = [mpf(random.choice([-1, 1, random.uniform(-1, 1)]))*re*fe for _ in range(m+1)]
    y = [mpf(random.choice([-1, 1, random.uniform(-1, 1)]))/10*fy for _ in range(m+1)]
    def vec(e, y):
        d = [mpf(0)]
        for j in range(m): d.append((d[-1]-e[j])/2)
        return d + list(y) + [e[m]]
    xe, xy = vec(e, [mpf(0)]*(m+1)), vec([mpf(0)]*(m+1), y)
    eo, yo = max(abs(t) for t in e), max(abs(t) for t in y)
    denom = K*Lam*(sqrt(u)*eo**2 + sqrt(w)*yo**2)
    def exc(s):
        he, h1 = max(1-s/Le, 0), max(1-s/L1, 0)
        X = [s*nh[k] + he*xe[k] + h1*xy[k] for k in range(n)]
        dX = [nh[k] - (xe[k]/Le if s < Le else 0) - (xy[k]/L1 if s < L1 else 0) for k in range(n)]
        P, _ = maxi(dX, coeffs(X), Pi, lami)
        return dot([P[k]-Pi[k] for k in range(n)], dX)
    tot = mpf(0); neg = 0; low = mpf(1)
    for (a, b) in ((mpf(0), Le), (Le, L1)):
        acc = mpf(0)
        for k in range(nsamp):
            s = a + (b-a)*(k + mpf(random.random()))/nsamp
            v = exc(s); neg += (v < -mpf(10)**(-50)); low = min(low, v); acc += v
        tot += acc/nsamp*(b-a)
    qn = tot/denom; worst = max(worst, qn)
    print(f"m={m} i={i} u={float(u):.1e} w={float(w):.1e} r_e={float(re):.1e} |e|/r_e={float(eo/re):.2f} |y|={float(yo):.3f} "
          f"excess/(K Lam(...)) = {float(qn):.3f}  (claim <= 25, proof gives 10.1)  integrand values below -1e-50: {neg}, smallest value {float(low):.1e}", flush=True)
print("largest quotient", float(worst))
