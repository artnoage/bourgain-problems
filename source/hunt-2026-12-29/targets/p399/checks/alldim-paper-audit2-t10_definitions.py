"""T10: unit test of the definitions in Sections 9.1, 9.5-9.7 (d = 2, exact integer arithmetic, K = 2^k, h_* = 2^-n).
Random chains of circles; for random points x, y the follow-sets, births, windows are computed literally from the definitions, and the
following is checked: follow-sets are intervals [u(S),v] and [v',u'(S)]; (9.10), (9.11); S in S(A_u(x)), S in S(B_{u'+1}(y));
Lemma 9.7 (spherical scale => followed on [j-w0,j] resp. [j,j+w0]); for every window and both halves: S n 3A' and S' n 3B nonempty for the cubes
of x and y, (9.13), rad(S) >= a >= a', b'/rad(S') <= 1/L, b' <= 1/L [(Y1) half], a/rad(S) <= 1/L, a <= 1/L, rad(S') >= b' >= b [(Y2) half],
rad(S) < a K^{1+delta_-}, rad(S') < b' K^{1+delta_+}."""
import random, sys
from math import isqrt
from decimal import Decimal, getcontext
getcontext().prec = 60
P = 120                                   # coordinates are integers in units of 2^-P
def side(e): return 1 << (P-e)            # side of a cube of Q_e
def cube(pt, e): s = side(e); return tuple((c//s)*s for c in pt)     # lower corner
def meets(S, corner, s):                  # does the circle meet the half-open square prod [c-s, c+2s) ? (closed square used; exact)
    (cx, cy), r = S; mn = mx = 0
    for c, z in zip(corner, (cx, cy)):
        lo, hi = c-s, c+2*s
        d = 0 if lo <= z <= hi else min(abs(z-lo), abs(z-hi)); D = max(abs(z-lo), abs(z-hi)); mn += d*d; mx += D*D
    return mn <= r*r <= mx
def dist_lt(S, pt, t):                    # dist(pt, S) < t, exact with integers
    (cx, cy), r = S; q = (pt[0]-cx)**2+(pt[1]-cy)**2
    return (r-t < 0 or q > (r-t)**2) and q < (r+t)**2
def chain(rng, n, start):
    pt = start; out = []; e = 0
    while e < n:
        re = e if rng.random() < .6 else rng.randint(0, max(0, e))     # exponent of the radius
        r = side(re)+rng.randrange(side(re)); a = rng.random()*6.283185307179586
        import math
        cx = pt[0]+int(Decimal(math.cos(a))*r); cy = pt[1]+int(Decimal(math.sin(a))*r)
        S = ((cx, cy), r); out.append(S)
        e2 = e+rng.randint(1, max(2, n//2)); step = side(min(e2, P-2))
        # next point: near S at distance about step from pt
        b = rng.random()*6.283185307179586; q = (pt[0]+int(Decimal(math.cos(b))*step), pt[1]+int(Decimal(math.sin(b))*step))
        # project q to S (integer accuracy)
        vx, vy = q[0]-cx, q[1]-cy; nv = isqrt(vx*vx+vy*vy)
        pt = (cx+vx*r//nv, cy+vy*r//nv); e = e2
    return out, pt
CNT = [0, 0]
def run(rng, k, n, w0):
    N = n//k; J = range(2, N-2); K = 1 << k
    Sx, x = chain(rng, n, (rng.randrange(side(2)), rng.randrange(side(2)))); Sy, y = chain(rng, n, (side(0)+rng.randrange(side(2)), rng.randrange(side(2))))
    F = Sx+Sy
    sA = lambda t: side(k*t); sB = lambda t: side(n-k*t)               # K^-t and h_* K^t
    A = {t: cube(x, k*t) for t in range(2, N-1)}; B = {t: cube(y, n-k*t) for t in range(2, N-1)}
    fx, fy = {}, {}
    for i, S in enumerate(F):
        r = S[1]
        st = [j for j in J if r >= sA(j) and meets(S, A[j+1], sA(j+1))]
        if st:
            u = min(j for j in J if sA(j) <= r); assert st == list(range(u, st[-1]+1)); fx[i] = (u, st[-1])
            assert r >= sA(u) and (u == 2 or (r < sA(u-1) and u-1 >= 2)); assert r >= sA(u) and meets(S, A[u], sA(u))
        st = [j for j in J if r >= sB(j+1) and meets(S, B[j], sB(j))]
        if st:
            up = max(j for j in J if sB(j+1) <= r); assert st == list(range(st[0], up+1)); fy[i] = (st[0], up)
            assert r >= sB(up+1) and (up == N-3 or (r < sB(up+2) and up+2 <= N-2)); assert meets(S, B[up+1], sB(up+1))
    # Lemma 9.7 with kappa = 2^-m, 2^m >= 2 K^{w0+1}
    m = 1+k*(w0+1)
    for j in J:
        if j >= w0+2:
            e = k*(j+1)-m                                              # rho_j = 2^-e = K^{-j-1}/kappa
            if e >= 0:
                for i, S in enumerate(F):
                    if S[1] >= side(e) and dist_lt(S, x, side(e+m)): CNT[0] += 1; assert i in fx and fx[i][0] <= j-w0 and j <= fx[i][1], "9.7x"
        if j <= N-3-w0:
            e = n-k*j-m
            if e >= 0:
                for i, S in enumerate(F):
                    if S[1] >= side(e) and dist_lt(S, y, side(e+m)): CNT[1] += 1; assert i in fy and fy[i][0] <= j and j+w0 <= fy[i][1], "9.7y"
    I = {}
    for i, (u, v) in fx.items():
        for l, (vp, up) in fy.items():
            lo, hi = max(u, vp), min(v, up)
            if lo <= hi: I.setdefault((lo, hi), []).append((i, l))
    win = [q for q in I if not any(p != q and p[0] <= q[0] and q[1] <= p[1] for p in I)]; c = 0
    for (lo, hi) in win:
        w = hi-lo+1; j0, j1 = lo, hi+1; f = w//2
        for i, l in I[(lo, hi)]:
            S, S2 = F[i], F[l]; u, v = fx[i]; vp, up = fy[l]; dm, dp = j0-u, up-(j1-1)
            assert dm >= 0 and dp >= 0 and S[1] >= sA(j0) and S2[1] >= sB(j1)                       # (9.13)
            if f == 0: continue
            for sg, sp in ((j0, j0+f), (j1-f, j1)):
                assert 2 <= sg < sp <= N-2
                assert meets(S, A[sp], sA(sp)) and meets(S2, B[sg], sB(sg)) and meets(S, A[sg], sA(sg)) and meets(S2, B[sp], sB(sp))
            sg, sp = j0, j0+f                                                                          # half used for (Y1)
            assert S[1] >= sA(sg) >= sA(sp) and sB(sp)*K**f <= S2[1] and sB(sp)*K**f <= side(0)
            if u > 2: assert S[1] < sA(sg)*K**(1+dm)
            sg, sp = j1-f, j1                                                                          # half used for (Y2)
            assert sA(sg)*K**f <= S[1] and sA(sg)*K**f <= side(0) and S2[1] >= sB(sp) >= sB(sg)
            if up < N-3: assert S2[1] < sB(sp)*K**(1+dp)
            c += 1
    return c
rng = random.Random(13); tot = 0; T = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
for t in range(T):
    k = rng.choice((1, 2, 3)); n = rng.randint(6*k, 60) if k == 1 else rng.randint(6*k, 90); tot += run(rng, k, n, rng.choice((1, 2, 3)))
print(T, "configurations,", tot, "window pairs with both halves checked: no violation; spherical (scale, sphere) events tested for Lemma 9.7:", CNT)
