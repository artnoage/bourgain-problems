"""Audit test 3: the inequalities of Lemma 1 (w>0), Lemma 2(a) (inclusion used), Lemma 3 (b)-(e).
For each inequality LHS <= C*RHS the largest observed ratio is printed for several sizes of the perturbation.
A true statement gives ratios that stay bounded when the perturbation tends to 0.  numpy double precision."""
import numpy as np
from scipy.linalg import expm, null_space
rng = np.random.default_rng(4021)
def orth(n): return np.linalg.qr(rng.normal(size=(n, n)))[0]
def oq(M): return np.linalg.qr(M)[0]
def P(B): return B@B.T
def dist(A, B): return np.linalg.norm(P(oq(A)) - P(oq(B)), 2)
def J(v): return v/(v@v)
def V(x): return np.concatenate([x, [x@x, 1.]])
def D(x, H): return np.vstack([H, 2*(x@H)[None, :], np.zeros((1, H.shape[1]))])
def F(x, U): return np.column_stack([V(x), D(x, U)])
def form(d):
    B = np.zeros((d+2, d+2)); B[:d, :d] = -2*np.eye(d); B[d, d+1] = B[d+1, d] = 1; return B
def dirL(L, x):
    d = len(x); B = oq(L); a = B.T@form(d)@V(x); K = B@null_space(a[None, :]); us = K[:d] - np.outer(x, K[d+1])
    u, s, _ = np.linalg.svd(us); k = L.shape[1] - 2
    return u[:, :k], np.linalg.norm(a), s
def ball(d, r=1.): v = rng.normal(size=d); return r*v/np.linalg.norm(v)*rng.random()**(1/d)
def near(M, t):
    n = M.shape[0]; X = rng.normal(size=(n, n)); X -= X.T
    if rng.random() < .5:
        a, b = rng.normal(size=n), rng.normal(size=n); X = np.outer(a, b) - np.outer(b, a)
    return expm(t*X/np.linalg.norm(X, 2))@M
def dv(x, L): v = V(x); return np.linalg.norm(v - P(oq(L))@v)
c1 = .3
def far(d, q):
    while True:
        x = ball(d)
        if np.linalg.norm(x - q) >= c1: return x
out = {}
def rec(name, t, val): out.setdefault(name, {}); out[name][t] = max(out[name].get(t, 0), val)
for d, p in [(5, 2), (7, 3), (9, 4), (3, 1)]:
    for t in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5):
        for trial in range(400):
            # Lemma 1
            for l in (0, 1, p-1, p, d-1):
                q = ball(d); x0 = far(d, q); U = orth(d)[:, :l] if l > 0 else np.zeros((d, 0)); z = J(x0 - q)
                e = rng.normal(size=d); e -= P(U)@e if l else 0; e *= t*rng.random()/np.linalg.norm(e)
                z0 = z - e - (U@rng.normal(size=l) if l else 0)
                S = np.column_stack([V(q)] + ([D(q, U)] if l else []) + [D(q, z0[:, None])[:, 0] + np.eye(d+2)[d]])
                w = np.linalg.norm(e); assert np.linalg.matrix_rank(S) == l + 2
                if w > 0: rec('L1 dist(v(x),S)/w, d=%d l=%d' % (d, l), t, dv(x0, S)/w)
            # Lemma 3(b)
            x = ball(d); U = orth(d)[:, :p]; y = far(d, x); L = np.column_stack([F(x, U), V(y)])
            x2 = x + t*ball(d)*rng.choice([0, 1]); y2 = y + t*ball(d); U2 = near(U, t*rng.random())
            L2 = np.column_stack([F(x2, U2), V(y2)])
            a, na, _ = dirL(L, x); b, nb, _ = dirL(L2, x2)
            if min(na, nb) > .05: rec('L3b, d=%d' % d, t, dist(a, b)/(dist(L, L2) + np.linalg.norm(x - x2)))
            # general L (not of the form F+Rv): v(x) in L, other vectors arbitrary
            L = np.column_stack([V(x), rng.normal(size=(d+2, p+1))]); L2 = near(oq(L), t*rng.random()); 
            # force v(x2) in L2: replace the vector of L2 nearest to v(x2)
            v2 = V(x2); B2 = oq(L2); pr = B2.T@v2; Q2 = B2@null_space(pr[None, :]); L2 = np.column_stack([v2, Q2])
            a, na, _ = dirL(L, x); b, nb, _ = dirL(L2, x2)
            if min(na, nb) > .3: rec('L3b general L, d=%d' % d, t, dist(a, b)/(dist(L, L2) + np.linalg.norm(x - x2)))
            # Lemma 3(c): x,y in L^[eps]; build L near a space containing v(x),v(y)
            x = ball(d); y = far(d, x); L0 = np.column_stack([V(x), V(y), rng.normal(size=(d+2, p))]); L = near(oq(L0), t*rng.random())
            eps = max(dv(x, L), dv(y, L))
            B = oq(L); lx, ly = B.T@V(x), B.T@V(y); N = B@null_space(np.vstack([lx, ly])); Lo = np.column_stack([V(x), V(y), N])
            U, _, s = dirL(Lo, y); LL = np.column_stack([F(y, U), V(x)])
            assert dist(Lo, LL) < 1e-7, dist(Lo, LL)
            if eps > 0: rec('L3c, d=%d' % d, t, dist(L, LL)/eps)
            # Lemma 3(d): v(q) in L, x,y in L^[eps]
            q = ball(d); x = far(d, q); y = far(d, q); L0 = np.column_stack([V(q), V(x), V(y), rng.normal(size=(d+2, p-1))]) if p > 1 else np.column_stack([V(q), V(x), V(y)])
            R0 = near(np.eye(d+2), t*rng.random()); L = R0@oq(L0)
            B2 = oq(L); pr = B2.T@V(q); L = np.column_stack([V(q), B2@null_space(pr[None, :])])
            eps = max(dv(x, L), dv(y, L)); U, na, _ = dirL(L, q); z = J(x - q) - J(y - q)
            if eps > 0: rec('L3d, d=%d' % d, t, np.linalg.norm(z - P(U)@z)/eps)
            # Lemma 3(e)
            x = ball(d); y = far(d, x); U = orth(d)[:, :p]; y2 = y + t*ball(d)*rng.choice([0, 1]); U2 = near(U, t*rng.random())
            if np.linalg.norm(x - y2) >= c1:
                rec('L3e, d=%d' % d, t, dist(np.column_stack([F(y, U), V(x)]), np.column_stack([F(y2, U2), V(x)]))/(np.linalg.norm(y - y2) + dist(U, U2)))
            # Lemma 2(a): inclusion L^[w] cap L'^[w] in S1^[3w/s]; omega arbitrary bounded vectors near both spaces
            n = d + 2; m = p + 2; L = oq(rng.normal(size=(n, m))); s = 10**rng.uniform(-3, 0); L2 = near(L, s); s = dist(L, L2)
            w = s*t
            u, sg, vt = np.linalg.svd((np.eye(n) - P(oq(L2)))@L); S1 = L@null_space(vt[0][None, :])
            # adversarial omega: maximise |<l,alpha>| under the constraints -> l = alpha*2w/s direction
            al = L@vt[0]; om = al*(w/s)*rng.random() + S1@rng.normal(size=m-1)*.1
            r = rng.normal(size=n); om = om + w*r/np.linalg.norm(r)*rng.random()
            w0 = max(np.linalg.norm(om - P(L)@om), np.linalg.norm(om - P(oq(L2))@om))
            if w0 > 1e-13: rec('L2a dist(om,S1)*s/w (claim<=3), d=%d' % d, t, np.linalg.norm(om - P(S1)@om)*s/w0)
for k in sorted(out): print('%-48s' % k, '  '.join('%g: %.3g' % (t, v) for t, v in sorted(out[k].items(), reverse=True)))
