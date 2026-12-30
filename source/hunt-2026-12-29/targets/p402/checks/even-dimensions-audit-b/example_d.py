"""Try to build a group in which many g map the tangent space at q_g
of one p-sphere to the normal space at p_g of another one.  d=4, p=2.

In the coordinate x: Sigma=R^2x0, Sigma'=0xR^2 (orthogonal, common points 0 and infinity).
G1 = <h, reflections in spheres centred on Sigma>  preserves Sigma,
G2 = <h, reflections in spheres centred on Sigma'> preserves Sigma',  h(x)=kap*x preserves both,
so 0 and infinity are limit points.  Everything is conjugated by phi(x)=J(x-x0), x0 outside
the limit set, so that the group is normalised (infinity is no limit point).
Maps are matrices in GL(6) acting on v(x)=(x,|x|^2,1).
For g=h1 h2 (h1 in G1, h2 in G2 long words): V=T_{p_g}phi(Sigma), W=T_{q_g}phi(Sigma').
Printed: proportion of ||P_V O_g P_W|| <= rho, and the maximal error of the exact formula
   ||P_V O_g P_W|| = singular value of the mixed Hessian of log|x-y|^2 on T Sigma x T Sigma'
which in the coordinate x is 2|a||b|/(|a|^2+|b|^2), a=q_{h1}, b=p_{h2} (points of Sigma, Sigma').
Floating point; not part of any proof."""
import numpy as np
rng = np.random.default_rng(5)
d = 4
def T(b):
    M = np.eye(d+2); M[:d, d+1] = b; M[d, :d] = 2*b; M[d, d+1] = b@b; return M
def S(l, O=np.eye(d)):
    M = np.zeros((d+2, d+2)); M[:d, :d] = O; M[d, d] = l; M[d+1, d+1] = 1/l; return M
Jm = np.eye(d+2); Jm[d, d] = Jm[d+1, d+1] = 0; Jm[d, d+1] = Jm[d+1, d] = 1
def refl(c, R): return T(c)@S(R*R)@Jm@T(-c)
def v(x): return np.concatenate([x, [x@x, 1.0]])
def act(M, x):
    w = M@v(x); return w[:d]/w[d+1]
def Rm(e): return np.eye(d)-2*np.outer(e, e)/(e@e)
inf = np.zeros(d+2); inf[d] = 1.0
def point(w): return w[:d]/w[d+1]

kap = 9.0
def ring(m, rad, off, pl):
    out = []
    for j in range(m):
        t = 2*np.pi*(j+off)/m
        c = np.zeros(d); c[2*pl], c[2*pl+1] = rad*np.cos(t), rad*np.sin(t); out.append(c)
    return out
def gens(pl):
    # discs in the annulus 1<|x|<9 of the plane pl, pairwise disjoint; two rings
    c1 = ring(7, 1.75, 0.0, pl); c2 = ring(7, 4.5, 0.5, pl)
    return [('r', refl(c, 0.72)) for c in c1]+[('r', refl(c, 1.85)) for c in c2]
H, Hi = S(kap), S(1/kap)
def table(pl):
    g = gens(pl); return [x[1] for x in g]+[H, Hi], len(g)
# disjointness check, including the images of the fundamental annulus
cs = [(c, .72) for pl in (0, 1) for c in ring(7, 1.75, 0, pl)]+[(c, 1.85) for pl in (0, 1) for c in ring(7, 4.5, .5, pl)]
for i, (c, R) in enumerate(cs):
    assert np.linalg.norm(c)-R > 1.0 and np.linalg.norm(c)+R < kap, (np.linalg.norm(c), R)
    for (c2, R2) in cs[:i]:
        assert np.linalg.norm(c-c2) > R+R2, (c, c2)
x0 = np.array([.9, .6, .8, .7]); phi = Jm@T(-x0); phinv = T(x0)@Jm
def word(tab, nr, n, weights):
    """reduced word as a list of indices"""
    out = []; last = None; k = len(tab)
    for _ in range(n):
        while True:
            j = rng.choice(k, p=weights)
            if last is None: break
            if j < nr and j == last: continue
            if {int(j), int(last)} == {nr, nr+1}: continue
            break
        out.append(int(j)); last = j
    return out
def data(M, Mi):
    """p,q,lambda,O of a generator in the coordinate where infinity is no limit point"""
    p = point(M@inf); q = point(Mi@inf)
    x = q+np.array([.3, -.2, .5, .1]); w = M@v(x); D = np.zeros((d, d))
    for i in range(d):
        e = np.zeros(d); e[i] = 1; u = M@np.concatenate([e, [2*x[i], 0.0]])
        D[:, i] = u[:d]/w[d+1]-w[:d]*u[d+1]/w[d+1]**2
    nD = np.linalg.norm(D[:, 0]); lam = nD*((x-q)@(x-q)); return p, q, lam, D/nD@Rm(x-q)
class Tab:
    def __init__(s, pl):
        t, s.nr = table(pl); inv = t[:s.nr]+[t[s.nr+1], t[s.nr]]
        s.raw, s.rawi = t, inv
        s.c = [phi@A@phinv for A in t]; s.ci = [phi@A@phinv for A in inv]
        s.dat = [data(A, B) for A, B in zip(s.c, s.ci)]
def compose(letters):
    """letters: list of (Tab,index).  (1.2): O_{ws}=O_w R_{p_s-q_w} O_s, q_{ws}=s^{-1}(q_w)"""
    q = O = None; ll = 0.0
    for tb, j in letters:
        ps, qs, ls, Os = tb.dat[j]
        if q is None: q, O, ll = qs, Os, np.log(ls)
        else:
            e = ps-q; O = O@Rm(e)@Os; ll += np.log(ls)-np.log(e@e); q = act(tb.ci[j], q)
    tb, j = letters[-1]; p = tb.dat[j][0]
    for tb, j in reversed(letters[:-1]): p = act(tb.c[j], p)
    return p, q, ll, O
def tangent(pl, xi):
    """orthonormal basis of the tangent space at xi=phi(x) of phi(Sigma_pl)"""
    x = point(phinv@v(xi)); x[2*(1-pl):2*(1-pl)+2] = 0
    B = np.zeros((d, 2)); B[2*pl, 0] = B[2*pl+1, 1] = 1
    return Rm(x-x0)@B
tabs = [Tab(0), Tab(1)]
def wt(k, a):
    w = np.ones(k); w[-2:] = a; return w/w.sum()
N = 60000; n1 = n2 = 8; vals = []; form = []; orth = 0; lls = []
W0 = wt(16, 3.)
for it in range(N):
    w1 = [(tabs[0], j) for j in word(tabs[0].raw, tabs[0].nr, n1, W0)]
    w2 = [(tabs[1], j) for j in word(tabs[1].raw, tabs[1].nr, n2, W0)]
    if w1[-1][1] >= 14 and w2[0][1] >= 14 and w1[-1][1] != w2[0][1]: continue   # h h^{-1} at the junction
    p, q, ll, O = compose(w1+w2); lls.append(ll)
    V, W = tangent(0, p), tangent(1, q)
    vals.append(np.linalg.norm(V.T@O@W, 2)); orth = max(orth, np.linalg.norm(O.T@O-np.eye(d)))
    a = x0.copy(); b = x0.copy()
    for tb, j in w1: a = act(tb.rawi[j], a)            # h1^{-1}(x0) = phi^{-1}(q_{h1})
    for tb, j in reversed(w2): b = act(tb.raw[j], b)   # h2(x0) = phi^{-1}(p_{h2})
    A, B = np.linalg.norm(a[:2]), np.linalg.norm(b[2:])
    form.append(2*A*B/(A*A+B*B))
print('words', len(vals), ' log(lambda_g) between', min(lls), 'and', max(lls))
vals = np.array(vals); form = np.array(form)
print('orthogonality defect of O_g', orth, ' median |norm-formula|', np.median(abs(vals-form)), ' 99% quantile', np.quantile(abs(vals-form), .99))
print(' rho      proportion   local exponent')
prev = None
for k in range(0, 13):
    rho = 2.0**-k; pr = (vals <= rho).mean()
    print(f'{rho:8.5f}  {pr:9.6f}  ', '' if prev in (None, 0) or pr == 0 else f'{np.log2(prev/pr):6.3f}'); prev = pr
