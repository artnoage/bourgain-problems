"""End-to-end model test of Prop. 18 with whole words.
Fix k = first K letters (random).  Sample many continuations e_{K+1}...e_m from the Gibbs-Markov chain of the group.  For every heavy circle L of
list 2 (generating circles and their images under one letter) with dist(q_m, L) <= eps choose x in the limit set on L; then L_m is (up to eps)
equal to L iff n_m = +-dir(L at q_m), i.e. iff the normal n^ of the left side is O_m dir(L, q_m); by (5.4) this is equivalent to
n_K = direction at y_K of the circle R_K(L).  So for a fixed k the elements of the set O with a given n^ are the samples whose n_K lies in one
eps-ball of S^2/+-.  We take for every k and eps the WORST n^ for
   (imp)  samples with at least one time K <= i < m that is not pure at eps^0.7 (no circle of list 3 near x_i and y_i),
   (pure) samples with all times pure,
and print the shares (relative to all continuations), mean and maximum over the words k.
Prop. 18 predicts: (imp) tends to 0 like a power of eps."""
import numpy as np, sys, itertools
from moeb import *
cfg = sys.argv[1]; seed = int(sys.argv[2]); NS = int(sys.argv[3]); NKW = int(sys.argv[4]); rng = np.random.default_rng(seed); np.seterr(all='ignore')
E = np.eye(4)
def circ(a, b): return lambda t: (np.cos(t)*a+np.sin(t)*b, -np.sin(t)*a+np.cos(t)*b)
class Circle:
    def __init__(s, a, b, c):
        u, v = b-a, c-a; w = np.cross(u, v); s.nu = w/np.linalg.norm(w)
        s.c = a+np.cross(w, u)*(v@v)/(2*(w@w))+np.cross(v, w)*(u@u)/(2*(w@w)); s.rad = np.linalg.norm(a-s.c)
    def dist(s, X):
        v = np.atleast_2d(X)-s.c; h = v@s.nu; p = np.linalg.norm(v-h[:, None]*s.nu, axis=1); return np.hypot(h, p-s.rad)
    def tan(s, X):
        t = np.cross(s.nu, X-s.c); return t/np.linalg.norm(t, axis=-1, keepdims=True)
    def pts(s): a = np.linalg.svd(s.nu[None, :])[2][1:]; return [s.c+s.rad*(np.cos(t)*a[0]+np.sin(t)*a[1]) for t in (0., 2.1, 4.2)]
    def image(s, g): return Circle(*[g(p) for p in s.pts()])
def gens_circle(C, k, refl, kap):
    th = (np.arange(2*k)+0.25*rng.random(2*k))*2*np.pi/(2*k)+rng.random(); perm = rng.permutation(2*k); out = []
    for j in range(k):
        (x, tx), (y, ty) = C(th[perm[2*j]]), C(th[perm[2*j+1]])
        out.append(loxo(st(y), st(x), kap*np.exp(rng.uniform(-.3, .3)), rot_about(rng, dst(x, tx), refl)))
    return out
def gens_sphere(nu, k, refl, kap, sep=.75):
    pts = []
    while len(pts) < 2*k:
        x = rng.normal(size=4); x -= (x@nu)*nu; x /= np.linalg.norm(x)
        if all(np.linalg.norm(x-z) > sep for z in pts): pts.append(x)
    return [loxo(st(pts[2*j+1]), st(pts[2*j]), kap*np.exp(rng.uniform(-.3, .3)), rot_about(rng, dst(pts[2*j], nu), refl)) for j in range(k)]
C1, C2, C3, S3, kap = circ(E[0], E[1]), circ(E[2], E[3]), circ(E[0], E[2]), E[3], 150.
fams = {'linked': ([('c', C1), ('c', C2)], [0, 1], False), 'linkedrefl': ([('c', C1), ('c', C2)], [0, 1], True),
        'sphere+circle': ([('c', C2), ('s', S3)], [0], True), 'orthcircles': ([('c', C1), ('c', C3)], [0, 1], True),
        'insphere': ([('c', C1), ('s', S3)], [0], True), 'sphere_containing_C1_+C2': ([('c', C2), ('s', E[2]), ('c', C1)], [0, 2], True)}[cfg]
fam = [gens_circle(o, 3, fams[2], kap) if t == 'c' else gens_sphere(o, 4, fams[2], kap) for t, o in fams[0]]
cf = fams[1]; circles = [Circle(*[st(fams[0][a][1](t)[0]) for t in (0.3, 2.2, 4.5)]) for a in cf]
letters, typ = [], []
for a, F in enumerate(fam):
    for g in F: letters += [g, g.inv()]; typ += [a, a]
typ = np.array(typ); n = len(letters); inv = np.arange(n) ^ 1
P = np.array([g.p for g in letters]); Q = np.array([g.q for g in letters]); lam = np.array([g.lam for g in letters]); O = np.array([g.O for g in letters])
D2 = ((P[None]-Q[:, None])**2).sum(2); mask = np.ones((n, n)); mask[np.arange(n), inv] = 0; D2[np.arange(n), inv] = 1.
def spec(d):
    A = mask*(lam[None]/D2)**d; w, U = np.linalg.eig(A); k = np.argmax(w.real); return w[k].real, np.abs(U[:, k].real), A
lo, hi = .01, 3.
for _ in range(50):
    mid = (lo+hi)/2; lo, hi = (mid, hi) if spec(mid)[0] > 1 else (lo, mid)
ev, h, A = spec(lo); T = A*h[None]; T /= T.sum(1, keepdims=True); pi = np.linalg.matrix_power(T, 300)[0]
def step(cur, M):
    c = np.cumsum(M[cur], 1); c[c[:, -1] == 0] = 1.; return np.minimum((rng.random(len(cur))[:, None]*c[:, -1:] > c).sum(1), n-1)
def app(j, X): v = X-Q[j]; return P[j]+lam[j][:, None]*np.einsum('kab,kb->ka', O[j], v)/(v**2).sum(1)[:, None]
def push(j, X, d): v = X-Q[j]; w = d-2*((v*d).sum(1)/(v**2).sum(1))[:, None]*v; return np.einsum('kab,kb->ka', O[j], w)
# heavy circles: (base circle index, letter or -1)
list2 = [(c, -1) for c in range(len(cf))]+[(c, g) for c in range(len(cf)) for g in range(n) if typ[g] != cf[c]]
circ2 = [circles[c] if g < 0 else circles[c].image(letters[g]) for c, g in list2]
circ3 = list(circ2)+[circ2[k].image(letters[g]) for k in range(len(circles), len(circ2)) for g in range(n) if g != inv[list2[k][1]]]
Tf = [T*(typ == a)[None] for a in range(len(fam))]
S_ = 6                                                    # letters after k
def pointsOn(c, start, m=6):                              # random points of the limit set on circle c, first letter compatible with the letters `start`
    cur = start; seq = []
    for _ in range(m): cur = step(cur, Tf[cf[c]]); seq.append(cur)
    C = circles[c]; X = np.repeat((C.c+C.rad*np.linalg.svd(C.nu[None, :])[2][1])[None], len(start), 0)
    for j in seq[::-1]: X = app(j, X)
    return X
def best(v, ep):
    if len(v) == 0: return 0
    vv = v*np.sign(v[np.arange(len(v)), np.argmax(np.abs(v), 1)])[:, None]; b = 0
    for sh in (0., .5):
        k = np.floor(vv/(2*ep)+sh).astype(np.int64); key = (k[:, 0]*1000003+k[:, 1])*998244353+k[:, 2]
        u, iv, c = np.unique(key, return_inverse=True, return_counts=True)
        for j in np.argsort(-c)[:3]:
            cen = vv[iv == j].mean(0); cen /= np.linalg.norm(cen); b = max(b, (np.minimum(((v-cen)**2).sum(1), ((v+cen)**2).sum(1)) <= ep**2).sum())
    return b
eps_list = [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7]; res = np.zeros((NKW, len(eps_list), 4))
print(f'config {cfg} seed {seed}: {n} letters, lambda in [{lam.min():.1e},{lam.max():.1e}], delta ~ {lo:.3f}, lists {len(circ2)}, {len(circ3)}; {NKW} words k of length 5, {NS} continuations of length {S_}')
def dists(X): return np.array([c.dist(X) for c in circ3])
for a in range(NKW):
    w = np.array([rng.choice(n, p=pi)]); seq = [w[0]]
    for _ in range(4): w = step(w, T); seq.append(w[0])
    y = Q[seq[0]].copy()
    for j in seq[1:]: y = letters[j].inv()(y)
    cont = np.zeros((NS, S_), int); cur = np.full(NS, seq[-1])
    for k in range(S_): cur = step(cur, T); cont[:, k] = cur
    Y = [np.repeat(y[None], NS, 0)]
    for k in range(S_): Y.append(app(inv[cont[:, k]], Y[-1]))
    recs = []                                             # for each heavy circle L near q_m: n_K, dist(q_m,L), purity defect at every time
    for (c, g), C in zip(list2, circ2):
        d = C.dist(Y[-1]); s = np.where(d <= .1)[0]
        if len(s) == 0: continue
        last = cont[s, -1]
        if g >= 0:
            s = s[last != inv[g]] if False else s; last = cont[s, -1]
            X = pointsOn(c, np.full(len(s), g)); X = app(np.full(len(s), g), X)      # x = g(x'), x' on the base circle
            ok = last != inv[g]                                                      # x must stay away from q_{e_m}
        else:
            X = pointsOn(c, last); ok = np.ones(len(s), bool)
        s, X = s[ok], X[ok]
        if len(s) == 0: continue
        dd = C.tan(X); defect = np.zeros(len(s))
        for k in range(S_-1, -1, -1):
            dd = push(cont[s, k], X, dd); X = app(cont[s, k], X)
            defect = np.maximum(defect, np.maximum(dists(X), dists(Y[k][s])).min(0))
        u = X-Y[0][s]; nn = dd-2*((u*dd).sum(1)/(u**2).sum(1))[:, None]*u; nn /= np.linalg.norm(nn, axis=1)[:, None]
        recs.append((nn, d[np.isin(np.arange(NS), s)], defect))
    if not recs: continue
    nn = np.concatenate([r[0] for r in recs]); dq = np.concatenate([r[1] for r in recs]); de = np.concatenate([r[2] for r in recs])
    for b, ep in enumerate(eps_list):
        near = dq <= ep; imp = de > ep**.7
        res[a, b] = [best(nn[near & imp], ep)/NS, best(nn[near & ~imp], ep)/NS, (near & imp).sum()/NS, (near & ~imp).sum()/NS]
print('   eps      worst n^, some time not pure: mean / max      worst n^, all times pure: mean / max      all n^: not pure, pure')
for b, ep in enumerate(eps_list):
    m, M = res[:, b].mean(0), res[:, b].max(0); print(f'  {ep:6.0e}     {m[0]:.5f} / {M[0]:.5f}                          {m[1]:.5f} / {M[1]:.5f}                     {m[2]:.4f}  {m[3]:.4f}')
m0, m1 = res[:, 0].mean(0), res[:, -1].mean(0); print(f'  exponents from eps=1e-1 to 1e-7: not pure {np.log(m0[0]/max(m1[0], 1e-9))/np.log(1e6):.2f}, pure {np.log(m0[1]/max(m1[1], 1e-9))/np.log(1e6):.2f}')
