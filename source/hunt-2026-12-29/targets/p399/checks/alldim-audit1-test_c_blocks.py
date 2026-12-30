"""Block norms N(m) of (4.2) for real round spheres and the real phase 2 log|x-y|, cases (g1)-(g4) of Lemma 12 (own code).

N(m) is approximated by sampling x at r^d points per cube A' (r=1 or 2) and y at the centres of the cubes B:
   N(m)^2 = || (r L)^{-d/2} [exp(i(Phi(x,y_B)-Phi(x,y_B'))/h)]_{x in G, B in H} ||^2 .
Geometry: x near xc, y near yc, |xc-yc| ~ 1. A has side a, B' has side bp, h = a*bp/L.
"""
import numpy as np, sys
from numpy.linalg import norm
rng = np.random.default_rng(3)

class Sph:
    def __init__(s, z, R, P):
        s.z = np.asarray(z, float); s.R = float(R)
        Q, _ = np.linalg.qr(np.asarray(P, float).T, mode='complete')
        k = np.asarray(P).shape[0]
        s.P = Q[:, :k]; s.N = Q[:, k:]
    def nearest(s, X):
        V = X-s.z; W = V@s.P; n = norm(W, axis=1); n[n == 0] = 1
        return s.z + s.R*(W/n[:, None])@s.P.T
    def dist(s, X):
        return norm(X-s.nearest(X), axis=1)
    def normals(s, X):   # X on the sphere: array (m, d, codim)
        w = (X-s.z)/s.R
        return np.concatenate([w[:, :, None], np.repeat(s.N[None], len(X), 0)], axis=2)

def theta(S, T, X, y):
    """theta_{S,T}(x,y), x in rows of X (on S), y on T"""
    E = X-y; E /= norm(E, axis=1)[:, None]
    A = S.normals(X); B = T.normals(y[None])[0]
    RB = B[None]-2*E[:, :, None]*np.einsum('md,dk->mk', E, B)[:, None, :]
    M = np.einsum('mdi,mdj->mij', A, RB)
    return np.linalg.svd(M, compute_uv=False)[:, 0]

def grid(c, side, L, r=1):
    d = len(c); t = (np.arange(L*r)+0.5)/(L*r)*side-side/2
    G = np.stack(np.meshgrid(*([t]*d), indexing='ij'), -1).reshape(-1, d)
    return G+c

def opnorm(X, Y, ybp, h, scale):
    # matrix exp(i(Phi(x,yB)-Phi(x,yB'))/h)
    if len(X) == 0 or len(Y) == 0: return 0.0
    def block(Xc):
        D = ((Xc[:, None, :]-Y[None])**2).sum(-1); D0 = ((Xc-ybp)**2).sum(-1)
        return np.exp(1j*(np.log(D)-np.log(D0)[:, None])/h)
    if len(X)*len(Y) <= 6e7:
        M = block(X)
        f = lambda v: M@v; g = lambda u: M.conj().T@u
    else:
        ch = max(1, int(2e7//len(Y)))
        parts = [X[i:i+ch] for i in range(0, len(X), ch)]
        f = lambda v: np.concatenate([block(p)@v for p in parts])
        def g(u):
            out = 0; i = 0
            for p in parts:
                out = out + block(p).conj().T@u[i:i+len(p)]; i += len(p)
            return out
    v = rng.normal(size=len(Y))+1j*rng.normal(size=len(Y)); v /= norm(v)
    old = 0
    for it in range(60):
        u = f(v); w = g(u); lam = norm(w); v = w/lam
        if abs(lam-old) < 1e-4*lam and it > 8: break
        old = lam
    return np.sqrt(lam)*scale

def cubes_mask(XA, side_small, S, cond=None):
    """centres XA of small cubes; 1 if S meets 3A' (approx. by nearest point in sup norm), and cond(nearest point)"""
    p = S.nearest(XA)
    ok = np.abs(p-XA).max(axis=1) <= 1.5*side_small
    if cond is not None:
        c = np.zeros(len(XA), bool); c[ok] = cond(p[ok]); ok = c
    return ok

def orth(d, seed):
    Q, _ = np.linalg.qr(np.random.default_rng(seed).normal(size=(d, d))); return Q

# ------------------------------------------------------------------------------------------------------------------
def case_g2(d, p, q, L, Rrel, eps, a=0.15, seed=0, sharp=True, r=1):
    """S young (radius Rrel*a, inside A), S' flat in B', y_* in S' fixed, x restricted to theta < eps"""
    xc = np.zeros(d); yc = np.zeros(d); yc[0] = 1.0
    bp = 1.0/L; h = a*bp/L
    Q = orth(d, seed+100)
    S = Sph(xc, Rrel*a, Q[:p+1])
    Q2 = orth(d, seed+200)
    RT = 1.5
    # S' through yc with radius RT
    P2 = Q2[:q+1]; w = P2[0]; T = Sph(yc-RT*w, RT, P2)
    XA = grid(xc, a, L)
    cond = (lambda P: theta(S, T, P, yc) < eps) if eps is not None else None
    m1 = cubes_mask(XA, a/L, S, cond)
    YB = grid(yc, bp, L); m2 = cubes_mask(YB, bp/L, T)
    X = XA[m1]
    if r > 1:
        off = grid(np.zeros(d), a/L, r); X = (X[:, None]+off[None]).reshape(-1, d)
    Nm = opnorm(X, YB[m2], yc, h, (r*L)**(-d/2))
    return Nm, m1.sum(), m2.sum()

def case_g1(d, p, q, L, th, seed=0, r=1):
    """both flat; the angle theta is prescribed by rotating S"""
    # brute force: choose S' and rotate S until theta ~ th at centre
    xc = np.zeros(d); yc = np.zeros(d); yc[0] = 1.0
    a = 1.0/L; bp = 1.0/L; h = a*bp/L
    Q2 = orth(d, seed+300); RT = 1.5
    T = Sph(yc-RT*Q2[0], RT, Q2[:q+1])
    NT = T.normals(yc[None])[0]; e = np.zeros(d); e[0] = 1
    RN = NT-2*np.outer(e, e@NT)            # columns span R_e N_yS'
    # tangent space of S: contains (up to angle th) R_e N: choose normal space nearly orthogonal to RN
    comp = np.linalg.qr(np.column_stack([RN, np.random.default_rng(seed).normal(size=(d, d-RN.shape[1]))]))[0]
    k = RN.shape[1]; c = d-p              # codim of S
    if c > d-k: return None
    Ns = comp[:, k:k+c].copy()
    Ns[:, 0] = np.sqrt(1-th*th)*Ns[:, 0]+th*comp[:, 0]
    B = np.linalg.qr(np.column_stack([Ns, np.random.default_rng(seed+1).normal(size=(d, d-c))]))[0]
    Ns = B[:, :c]; Ts = B[:, c:]
    S = Sph(xc-RT*Ns[:, 0], RT, np.column_stack([Ns[:, 0], Ts]).T)
    t0 = theta(S, T, xc[None], yc)[0]
    XA = grid(xc, a, L); YB = grid(yc, bp, L)
    m1 = cubes_mask(XA, a/L, S); m2 = cubes_mask(YB, bp/L, T)
    Nm = opnorm(XA[m1], YB[m2], yc, h, L**(-d/2))
    return Nm, t0, m1.sum(), m2.sum()

def case_g4(d, L, eps, seed=0, bp=0.35):
    """S and S' orthogonal (d-1)-spheres, x in S near S', y in S' near S (distance < eps), S flat in A, S' not flat in B'"""
    a = 1.0/L; h = a*bp/L
    z = np.zeros(d); S = Sph(z, 1.0, np.eye(d))
    r2 = 0.8; c = np.zeros(d); c[0] = np.sqrt(1+r2*r2)
    T = Sph(c, r2, np.eye(d))
    # S cap S': |x|=1, x_0 = 1/c0 ; two far apart points on it
    x0 = 1/c[0]; rho = np.sqrt(1-x0*x0)
    xc = np.zeros(d); xc[0] = x0; xc[1] = rho
    yc = np.zeros(d); yc[0] = x0; yc[1] = -rho
    if d > 2: # avoid the antipodal position
        yc[1] = -rho*np.cos(0.7); yc[2] = rho*np.sin(0.7)
    XA = grid(xc, a, L); YB = grid(yc, bp, L)
    m1 = cubes_mask(XA, a/L, S)
    m2 = cubes_mask(YB, bp/L, T, (lambda P: S.dist(P) < eps) if eps is not None else None)
    Nm = opnorm(XA[m1], YB[m2], yc, h, L**(-d/2))
    return Nm, m1.sum(), m2.sum()

if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'g1':
        for (d, p, q) in [(2, 1, 1), (3, 1, 2), (3, 2, 2)]:
            print('case g1  d,p,q =', d, p, q)
            for th in (1.0, 0.5, 0.2, 0.05, 0.0):
                row = []
                for L in ((16, 32, 64, 128) if d == 2 else (8, 16, 32)):
                    o = case_g1(d, p, q, L, th)
                    if o is None: row.append('n/a'); continue
                    pred = min(1, 1/np.sqrt(L*max(o[1], 1e-9)))
                    row.append('L=%d N=%.3f th=%.3f N/pred=%.2f' % (L, o[0], o[1], o[0]/pred))
                print('  th', th, ' | '.join(row), flush=True)
    if what == 'g2':
        for (d, p, q) in [(2, 1, 1), (3, 2, 1), (3, 1, 2), (3, 2, 2)]:
            print('case g2  d,p,q =', d, p, q)
            for Rrel in (0.45, 1.5):
                for epsf in (None, 0.5, 0.25, 0.125, 'L'):
                    row = []
                    for L in ((16, 32, 64, 128) if d == 2 else (8, 16, 32)):
                        eps = {'L': 2.0/L}.get(epsf, epsf)
                        o = case_g2(d, p, q, L, Rrel, eps)
                        pred = 1 if eps is None else np.sqrt(eps*Rrel+1/L)
                        row.append('L=%d N=%.3f N/pred=%.2f (#G %d #H %d)' % (L, o[0], o[0]/pred, o[1], o[2]))
                    print('  Rrel', Rrel, 'eps', epsf, ' | '.join(row), flush=True)
    if what == 'g4':
        for d in (2, 3):
            print('case g4  d =', d)
            for epsf in (None, 0.1, 0.05, 0.025, 'L'):
                row = []
                for L in ((16, 32, 64, 128) if d == 2 else (8, 16, 32)):
                    eps = {'L': 0.35/L}.get(epsf, epsf)
                    o = case_g4(d, L, eps)
                    pred = 1 if eps is None else np.sqrt(eps/0.35+1/L)
                    row.append('L=%d N=%.3f N/pred=%.2f (#G %d #H %d)' % (L, o[0], o[0]/pred, o[1], o[2]))
                print('  eps', epsf, ' | '.join(row), flush=True)
