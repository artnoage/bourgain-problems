"""High precision test of Step 1-3 of Proposition S1.
Explicit pair (q,h) with (2),(3),(3'),(4) of (RR) (spectra of q,h NOT disjoint).
f is built exactly as in the text.  Fourier coefficients of u = Re f, v = Im f are computed as integrals over [0,1] in x
with tanh-sinh quadrature on the smooth pieces (the 4-sheet cancellation is NOT used by the program).
"""
from mpmath import mp, mpf, mpc, sin, cos, pi, sqrt, quad, exp, fabs, arg, linspace
mp.dps = 30

bp = [mpf(s) for s in ('0', '0.04', '0.10', '0.16', '0.22', '0.25', '0.32', '0.41', '0.47', '0.55', '0.62', '0.70', '0.80', '0.90', '0.96', '1')]
c0, c1, c2, c3 = mpf('0.25'), mpf('0.32'), mpf('0.41'), mpf('0.47')
vv, uu = mpf('0.04'), mpf('0.96')          # I = (-0.04, 0.04)

def bump(t, a, b):
    return sin(pi*(t-a)/(b-a))**2

def b_fun(t):
    if t <= c1:
        s = (t-c0)/(c1-c0)
        return -(pi/2)*(1-s)*(1+mpf('0.7')*s)
    s = (t-c1)/(c2-c1)
    return (pi/2)*s + mpf('1.1')*sin(pi*s)**2      # overshoots pi/2, stays below pi

def qk(t):
    """returns (q,k), k=2h"""
    B = bp
    if t <= B[1]: return mpf(0), mpf(0)
    if t <= B[2]: return sin(mpf('1.2')*bump(t, B[1], B[2]))**2, mpf(0)
    if t <= B[3]: return -sin(mpf('1.3')*bump(t, B[2], B[3]))**2, mpf(0)
    if t <= B[4]: return mpf(0), -sin(pi/2*bump(t, B[3], B[4]))
    if t <= c0:  return mpf(0), mpf(0)
    if t <= c1:  return cos(b_fun(t)), mpf(0)
    if t <= c2:  return cos(b_fun(t)), sin(b_fun(t))
    if t <= c3:  return mpf(0), mpf(1)
    if t <= B[9]: return mpf(0), cos(pi/2*(t-c3)/(B[9]-c3))**2
    if t <= B[10]: return sin(mpf('1.5')*bump(t, B[9], B[10]))**2, mpf(0)
    if t <= B[11]: return -sin(mpf('1.55')*bump(t, B[10], B[11]))**2, mpf(0)
    if t <= B[12]: return mpf(0), sin(pi/2*bump(t, B[11], B[12]))
    if t <= B[13]: return mpf(0), -mpf('0.6')*bump(t, B[12], B[13])
    return mpf(0), mpf(0)

gam = [1, 0, -1, 0]; sig = [0, 1, 0, -1]; dlt = [1, -1, 1, -1]

def ps(x):               # sqrt of a quantity that is >= 0 up to rounding
    return sqrt(x) if x > 0 else mpf(0)

def UV(q, k, l):
    if k == 0 and q >= 0: return 2*ps(q*(1-q))*sig[l], q+(1-q)*dlt[l]
    if k == 0:            return 2*ps(-q*(1+q))*gam[l], q+(1+q)*dlt[l]
    assert q == 0
    return k, ps(1-k*k)*dlt[l]

def uv_l(y, l):
    if y <= vv: return mpf(0), mpf(dlt[l])
    if y >= uu:
        psi = pi*(y-uu)/(1-uu)
        return sin(psi)*(gam[l]+sig[l]), cos(psi)*dlt[l]
    if c1 <= y <= c2:
        b = b_fun(y); return sin(b), cos(b)
    if c2 <= y <= c3: return mpf(1), mpf(0)
    q, k = qk(y)
    return UV(q, k, l)

def uv(x):
    x = x % 1
    l = int(4*x)
    return uv_l(4*x-l, l)

# --- modulus and continuity
mx = max(fabs(sum(w*w for w in uv(mpf(i)/9973))-1) for i in range(9973))
print('max | |f|^2-1 | on 9973 points :', mp.nstr(mx, 5))
eps = mpf(10)**(-24)
jump = 0
for l in range(4):
    for b in bp:
        x = (b+l)/4
        a1 = uv(x-eps); a2 = uv(x+eps)
        jump = max(jump, fabs(a1[0]-a2[0]), fabs(a1[1]-a2[1]))
print('max jump across the breakpoints (step 1e-24, sqrt-type behaviour allowed ~1e-11):', mp.nstr(jump, 5))

# --- winding number: increments of the argument, fine grid
def wind(F, N):
    tot = mpf(0); z0 = F(mpf(0)); big = 0
    zp = z0
    for i in range(1, N+1):
        z = F(mpf(i)/N) if i < N else z0
        da = arg(z/zp); tot += da; big = max(big, fabs(da)); zp = z
    return tot/(2*pi), big
w, big = wind(lambda x: mpc(*uv(x)), 20000)
print('winding number of f :', mp.nstr(w, 20), ' largest single increment of arg:', mp.nstr(big, 5))

# --- per-sheet increments
for l in range(4):
    tot = mpf(0); zp = mpc(*uv_l(mpf(0), l))
    for i in range(1, 8001):
        z = mpc(*uv_l(mpf(i)/8000, l)); tot += arg(z/zp); zp = z
    print('   sheet', l, ': increment of arg f_l /pi =', mp.nstr(tot/pi, 12))
# product Pi off the kink
mx = 0
for i in range(5001):
    y = mpf(i)/5000
    P = mpc(1)
    for l in range(4): P *= mpc(*uv_l(y, l))
    if c1 <= y <= c2: mx = max(mx, fabs(P-exp(mpc(0, -4*b_fun(y)))))
    else: mx = max(mx, fabs(P-1))
print('max |Pi-1| off the kink and |Pi-exp(-4ib)| on it:', mp.nstr(mx, 5))

# --- Fourier coefficients by quadrature in x
xs = [(b+l)/4 for l in range(4) for b in bp[:-1]] + [mpf(1)]
# subdivide at the middle of each piece (bumps are symmetric; k = +-1 or q max there)
def coeff(F, n, pts):
    s = mpc(0)
    for a, b in zip(pts[:-1], pts[1:]):
        m = (a+b)/2
        s += quad(lambda x: F(x)*exp(mpc(0, -2*pi*n*x)), [a, m, b])
    return s
mp.dps = 20
print('  n        |u^(n)|          |v^(n)|        |u^(n)v^(n)|    | |u^(4j)-k^(j)|   |v^(4j)-q^(j)|')
for n in list(range(0, 13)) + [-1, -2, -4, 17, 18]:
    un = coeff(lambda x: uv(x)[0], n, xs)
    vn = coeff(lambda x: uv(x)[1], n, xs)
    line = '%4d  %15s  %15s  %15s' % (n, mp.nstr(fabs(un), 8), mp.nstr(fabs(vn), 8), mp.nstr(fabs(un*vn), 4))
    if n % 4 == 0:
        j = n//4
        kj = coeff(lambda y: qk(y)[1], j, bp)
        qj = coeff(lambda y: qk(y)[0], j, bp)
        line += '   | %s   %s' % (mp.nstr(fabs(un-kj), 4), mp.nstr(fabs(vn-qj), 4))
    print(line, flush=True)
