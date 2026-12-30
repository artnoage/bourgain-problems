"""Extra tests for the audit (no part of a proof).
 A. chart identity 2 lam_g cosh d(o,go) = (1+|p|^2)(1+|q|^2) - 2 lam <p,Oq> + lam^2  (o = (0,1) in the upper half-space)
 B. Lemma 1 of NOTE-SPHERES-OF-HALF-DIMENSION.md, geometric part, for nearly degenerate and nearly non-interacting subspaces S:
    if |l_0| > w^{1/4}, there is an isotropic vector of S within C w^{3/4} of v(x0);
    if |l_0| <= w^{1/4}, the set E lies in a ball of radius C w^{1/8}
 C. sizes (B), (D), (E) of the second derivation of Step 3 of Proposition 3, letters with the worst separation rho^{a2}
 D. NOTE-OBSTRUCTION-DIMENSION-FIVE.md, 4.2: Proposition 2 for boundary points y at distance K0^{-2}/T from the circle C_0"""
import mpmath as mp, random
import numpy as np
exec(open('test_chain.py').read().split("def run(")[0])
mp.mp.dps = 120
random.seed(77)

# ---------------------------------------------------------------- A
worst = R(0)
for _ in range(300):
    d = random.randint(1, 5)
    g = Mob(rnd_vec(d, 2), rnd_vec(d, 2), R(10)**random.uniform(-6, 1), rnd_orth(d))
    # g(0,1) in the upper half-space, computed with the extended map
    v = [-x for x in g.q]+[R(1)]; n = nrm2(v); v = [x/n for x in v]
    X = add(g.p, sc(g.lam, matvec(g.O, v[:d]))); s = g.lam*v[d]
    ch = (nrm2(X)+s*s+1)/(2*s)
    rhs = (1+nrm2(g.p))*(1+nrm2(g.q))-2*g.lam*dot(g.p, matvec(g.O, g.q))+g.lam**2
    worst = max(worst, abs(2*g.lam*ch/rhs-1))
print("A. chart identity, max rel. error:", mp.nstr(worst, 3))

# ---------------------------------------------------------------- B
rng = np.random.default_rng(5)
def vv(x): return np.concatenate([x, [x@x, 1.0]])
def BB(a, b): d = len(a)-2; return a[d]*b[d+1]+a[d+1]*b[d]-2*a[:d]@b[:d]
c1 = 0.0; cases = [0, 0]; c2 = 0.0
for _ in range(20000):
    d = int(rng.integers(2, 6)); k = int(rng.integers(2, d+2))        # k = dim S = j+2, j = k-2 <= d-1
    w = 10.0**rng.uniform(-9, -4); x0 = rng.uniform(-1, 1, d)
    G = np.zeros((d+2, d+2)); G[:d, :d] = -2*np.eye(d); G[d, d+1] = G[d+1, d] = 1
    n0 = G@vv(x0); n0 = n0/np.linalg.norm(n0)                         # B(v(x0),.) = <n0,.>|..|
    l0 = vv(x0)+w*(lambda e: e/np.linalg.norm(e))(rng.normal(size=d+2))
    U = rng.normal(size=(k-1, d+2)); U -= np.outer(U@n0, n0)          # tangent directions
    size = w**rng.uniform(0, .5)                                      # |l_0| near and around w^{1/4}
    U += size*np.outer(rng.normal(size=k-1), n0)
    Q, _r = np.linalg.qr(np.vstack([l0, U]).T); S = Q.T               # orthonormal basis of S (rows)
    ell = S@(G@vv(x0)); L0 = np.linalg.norm(ell)
    l0p = S.T@(S@vv(x0)); 
    if L0 > w**.25:
        cases[1] += 1; u = S.T@(ell/L0)
        a, b, c = BB(u, u), BB(l0p, u), BB(l0p, l0p)
        # root of c + 2 t b + a t^2 of smallest modulus
        disc = b*b-a*c
        assert disc > 0
        t = -c/(b+np.sign(b)*np.sqrt(disc)); l1 = l0p+t*u
        x1 = l1[:d]/l1[d+1]
        assert abs(BB(l1, l1)) < 1e-13
        c1 = max(c1, np.linalg.norm(x1-x0)/w**.75)
    else:
        cases[0] += 1
        # sample points of E near S : x with dist(v(x),S) <= w, found by alternating projections from random starts
        for _k in range(3):
            x = x0+rng.normal(size=d)*w**rng.uniform(.05, .5)
            for _it in range(60):
                l = S.T@(S@vv(x)); r = vv(x)-l
                Jx = np.vstack([np.eye(d), 2*x, np.zeros(d)]); Jp = Jx-S.T@(S@Jx)
                x = x-np.linalg.lstsq(Jp, r, rcond=1e-12)[0]*.7
                if np.linalg.norm(x) > 3: break
            r = vv(x)-S.T@(S@vv(x))
            if np.linalg.norm(x) < 3 and np.linalg.norm(r) <= w: c2 = max(c2, np.linalg.norm(x-x0)/w**.125)
print("B. Lemma 1: cases (|l0|<=w^1/4, >w^1/4) =", cases, " max |x1-x0|/w^{3/4} = %.3g" % c1, " max |x-x0|/w^{1/8} for x in E, case 1 = %.3g" % c2)

# ---------------------------------------------------------------- C
mp.mp.dps = 260
def config(d, vs):
    L = d+3; sep = vs**R(0.25)                       # rho^{a2} = vs^{1/4}
    rho = R(10)**-20; tau = rho**6; far = R('0.35')
    def close(x):                                     # point at distance ~ rho^{a2}
        e = rnd_vec(d); return add(x, sc(sep*R(random.uniform(1, 1.5))/mp.sqrt(nrm2(e)), e))
    b1 = Mob(rnd_vec(d), rnd_vec(d), rho**2*R(random.uniform(.5, 2)), rnd_orth(d))
    c = {}; prev = [b1.q]
    for i in range(1, L+1):
        while True:
            p0 = rnd_far(prev, d, far); p1 = close(p0)
            if all(mp.sqrt(nrm2(sub(p1, y))) >= far*R('.8') for y in prev): break
        q0 = rnd_vec(d); q1 = close(q0)
        c[i, 0] = Mob(p0, q0, vs*R(random.uniform(.5, 2)), rnd_orth(d)); c[i, 1] = Mob(p1, q1, vs*R(random.uniform(.5, 2)), rnd_orth(d))
        prev = [q0, q1]
    b3 = Mob(rnd_far(prev, d, far), rnd_vec(d), tau*rho**-2*vs**-L*R(random.uniform(.5, 2)), rnd_orth(d))
    M = compose_by_images
    g = {(0, 0): b1}
    for i in range(1, L+1):
        for j in range(0, i): g[i, j] = M(g[i-1, j], c[i, 0])
        g[i, i] = M(g[i-1, 0], c[i, 1])
    tail = {L: b3}
    for i in range(L-1, -1, -1): tail[i] = M(c[i+1, 0], tail[i+1])
    k = {L-1: c[L, 0]}
    for i in range(L-2, -1, -1): k[i] = M(c[i+1, 0], k[i+1])
    A = {}; colz = R(0)
    for i in range(L):
        u = M(c[i+1, 1], tail[i+1]).p; z = k[i].inv()(u)
        t = [nrm2(sub(z, g[L, j].q))*rho**2*vs**L/g[L, j].lam for j in range(L+1)]
        colz = max(colz, t[0]/(vs**(2*(L-i))*sep**-2))
        for j in range(1, L+1): A[i, j] = t[j]-t[0]
    lo = min(A[i, i+1]/(vs**(2*(L-i-1))*sep**2) for i in range(L))
    up = max(abs(A[i, j])/vs**(2*(L-j)) for i in range(L) for j in range(i+1, L+1))
    kk = max(mp.sqrt(nrm2(sub(k[i].p, c[i+1, 0].p)))/vs for i in range(L))
    return lo, up, colz, kk
for d in (1, 2, 3, 4, 5):
    r = [config(d, R(10)**-e) for e in (6, 8, 10, 12) for _ in range(5)]
    print("C. d=%d: min A_{i,i+1}/(vs^{2(L-i-1)}rho^{2a2}) = %s, max |A_ij|/vs^{2(L-j)} (j>i) = %s, column 0: %s, |p_k-p_c|/vs <= %s" % (
        d, mp.nstr(min(x[0] for x in r), 3), mp.nstr(max(x[1] for x in r), 3), mp.nstr(max(x[2] for x in r), 3), mp.nstr(max(x[3] for x in r), 3)))

# ---------------------------------------------------------------- D
src = open('test_obstruction.py').read().split("worst = {}")[0]
exec(src)
mp.mp.dps = 80
wst = R(0)
for p in (1, 2):
    n = p+1
    for _ in range(600):
        q = random.randint(1, 3); T = R(10)**random.choice([2, 4, 8]); th = R(random.choice([0, R(1)/6, .4])); K0 = R(random.choice([4, 10, 40]))
        base = K0*T**(R(1)/2+th); x = e0(n); s = R(0)
        for i in range(3*q, 0, -1):
            kk = i % 3; ch = base*R(random.uniform(1, 3)); x = Boost(kk, ch, unit(n), unit(n), n)(x); s += mp.log(ch)
        # y near C_0: z = cos(phi) z0 + sin(phi) e, z0 in P_0, e in P_1+P_2, phi = K0^{-2}/T, e parallel to (v1,v2)
        phi = K0**-2/T; z0 = unit(n); v = x[2]+x[3]; nv = mp.sqrt(dot(v, v)); e = [t/nv for t in v]
        val = x[0]-mp.cos(phi)*dot(z0, x[1])-mp.sin(phi)*dot(e, v)
        wst = max(wst, abs(T*mp.log(val)-T*s)/(K0**-2*(40*q*T**(-2*th)+2)))
print("D. y at distance K0^{-2}/T from C_0: max |phase - sum of block phases| / (K0^{-2}(40q T^{-2 theta0}+2)) =", mp.nstr(wst, 4), "(claim <= 1)")
