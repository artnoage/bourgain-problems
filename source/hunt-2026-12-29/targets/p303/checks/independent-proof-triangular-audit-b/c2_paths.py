# Item (d): random coins -> type -> path of the proof -> check (N1)...(N5) along the path.
# Written by auditor B.  The conditions (N1)-(N5) are evaluated from their DEFINITIONS (Section 4 of the text), not from b_1,b_2,b_3.
# Working precision: mpmath, 50 digits.
import sys, random
from mpmath import mp, mpf, mpc, matrix, sqrt, acos, asin, atan, atan2, cos, sin, pi, arg, exp, log, qr, findroot
mp.dps = 50
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 20261230)

def haar():
    # Haar random unitary via Gram-Schmidt of a complex Gaussian matrix, with a random global phase corrected
    A = [[mpc(random.gauss(0,1), random.gauss(0,1)) for _ in range(3)] for _ in range(3)]
    Q = []
    for i in range(3):
        v = A[i][:]
        for w in Q:
            ip = sum(v[k]*w[k].conjugate() for k in range(3))
            v = [v[k]-ip*w[k] for k in range(3)]
        for w in Q:
            ip = sum(v[k]*w[k].conjugate() for k in range(3))
            v = [v[k]-ip*w[k] for k in range(3)]
        n = sqrt(sum(abs(x)**2 for x in v))
        Q.append([x/n for x in v])
    return Q

def det3(C):
    return (C[0][0]*(C[1][1]*C[2][2]-C[1][2]*C[2][1]) - C[0][1]*(C[1][0]*C[2][2]-C[1][2]*C[2][0])
            + C[0][2]*(C[1][0]*C[2][1]-C[1][1]*C[2][0]))

def params(C):
    d = det3(C); c = [C[j][j] for j in range(3)]
    s = (abs(C[0][1])**2 - abs(C[1][0])**2)/2
    r = [abs(x) for x in c]
    b = arg(d*(c[0]*c[1]*c[2]).conjugate())
    return r, b, s, c, d

def S(r, b):
    e1 = r[0]**2+r[1]**2+r[2]**2
    e2 = (r[0]*r[1])**2+(r[1]*r[2])**2+(r[2]*r[0])**2
    return (1-e1)**2-4*e2+8*r[0]*r[1]*r[2]*cos(b)

def e1e2g(r):
    return (r[0]**2+r[1]**2+r[2]**2, (r[0]*r[1])**2+(r[1]*r[2])**2+(r[2]*r[0])**2, r[0]*r[1]*r[2])

def ell(r):
    # unique zero l^2 of h in (0, r0^2) if 1/r0 < 1/r1+1/r2 ; bisection + secant on a monotone reformulation
    # condition: 1/|t0| = 1/t1 + 1/t2 ;  k(u) = sqrt(r0^2-u)*(1/sqrt(r1^2-u)+1/sqrt(r2^2-u)) - 1 , decreasing sign change + -> -
    r0, r1, r2 = r
    k = lambda u: sqrt(r0**2-u)*(1/sqrt(r1**2-u)+1/sqrt(r2**2-u)) - 1
    lo, hi = mpf(0), r0**2
    # k(0) > 0 in region II, k(r0^2) = -1
    for _ in range(190):
        m = (lo+hi)/2
        if k(m) > 0: lo = m
        else: hi = m
    return sqrt((lo+hi)/2)

def regionII_data(r):
    l = ell(r)
    t1 = sqrt(r[1]**2-l*l); t2 = sqrt(r[2]**2-l*l); t0 = -t1*t2/(t1+t2)
    V = t0+t1+t2; q = -t0*t1*t2
    gam = atan((l*l*V+q)/l**3)
    return l, t1, t2, V, q, gam

def modpi(x):
    # representative in (-pi, pi]
    y = x - 2*pi*mp.floor(x/(2*pi))
    return y-2*pi if y > pi else y

def signs(r, b):
    """sign vector of all conditions, from their definitions; also a distance to the walls. b in (0,pi)."""
    r0, r1, r2 = r
    out = []
    val = []
    Sv = S(r, b); val.append(Sv)                               # N1: S = 4 s^2 > 0
    val.append(r0); val.append(r1-r0); val.append(r2-r1)         # N2
    n3 = 1/r1+1/r2-1/r0; val.append(n3)                          # N3
    if n3 > 0:
        e1, e2, g = e1e2g(r)
        val.append(cos(b) - e2/(2*g))                          # N4
        l, t1, t2, V, q, gam = regionII_data(r)
        if V <= 1:
            b1 = gam-asin(V); b3 = pi-gam-asin(V)
            for x in (b1, -b1, b3, -b3):
                val.append(modpi(b-x))                         # N5
        else:
            val += [None]*4
    return val

def typ(r, b):
    """type from the table of the text, using (N4),(N5) positions"""
    n3 = 1/r[1]+1/r[2]-1/r[0]
    if n3 < 0: return 'I'
    e1, e2, g = e1e2g(r)
    vM = e2/(2*g)
    m = vM-(1-e1)**2/(8*g)
    bmax = acos(max(m, mpf(-1)))
    l, t1, t2, V, q, gam = regionII_data(r)
    b1 = gam-asin(V) if V*V+l*l <= 1 else bmax
    b2 = acos(min(vM, mpf(1)))
    b3 = pi-gam-asin(V) if V*V+9*l*l <= 1 else bmax
    if b < min(b1, b2): return 'A'
    if b > b3: return 'E'
    if b > max(b1, b2): return 'C-' if e1 < 1 else 'C+'
    return 'B' if b1 < b2 else 'D'

def lohi(r, t):
    e1, e2, g = e1e2g(r)
    vM = e2/(2*g)
    m = vM-(1-e1)**2/(8*g)
    bmax = acos(max(m, mpf(-1)))
    if t == 'I': return mpf(0), bmax
    l, t1, t2, V, q, gam = regionII_data(r)
    b1 = gam-asin(V) if V*V+l*l <= 1 else bmax
    b2 = acos(min(vM, mpf(1)))
    b3 = pi-gam-asin(V) if V*V+9*l*l <= 1 else bmax
    if t == 'A': return mpf(0), min(b1, b2)
    if t == 'B': return b1, b2
    if t[0] == 'C': return max(b1, b2), b3
    if t == 'D': return b2, b1
    if t == 'E': return b3, bmax

def r_of(x):
    l, t1, t2 = x
    t0 = t1*t2/(t1+t2)
    return [sqrt(l*l+t0*t0), sqrt(l*l+t1*t1), sqrt(l*l+t2*t2)]

def V_of(t1, t2): return (t1*t1+t1*t2+t2*t2)/(t1+t2)

def Tpath(x, xs, N, ts):
    """(T): nu(t) x_t / N(x_t)"""
    N0 = N(x)
    assert N0 < 1, N0
    for t in ts:
        xt = [(1-t)*a+t*b for a, b in zip(x, xs)]
        nu = (1-t)*N0+t
        n = N(xt)
        yield [nu*a/n for a in xt]

third = mpf(1)/3
RS = [third, 2*third, 2*third]
XS = [mpf(0), 2*third, 2*third]

def grid(n, end):
    # parameters t in [0,1), last ones geometrically close to 1
    a = [mpf(k)/n for k in range(n)]
    x = 1-mpf(1)/n
    while 1-x > end:
        x = 1-(1-x)*mpf('0.5'); a.append(x)
    return a

def path_r(r, t, n=60, end=mpf(10)**-8):
    """list of r-points of the path of the proof for type t"""
    g = grid(n, end)
    if t == 'I':
        return list(Tpath(r, RS, lambda x: x[1]+x[2]-x[0], g))
    l, t1, t2, V, q, gam = regionII_data(r)
    X = [l, t1, t2]
    e1 = lambda x: V_of(x[1], x[2])**2+3*x[0]**2
    if t == 'A':
        def N(x):
            R = r_of(x); a, b, c = e1e2g(R)
            return max(R[1]+R[2]-R[0], b/(2*c))
        return [r_of(x) for x in Tpath(X, XS, N, g)]
    if t == 'E':
        return [r_of(x) for x in Tpath(X, XS, lambda x: sqrt(V_of(x[1], x[2])**2+9*x[0]**2), g)]
    if t == 'C-':
        return [r_of(x) for x in Tpath(X, XS, lambda x: sqrt(e1(x)), g)]
    if t == 'C+':
        y = l*l/(1-V*V)
        out = []
        for (a, b) in Tpath([t1, t2], [2*third, 2*third], lambda x: V_of(*x), g):
            v = V_of(a, b)
            out.append(r_of([sqrt((1-v*v)*y), a, b]))
        return out
    if t == 'B':
        E = e1(X)
        out = []
        tend = mpf(1) if E < 1 else mpf('0.98')/sqrt(E)
        for k in range(n+1):
            s = 1+(tend-1)*mpf(k)/n
            out.append(r_of([s*z for z in X]))
        X2 = [tend*z for z in X]
        out += [r_of(x) for x in Tpath(X2, XS, lambda x: sqrt(e1(x)), g)]
        return out
    if t == 'D':
        tone = 1/sqrt(V*V+l*l)
        out = []
        for k in range(n+1):
            s = 1+(tone-1)*mpf(k)/n
            out.append(r_of([s*z for z in X]))
        a0, b0 = tone*t1, tone*t2
        for (a, b) in Tpath([a0, b0], [2*third, 2*third], lambda x: V_of(*x), g):
            v = V_of(a, b)
            out.append(r_of([sqrt(1-v*v), a, b]))
        return out

def check_path(r, b, t):
    lo, hi = lohi(r, t)
    assert lo < b < hi, (t, lo, b, hi)
    nu = (b-lo)/(hi-lo)
    pr = path_r(r, t)
    base = signs(r, b)
    prev = None
    worst = None
    for rr in pr:
        lo, hi = lohi(rr, t)
        if not lo < hi: return False, 'left base', rr, None
        bb = (1-nu)*lo+nu*hi
        # domain B
        if not (0 < rr[0] < rr[1] < rr[2] and rr[1]+rr[2] < 1+rr[0]): return False, 'left B', rr, bb
        v = signs(rr, bb)
        if v[0] <= 0: return False, 'S<=0', rr, bb
        # same number of entries: N3 sign constant
        if (v[4] > 0) != (base[4] > 0): return False, 'N3 crossed', rr, bb
        for k in range(5, len(v)):
            if v[k] is None: continue
            if v[k] == 0: return False, 'on wall %d' % k, rr, bb
            if prev is not None and prev[k] is not None and (prev[k] > 0) != (v[k] > 0):
                # a change of sign from +pi to -pi (wrap) is not a crossing
                if k > 5 and abs(prev[k]) > pi/2 and abs(v[k]) > pi/2: continue
                return False, 'crossed %d' % k, rr, bb
        prev = v
    dist = sqrt(sum((x-y)**2 for x, y in zip(pr[-1], RS)))
    return True, dist, pr[-1], bb

if __name__ == '__main__':
    nh = int(sys.argv[1]) if len(sys.argv) > 1 else 150      # Haar random coins
    nt = int(sys.argv[2]) if len(sys.argv) > 2 else 40       # further points per type, sampled so that small types are hit
    from collections import Counter
    cnt = Counter(); bad = []; far = mpf(0); farb = mpf(0)
    def one(r, b, tag):
        global far, farb
        t = typ(r, b)
        ok, info, rr, bb = check_path(r, b, t)
        cnt[(tag, t)] += 1
        if not ok:
            bad.append((tag, t, info, [mp.nstr(x, 12) for x in r], mp.nstr(b, 12), rr and [mp.nstr(x, 12) for x in rr], bb and mp.nstr(bb, 12)))
        else:
            far = max(far, info); farb = max(farb, bb)
    for _ in range(nh):
        C = haar()
        r, b, s, c, d = params(C)
        assert abs(4*s*s - S(r, b)) < mpf(10)**-40
        r = sorted(r); b = abs(b)
        one(r, b, 'haar')
    print('Haar coins:', dict(cnt)); sys.stdout.flush()
    # sampling by type
    need = {k: nt for k in ('I', 'A', 'B', 'C-', 'C+', 'D', 'E')}
    tries = 0
    U = lambda: mpf(random.random())
    while any(need.values()) and tries < 200000:
        tries += 1
        mode = random.random()
        if mode < 0.3:
            r = sorted([U(), U(), U()])
        else:
            # region II coordinates, also with l small, l near sqrt(1-V^2), t1 near t2
            t2 = U(); t1 = t2*(U() if random.random() < .5 else 1-U()**3)
            V = V_of(t1, t2)
            if V >= 1.2: continue
            l = U()*(U() if random.random() < .5 else 1)
            if V < 1 and random.random() < .5:
                l = sqrt((1-V*V)*(U()*mpf('1.2')))
            if l == 0 or t1 >= t2: continue
            r = r_of([l, t1, t2])
        if not (0 < r[0] < r[1] < r[2] and r[1]+r[2] < 1+r[0]): continue
        e1, e2, g = e1e2g(r); m = e2/(2*g)-(1-e1)**2/(8*g)
        bmax = acos(max(m, mpf(-1)))
        b = bmax*U()
        t = typ(r, b)
        if need[t] <= 0: 
            # try to hit another type for the same r
            lab = [k for k in need if need[k] > 0 and k != 'I']
            hit = False
            if 1/r[1]+1/r[2] > 1/r[0]:
                for k in lab:
                    if k[0] == 'C' and (k == 'C-') != (e1 < 1): continue
                    lo, hi = lohi(r, k)
                    if lo < hi:
                        b = lo+(hi-lo)*U(); t = k; hit = True; break
            if not hit: continue
        need[t] -= 1
        one(r, b, 'typed')
    print('all:', dict(cnt), 'remaining need', need)
    print('failures:', len(bad))
    for x in bad[:20]: print(x)
    print('largest distance of an end point from r^*:', mp.nstr(far, 5), '  largest beta at an end point:', mp.nstr(farb, 5))
