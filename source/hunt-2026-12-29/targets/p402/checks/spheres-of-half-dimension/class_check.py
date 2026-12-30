"""Floating-point check of the identities behind Proposition 3 (no part of the proof).
Moebius maps gamma(x) = p + lam * O * J(x-q), J(v)=v/|v|^2, are represented by (p,q,lam,O)."""
import numpy as np
rng = np.random.default_rng(402)

def J(v): return v/np.dot(v, v)
def R(v): return np.eye(len(v)) - 2*np.outer(v, v)/np.dot(v, v)
def app(g, x): p, q, l, O = g; return p + l*O@J(x-q)
def inv(g): p, q, l, O = g; return (q, p, l, O.T)
def mul(g, h):
    """(1.2) of [E]: product g*h."""
    e = h[0]-g[1]
    return (app(g, h[0]), app(inv(h), g[1]), g[2]*h[2]/np.dot(e, e), g[3]@R(e)@h[3])
def rnd(d, lam):
    O, _ = np.linalg.qr(rng.normal(size=(d, d)))
    return (rng.uniform(-1, 1, d), rng.uniform(-1, 1, d), lam, O)
def vec(x): return np.concatenate([x, [np.dot(x, x), 1.0]])
def form(d):
    G = np.zeros((d+2, d+2)); G[:d, :d] = -2*np.eye(d); G[d, d+1] = G[d+1, d] = 1; return G
def lin(g, d):
    """matrix of g~ with g~ v(x) = |g'(x)|^{-1} v(g x), from d+2 points."""
    X = rng.uniform(-3, 3, (d+2, d))
    A = np.array([vec(x) for x in X]).T
    B = np.array([np.dot(x-g[1], x-g[1])/g[2]*vec(app(g, x)) for x in X]).T
    return B@np.linalg.inv(A)

worst = dict(product=0., form=0., rel25=0., bil=0.)
for d in (4, 5, 6):
    G = form(d)
    for trial in range(200):
        g, c, h = rnd(d, .3), rnd(d, .2), rnd(d, .25)
        gc = mul(g, c)
        x = rng.uniform(-3, 3, d)
        a, b = app(gc, x), app(g, app(c, x))
        worst['product'] = max(worst['product'], np.linalg.norm(a-b)/(1+np.linalg.norm(b)))
        ct = lin(c, d); ci = np.linalg.inv(ct)
        worst['form'] = max(worst['form'], np.abs(ct.T@G@ct-G).max()/np.abs(ct).max()**2)
        # (2.5): v(q_{gc})/lam_{gc} = c~^{-1} v(q_g)/lam_g  (the powers of the scales cancel)
        L = vec(gc[1])/gc[2]; Rr = ci@vec(g[1])/g[2]
        worst['rel25'] = max(worst['rel25'], np.linalg.norm(L-Rr)/np.linalg.norm(L))
        # B(v(z), v(q_{gc})/lam_{gc}) = |(c^{-1})'(u)| |u-q_g|^2/lam_g,  z=c^{-1}(u), u=p_h
        u = h[0]; z = app(inv(c), u); der = c[2]/np.dot(u-c[0], u-c[0])
        lhs = vec(z)@G@L; rhs = der*np.dot(u-g[1], u-g[1])/g[2]
        worst['bil'] = max(worst['bil'], abs(lhs-rhs)/abs(rhs))
print("largest relative errors:", worst)
