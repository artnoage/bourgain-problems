"""T1: numerical tests of the identities in Section 3 and Lemma 9.1 (random spheres of all dimensions, d = 2..5)."""
import numpy as np
rng = np.random.default_rng(1)

def random_sphere(d, p, r=None):
    # sphere of dimension p in R^d: centre z0, radius r, P spanned by p+1 orthonormal vectors
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    P = Q[:, :p+1]; N = Q[:, p+1:]
    z0 = rng.normal(size=d); r = np.exp(rng.normal()*1.5) if r is None else r
    return z0, r, P, N

def point_on(S):
    z0, r, P, N = S
    v = rng.normal(size=P.shape[1]); v /= np.linalg.norm(v)
    return z0 + r*(P @ v)

def basis_V(S):
    # orthonormal basis of V_S for [.,.]: functions g = (a,b,e), g(z)=a|z|^2+2<b,z>+e
    z0, r, P, N = S
    out = []
    # a(|z-z0|^2-r^2) with a = 1/r
    a = 1/r
    out.append((a, -a*z0, a*(z0@z0 - r*r)))
    for i in range(N.shape[1]):
        b = N[:, i]
        out.append((0.0, b, -2*(b@z0)))
    return out

def ev(g, z): return g[0]*(z@z) + 2*(g[1]@z) + g[2]
def form(g, k): return g[1]@k[1] - .5*(g[0]*k[2]+k[0]*g[2])
def comb(c, B):
    return (sum(ci*b[0] for ci, b in zip(c, B)), sum(ci*b[1] for ci, b in zip(c, B)), sum(ci*b[2] for ci, b in zip(c, B)))
def ng(g, z): return g[0]*z + g[1]

maxerr = {k: 0. for k in ['form', 'taylor', 'nsq', 'normal', 'DS', 'upper', 'lower', 'c', 'd', 'inv', 'thin', 'a<=1/r', 'mixed']}
for d in range(2, 6):
    for p in range(1, d):
        for _ in range(300):
            S = random_sphere(d, p); z0, r, P, N = S
            B = basis_V(S)
            G = np.array([[form(g, k) for k in B] for g in B])
            maxerr['form'] = max(maxerr['form'], abs(G-np.eye(len(B))).max())
            c = rng.normal(size=len(B)); c /= np.linalg.norm(c); g = comb(c, B)
            maxerr['a<=1/r'] = max(maxerr['a<=1/r'], abs(g[0])*r-1)
            z, zz = rng.normal(size=d)*2, rng.normal(size=d)*2
            maxerr['taylor'] = max(maxerr['taylor'], abs(ev(g, zz)-(ev(g, z)+2*ng(g, z)@(zz-z)+g[0]*((zz-z)@(zz-z)))))
            maxerr['nsq'] = max(maxerr['nsq'], abs(ng(g, z)@ng(g, z)-(form(g, g)+g[0]*ev(g, z)))/(1+ng(g, z)@ng(g, z)))
            x0, x1 = point_on(S), point_on(S)
            # n_g(x0) is a unit normal vector
            Tn = P @ (np.eye(p+1) - np.outer(P.T@(x0-z0), P.T@(x0-z0))/r**2)  # columns span the tangent space
            maxerr['normal'] = max(maxerr['normal'], abs(np.linalg.norm(ng(g, x0))-1), abs(Tn.T@ng(g, x0)).max())
            nu = ng(g, x0)
            maxerr['d'] = max(maxerr['d'], abs((x1-x0)@nu)-((x1-x0)@(x1-x0))/(2*r))
            # D_S
            y = rng.normal(size=d)*np.exp(rng.normal())
            DS = np.linalg.norm([ev(b, y) for b in B])
            yP = P.T@(y-z0); yN = (y-z0) - P@yP
            dmin = np.hypot(np.linalg.norm(yP)-r, np.linalg.norm(yN)); dmax = np.hypot(np.linalg.norm(yP)+r, np.linalg.norm(yN))
            maxerr['DS'] = max(maxerr['DS'], abs(DS-dmin*dmax/r)/(1+DS))
            maxerr['lower'] = max(maxerr['lower'], (dmin-DS)/(1+DS)); maxerr['upper'] = max(maxerr['upper'], (DS-dmin*(2+dmin/r))/(1+DS))
            maxerr['c'] = max(maxerr['c'], (abs((y-z0)@(y-z0)-r*r)/r-DS)/(1+DS))
            # Lemma 9.1
            y0 = rng.normal(size=d); x = rng.normal(size=d); X = (x-y0)/((x-y0)@(x-y0))
            lhs = ev(g, x)/((x-y0)@(x-y0)); rhs = ev(g, y0)*(X@X)+2*ng(g, y0)@X+g[0]
            maxerr['inv'] = max(maxerr['inv'], abs(lhs-rhs)/(1+abs(lhs)))
            nup = rng.normal(size=d); nup /= np.linalg.norm(nup)
            eps = abs(ev(g, y0))*np.exp(rng.normal()*2-1)
            # exact measure of {t: |q(t)|<=eps}
            A2 = ev(g, y0); A1 = 2*(ev(g, y0)*(X@nup)+ng(g, y0)@nup); A0 = rhs
            def setlen(A2, A1, A0, eps):
                rts = []
                for s in (eps, -eps):
                    disc = A1*A1-4*A2*(A0-s)
                    if disc > 0: rts += [(-A1-np.sqrt(disc))/(2*A2), (-A1+np.sqrt(disc))/(2*A2)]
                rts.sort(); tot = 0
                for u, v in zip(rts, rts[1:]):
                    m = .5*(u+v)
                    if abs(A2*m*m+A1*m+A0) <= eps: tot += v-u
                return tot
            maxerr['thin'] = max(maxerr['thin'], setlen(A2, A1, A0, eps)/(3*np.sqrt(eps/abs(A2)))-1)
            # identity used in my own discussion of degenerate positions: <R_w nu, nu'> = [g,g'] + g(y)g'(x)/(2|x-y|^2)
            S2 = random_sphere(d, rng.integers(1, d)); B2 = basis_V(S2); c2 = rng.normal(size=len(B2)); c2 /= np.linalg.norm(c2); g2 = comb(c2, B2)
            yy = point_on(S2); w = x0-yy; D2 = w@w
            n1, n2 = ng(g, x0), ng(g2, yy)
            maxerr['mixed'] = max(maxerr['mixed'], abs(n1@n2-2*(n1@w)*(n2@w)/D2-(form(g, g2)+ev(g, yy)*ev(g2, x0)/(2*D2)))/(1+abs(form(g, g2))))
for k, v in maxerr.items(): print(f"{k:8s} {v: .3e}")
