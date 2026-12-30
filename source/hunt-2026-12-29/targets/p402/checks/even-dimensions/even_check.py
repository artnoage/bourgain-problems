"""Sanity checks (floating point, no part of any proof) of the exact identities used for even d."""
import numpy as np
rng = np.random.default_rng(1)

def R(v):
    v = np.asarray(v); return np.eye(len(v)) - 2*np.outer(v, v)/(v@v)
def J(v): return v/(v@v)
def randO(d):
    q, r = np.linalg.qr(rng.normal(size=(d, d))); return q*np.sign(np.diag(r))
def vv(x): return np.concatenate([x, [x@x, 1.0]])
def D(x):
    d = len(x); M = np.zeros((d+2, d)); M[:d] = np.eye(d); M[d] = 2*x; return M
def orth(A): return np.linalg.qr(A)[0]
def dist_to(x, A):
    Q = orth(A); return np.linalg.norm(x - Q@(Q.T@x))
def F(x, U): return np.column_stack([vv(x), D(x)@U])
def act(g, x): p, lam, O, q = g; return p + lam*O@J(x-q)
def tilde(g):
    p, lam, O, q = g; d = len(p)
    def T(b):
        M = np.eye(d+2); M[:d, d+1] = b; M[d, :d] = 2*b; M[d, d+1] = b@b; return M
    S = np.zeros((d+2, d+2)); S[:d, :d] = O; S[d, d] = lam; S[d+1, d+1] = 1/lam
    I = np.eye(d+2); I[[d, d+1]] = I[[d+1, d]]
    return T(p)@S@I@T(-q)

err = {k: 0.0 for k in ["compO", "complam", "compp", "compq", "tilde", "tildeF", "I", "inv", "vJ", "Bform"]}
for d in (4, 6):
    p_ = d//2
    for _ in range(200):
        g1 = (rng.normal(size=d), .3, randO(d), rng.normal(size=d))
        g2 = (rng.normal(size=d), .2, randO(d), rng.normal(size=d))
        e = g2[0]-g1[3]
        lam = g1[1]*g2[1]/(e@e); O = g1[2]@R(e)@g2[2]
        pg = act(g1, g2[0])
        # q_g = g2^{-1}(q_{g1}); g^{-1}(y) = q + lam O^T J(y-p)
        qg = g2[3] + g2[1]*g2[2].T@J(g1[3]-g2[0])
        x = rng.normal(size=d)
        err["compO"] = max(err["compO"], np.linalg.norm(act((pg, lam, O, qg), x) - act(g1, act(g2, x))))
        G = tilde(g1); dg = g1[1]/((x-g1[3])@(x-g1[3]))
        err["tilde"] = max(err["tilde"], np.linalg.norm(G@vv(x) - vv(act(g1, x))/dg)/np.linalg.norm(G@vv(x)))
        U = orth(rng.normal(size=(d, p_)))
        A = orth(G@F(x, U)); B = orth(F(act(g1, x), g1[2]@R(x-g1[3])@U))
        err["tildeF"] = max(err["tildeF"], np.linalg.norm(A@A.T-B@B.T, 2))
        y = rng.normal(size=d)
        err["I"] = max(err["I"], max(dist_to(c, np.column_stack([F(x, U), vv(y)])) for c in F(y, R(y-x)@U).T))
        q1, q2, P = rng.normal(size=(3, d)); yy = J(P-q1); z2 = J(q2-q1)
        err["inv"] = max(err["inv"], np.linalg.norm(R(P-q2)@R(P-q1) - R(q2-q1)@R(yy-z2)))
        o = np.zeros(d+2); o[d] = 1
        err["vJ"] = max(err["vJ"], np.linalg.norm((yy@yy)*vv(q1+J(yy)) - (yy@yy)*vv(q1) - D(q1)@yy - o))
        Bf = lambda a, b: a[d]*b[d+1]+b[d]*a[d+1]-2*a[:d]@b[:d]
        err["Bform"] = max(err["Bform"], abs(Bf(vv(x), vv(y)) - (x-y)@(x-y)))
print({k: float("%.1e" % v) for k, v in err.items() if k not in ("complam", "compp", "compq")})

# Rigidity: directions e with R_e V1 = V2'. (a) V2' = R_{e0} V1 with e0 generic: solutions lie on <= 4 lines.
def angle_to_lines(e, lines): return min(np.sqrt(max(0, 1-(e@l)**2)) for l in lines)
worst = 0; found = 0
for trial in range(40):
    d, p_ = 4, 2
    V1 = orth(rng.normal(size=(d, p_))); e0 = rng.normal(size=d); e0 /= np.linalg.norm(e0)
    V2 = R(e0)@V1; P1 = V1@V1.T; P2 = V2@V2.T; I = np.eye(d)
    Th = (I-P2)@P1; u, s, vt = np.linalg.svd(Th); beta = u[:, 0]; sig = s[0]
    Tp = (I-P1)@P2; alphap = np.linalg.svd(Tp)[2][0]
    ph = np.arcsin(min(1, sig))/2
    lines = [np.cos(f)*alphap + sgn*np.sin(f)*beta for f in (ph, np.pi/2-ph) for sgn in (1, -1)]
    # random minimisation for solutions of R_e V1 = V2
    for st in range(30):
        e = rng.normal(size=d); e /= np.linalg.norm(e)
        f = lambda e: np.linalg.norm((I-P2)@R(e)@V1)**2
        step = .3
        for it in range(4000):
            c = e + step*rng.normal(size=d); c /= np.linalg.norm(c)
            if f(c) < f(e): e = c
            else: step = max(step*.97, 1e-9)
        if f(e) < 1e-12:
            found += 1; worst = max(worst, angle_to_lines(e, lines))
print("solutions found", found, "largest angle to the predicted lines %.1e" % worst)
