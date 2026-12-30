"""Independent check of the geometric statements of Section 2 (own code, does not use the author's scripts).

A1  symbolic check of (2.2), (2.3) for d=2,3,4 with generic coefficients.
A2  numerical: Lemma 1 (i), (ii), (iii), Lemma 3, second derivation of Lemma 3 by inversion
    (image of S under iota_y is a sphere with radius 1/D_S(y); theta >= |<nu', X - centre>|/radius),
    theta = 1 if p+q <= d-1, theta_{S,S} = 1, theta = 1 if S is contained in S'.
A3  Lemma 4 (Lipschitz bound) for random data.
"""
import numpy as np, sympy as sp, itertools

rng = np.random.default_rng(1)

# ---------- A1 -------------
for d in (2, 3, 4):
    x = sp.symbols('x0:%d' % d); y = sp.symbols('y0:%d' % d)
    b = sp.symbols('b0:%d' % d); bb = sp.symbols('B0:%d' % d)
    a, aa = sp.symbols('a A')
    dot = lambda u, v: sum(p*q for p, q in zip(u, v))
    # choose c, C such that g(x)=0, g'(y)=0
    c = -(a*dot(x, x) + 2*dot(b, x))
    C = -(aa*dot(y, y) + 2*dot(bb, y))
    g = lambda z: a*dot(z, z) + 2*dot(b, z) + c
    G = lambda z: aa*dot(z, z) + 2*dot(bb, z) + C
    xi = [p-q for p, q in zip(x, y)]
    r2 = dot(xi, xi)
    ng = [a*p+q for p, q in zip(x, b)]
    nG = [aa*p+q for p, q in zip(y, bb)]
    lhs = dot(ng, nG) - 2*dot(ng, xi)*dot(xi, nG)/r2
    form = dot(b, bb) - sp.Rational(1, 2)*(a*C + aa*c)
    rhs = form + g(y)*G(x)/(2*r2)
    print('d', d, '(2.2):', sp.simplify(sp.together(lhs-rhs)), ' (2.3):',
          sp.simplify(sp.together(G(x)/r2 - 2*dot(nG, xi)/r2 - aa)))

# ---------- numerical tools -------------

def rand_sphere(d, p, Rmin=0.05, Rmax=2.0):
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    P = Q[:, :p+1]; N = Q[:, p+1:]
    z = rng.normal(size=d)
    R = np.exp(rng.uniform(np.log(Rmin), np.log(Rmax)))
    return z, R, P, N

def rand_pt(S):
    z, R, P, N = S
    w = rng.normal(size=P.shape[1]); w /= np.linalg.norm(w)
    return z + R*P@w

def normal_basis(S, x):
    """orthonormal basis of N_xS"""
    z, R, P, N = S
    return np.column_stack([(x-z)/R, N])

def V_basis(S):
    """[.,.]-orthonormal basis of V_S as (a, b, c) in absolute coordinates"""
    z, R, P, N = S
    out = []
    # g = (|x-z|^2-R^2)/R -> a=1/R, b=-z/R, c=(|z|^2-R^2)/R ; form = |b|^2 - a c = 1
    out.append((1/R, -z/R, (z@z-R*R)/R))
    for k in range(N.shape[1]):
        n = N[:, k]
        out.append((0.0, n, -2*n@z))
    return out

def form(g, G):
    return g[1]@G[1] - 0.5*(g[0]*G[2] + G[0]*g[2])

def ev(g, x):
    return g[0]*(x@x) + 2*g[1]@x + g[2]

def ng(g, x):
    return g[0]*x + g[1]

def theta(S, T, x, y):
    e = (x-y)/np.linalg.norm(x-y)
    A = normal_basis(S, x); B = normal_basis(T, y)
    RB = B - 2*np.outer(e, e@B)
    return np.linalg.norm(A.T@RB, 2)

def dist_maxdist(S, y):
    z, R, P, N = S
    w = P.T@(y-z); h = N.T@(y-z)
    r = np.linalg.norm(w); hh = h@h
    return np.sqrt((r-R)**2+hh), np.sqrt((r+R)**2+hh)

err = dict(form=0, iso=0, D=0, l1iii=0, l3=0, inv=0, th1=0, thSS=0, thincl=0, lead=0)
l3_ratio = 0
for d in (2, 3, 4, 5, 6):
    for p in range(1, d):
        for q in range(1, d):
            for rep in range(60):
                S = rand_sphere(d, p); T = rand_sphere(d, q)
                x = rand_pt(S); y = rand_pt(T); x1 = rand_pt(S)
                VS = V_basis(S); VT = V_basis(T)
                M = np.array([[form(g, h) for h in VS] for g in VS])
                err['form'] = max(err['form'], np.abs(M-np.eye(len(VS))).max())
                NB = np.column_stack([ng(g, x) for g in VS])
                err['iso'] = max(err['iso'], np.abs(NB.T@NB-np.eye(len(VS))).max())
                # normal vectors at x
                TB = normal_basis(S, x)
                err['iso'] = max(err['iso'], np.abs(TB@(TB.T@NB)-NB).max())
                c = rng.normal(size=len(VS)); c /= np.linalg.norm(c)
                g = tuple(sum(ci*np.asarray(gg[k]) for ci, gg in zip(c, VS)) for k in range(3))
                err['lead'] = max(err['lead'], abs(g[0]) - 1/S[1])
                D = np.linalg.norm([ev(gg, y) for gg in VS])
                dm = dist_maxdist(S, y)
                err['D'] = max(err['D'], abs(D - dm[0]*dm[1]/S[1])/(1+D))
                nu = ng(g, x)
                err['l1iii'] = max(err['l1iii'], abs(nu@(x1-x)) - (x1-x)@(x1-x)/(2*S[1]))
                # Lemma 3
                ct = rng.normal(size=len(VT)); ct /= np.linalg.norm(ct)
                gp = tuple(sum(ci*np.asarray(gg[k]) for ci, gg in zip(ct, VT)) for k in range(3))
                nup = ng(gp, y)
                vals = np.array([ev(gg, y) for gg in VS]); cc = vals/np.linalg.norm(vals)
                gm = tuple(sum(ci*np.asarray(gg[k]) for ci, gg in zip(cc, VS)) for k in range(3))
                lam = -gp[0]/2 - form(gm, gp)/ev(gm, y)
                for xx in (x, x1):
                    iota = (xx-y)/((xx-y)@(xx-y))
                    th = theta(S, T, xx, y)
                    lhs = abs(nup@iota - lam); rhs = th/D
                    err['l3'] = max(err['l3'], (lhs-rhs)/(1+rhs))
                    l3_ratio = max(l3_ratio, lhs/rhs)
                # second derivation: iota_y(S) is a sphere of radius 1/D and lam = <nu', centre>
                w = rng.normal(size=(S[2].shape[1]+3, S[2].shape[1])); w /= np.linalg.norm(w, axis=1)[:, None]
                pts = S[0] + S[1]*w@S[2].T
                im = (pts-y)/np.sum((pts-y)**2, axis=1)[:, None]
                # centre of the image sphere: solve 2<X_i-X_0, C> = |X_i|^2-|X_0|^2 inside the affine hull
                U = im[1:]-im[0]
                # affine hull basis
                uu, ss, vv = np.linalg.svd(U, full_matrices=False)
                B = vv[:S[2].shape[1]].T
                rhs2 = 0.5*np.sum((im[1:]-im[0])**2, axis=1)
                coef = np.linalg.lstsq(U@B, rhs2, rcond=None)[0]
                C0 = im[0] + B@coef
                rad = np.linalg.norm(im[0]-C0)
                err['inv'] = max(err['inv'], abs(rad*D-1), abs(nup@C0-lam)*D)
                if p+q <= d-1:
                    err['th1'] = max(err['th1'], abs(theta(S, T, x, y)-1))
                err['thSS'] = max(err['thSS'], abs(theta(S, S, x, x1)-1))
                # sphere containing S : same centre/radius, larger P
                if p+1 < d:
                    z, R, P, N = S
                    # generic (p+1)-sphere through S: centre z+t n, radius sqrt(R^2+t^2)
                    t = rng.normal(); n = N[:, 0]
                    P2 = np.column_stack([P, n]); N2 = N[:, 1:]
                    S2 = (z+t*n, np.sqrt(R*R+t*t), P2, N2)
                    yy = rand_pt(S2)
                    err['thincl'] = max(err['thincl'], abs(theta(S, S2, x, yy)-1))
print({k: float('%.2e' % v) for k, v in err.items()}, 'max ratio lhs/rhs Lemma 3 = %.6f' % l3_ratio)

# ---------- A3 : Lemma 4 -------------
worst = 0
for d in (2, 3, 4):
    for p in range(1, d):
        for q in range(1, d):
            for rep in range(400):
                S = rand_sphere(d, p); T = rand_sphere(d, q)
                x = rand_pt(S); y = rand_pt(T)
                # nearby points on the spheres
                def near(S, x, eps):
                    z, R, P, N = S
                    v = x-z+eps*P@rng.normal(size=P.shape[1]); v = P@(P.T@v)
                    return z+R*v/np.linalg.norm(v)
                eps = 10**rng.uniform(-5, -0.5)
                x1 = near(S, x, eps*S[1]); y1 = near(T, y, eps*T[1])
                if min(np.linalg.norm(x-y), np.linalg.norm(x1-y1)) < 0.25: continue
                lhs = abs(theta(S, T, x, y)-theta(S, T, x1, y1))
                rhs = np.linalg.norm(x-x1)/S[1]+np.linalg.norm(y-y1)/T[1]
                worst = max(worst, lhs/rhs)
print('Lemma 4: worst quotient (R<=2, |x-y|>=0.25): %.3f' % worst)
