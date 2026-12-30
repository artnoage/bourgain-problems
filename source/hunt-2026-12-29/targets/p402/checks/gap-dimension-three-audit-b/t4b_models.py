"""Improved adversarial model test for Prop. 18 (purity measured at the resolution eps, circles treated analytically, larger samples).
Time i in the middle of a word.  Right data: R=e_{i+1}...e_m, x on a heavy circle L (one of the generating circles), x_i=R(x), d = direction of R(L)
at x_i.  Left data: y=q_l and an adversarial normal n=n(y) in S^2/+-.  Compatibility (5.5) at the time i:  |R_{x_i-y}d-n|_pm <= eps.
A pair (y,x_i) is called pure at eps, if y and x_i are within eps^0.7 of one common circle of a list of heavy circles (text: rho^{1-eps''}
against the precision rho^{1-4eps^} of the directions):
 list 1 = the generating circles; list 2 = list 1 and the images of these circles under one letter.
Output: E_y max_n (share of the right data that are compatible and not pure), for both lists, and the same share for pure pairs.
Prop. 18 predicts that the non-pure share tends to 0 like a power of eps, while the pure one need not."""
import numpy as np, sys
from moeb import *
cfg = sys.argv[1]; rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
NR = int(sys.argv[3]) if len(sys.argv) > 3 else 60000; np.seterr(over='ignore')
E = np.eye(4)
def circ(a, b): return lambda t: (np.cos(t)*a+np.sin(t)*b, -np.sin(t)*a+np.cos(t)*b)
class Circle:                                             # round circle in R^3 through three points
    def __init__(s, a, b, c):
        u, v = b-a, c-a; w = np.cross(u, v); s.nu = w/np.linalg.norm(w)
        s.c = a+np.cross(w, u)*(v@v)/(2*(w@w))+np.cross(v, w)*(u@u)/(2*(w@w)); s.rad = np.linalg.norm(a-s.c)
    def dist(s, X):
        v = np.atleast_2d(X)-s.c; h = v@s.nu; p = np.linalg.norm(v-h[:, None]*s.nu, axis=1); return np.hypot(h, p-s.rad)
    def tan(s, x): t = np.cross(s.nu, x-s.c); return t/np.linalg.norm(t)
    def image(s, g):
        a = np.linalg.svd(s.nu[None, :])[2][1:]; pts = [s.c+s.rad*(np.cos(t)*a[0]+np.sin(t)*a[1]) for t in (0., 2.1, 4.2)]
        return Circle(*[g(p) for p in pts])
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
C1, C2, C3 = circ(E[0], E[1]), circ(E[2], E[3]), circ(E[0], E[2]); kap = 150.
S3 = E[3]
def ortho4(): return np.linalg.qr(rng.normal(size=(4, 4)))[0]
def gcirc():                                              # circle of S^3 in general position: cos(a) c + sin(a)(cos t u + sin t v)
    q = ortho4(); a = rng.uniform(.8, 1.4); return lambda t: (np.cos(a)*q[0]+np.sin(a)*(np.cos(t)*q[1]+np.sin(t)*q[2]), -np.sin(t)*q[1]+np.cos(t)*q[2])
def gens_gsphere(nu, hh, k, refl, kap, sep=.7):           # generators preserving the 2-sphere <x,nu>=hh
    pts = []
    while len(pts) < 2*k:
        x = rng.normal(size=4); x -= (x@nu)*nu; x = hh*nu+np.sqrt(1-hh*hh)*x/np.linalg.norm(x)
        if all(np.linalg.norm(x-z) > sep for z in pts): pts.append(x)
    return [loxo(st(pts[2*j+1]), st(pts[2*j]), kap*np.exp(rng.uniform(-.3, .3)), rot_about(rng, dst(pts[2*j], nu-hh*pts[2*j]), refl)) for j in range(k)]
if cfg.startswith('gen'): kap = 400.
fams = {'linked': ([('c', C1), ('c', C2)], [0, 1], False), 'linkedrefl': ([('c', C1), ('c', C2)], [0, 1], True),
        'sphere+circle': ([('c', C2), ('s', S3)], [0], True), 'orthcircles': ([('c', C1), ('c', C3)], [0, 1], True),
        'insphere': ([('c', C1), ('s', S3)], [0], True),
        'gen_circles': ([('c', gcirc()), ('c', gcirc())], [0, 1], True), 'gen_sphere+circle': ([('c', gcirc()), ('g', (ortho4()[0], rng.uniform(-.5, .5)))], [0], True), 'sphere_containing_C1_+C2': ([('c', C2), ('s', E[2]), ('c', C1)], [0, 2], True)}[cfg]
def mk(): return [gens_circle(o, 3, fams[2], kap) if t == 'c' else gens_sphere(o, 4, fams[2], kap) if t == 's' else gens_gsphere(*o, 4, fams[2], kap) for t, o in fams[0]]
def mingap(fam):
    L_ = [h for F in fam for g in F for h in (g, g.inv())]
    return min(np.linalg.norm(L_[j].p-L_[i].q) for i in range(len(L_)) for j in range(len(L_)) if j != i ^ 1)
fam = mk()
for _ in range(400 if cfg.startswith('gen') else 0):
    if mingap(fam) > .2: break
    fam = mk()
print('min |p_j-q_i| =', round(mingap(fam), 3))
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
def step(cur, M):                                         # one Markov step for a vector of states
    c = np.cumsum(M[cur], 1); return np.minimum((rng.random(len(cur))[:, None]*c[:, -1:] > c).sum(1), n-1)
def app(j, X):                                            # apply letters j[k] to the points X[k]
    v = X-Q[j]; return P[j]+lam[j][:, None]*np.einsum('kab,kb->ka', O[j], v)/(v**2).sum(1)[:, None]
def push(j, X, d):
    v = X-Q[j]; w = d-2*((v*d).sum(1)/(v**2).sum(1))[:, None]*v; return np.einsum('kab,kb->ka', O[j], w)
# right data: head (1-3 letters, whole group), then 6 letters of the family of the circle
which = rng.integers(len(cf), size=NR); fa = np.array(cf)[which]; H = 3
head = np.zeros((NR, H), int); head[:, 0] = rng.choice(n, p=pi, size=NR)
for k in range(1, H): head[:, k] = step(head[:, k-1], T)
hl = rng.integers(1, H+1, size=NR)
Tf = np.array([T*(typ == a)[None] for a in range(len(fam))])
cur = head[np.arange(NR), hl-1]; good = Tf[fa, cur].sum(1) > 0
tail = np.zeros((NR, 6), int)
for k in range(6):
    c = np.cumsum(Tf[fa, cur], 1); c[c[:, -1] == 0] = 1.; cur = np.minimum((rng.random(NR)[:, None]*c[:, -1:] > c).sum(1), n-1); tail[:, k] = cur
# a point of the circle deep in the last cylinder: attracting side of the last letter
X = np.array([circles[w].c+circles[w].rad*np.linalg.svd(circles[w].nu[None, :])[2][1] for w in which]); 
dd = np.array([circles[w].tan(x) for w, x in zip(which, X)])
for k in range(5, -1, -1): dd = push(tail[:, k], X, dd); X = app(tail[:, k], X)
for k in range(H-1, -1, -1):
    s = hl > k; dd[s] = push(head[s, k], X[s], dd[s]); X[s] = app(head[s, k], X[s])
dd /= np.linalg.norm(dd, axis=1)[:, None]; first = head[:, 0]
X, dd, first = X[good], dd[good], first[good]; N = len(X)
list2 = circles+[c.image(g) for c in circles for g in letters]
dX = np.array([c.dist(X) for c in list2])
print(f'config {cfg}: {n} letters, lambda in [{lam.min():.1e},{lam.max():.1e}], delta ~ {lo:.3f}, right data {N}')
eps_list = [1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8]; NY = 150; AEXP = .7
res = {ep: np.zeros((NY, 4)) for ep in eps_list}
def best(v, ep):
    if len(v) == 0: return 0
    s_ = np.sign(v[np.arange(len(v)), np.argmax(np.abs(v), 1)]); vv = v*s_[:, None]; b = 0
    for sh in (0., .5):
        k = np.floor(vv/(2*ep)+sh).astype(np.int64); key = (k[:, 0]*1000003+k[:, 1])*998244353+k[:, 2]      # hash (wraps mod 2^64)
        u, inv_, c = np.unique(key, return_inverse=True, return_counts=True)
        for j in np.argsort(-c)[:2]:
            cen = vv[inv_ == j].mean(0); cen /= np.linalg.norm(cen)
            b = max(b, (np.minimum(((v-cen)**2).sum(1), ((v+cen)**2).sum(1)) <= ep**2).sum())
    return b
for a in range(NY):
    w = np.array([rng.choice(n, p=pi)])
    seq = [w[0]]
    for _ in range(5): w = step(w, T); seq.append(w[0])
    y = Q[seq[0]].copy()
    for j in seq[1:]: y = letters[j].inv()(y)
    ok = first != inv[seq[-1]]; u = X-y; nn = dd-2*((u*dd).sum(1)/(u**2).sum(1))[:, None]*u
    dy = np.array([c.dist(y)[0] for c in list2])
    for ep in eps_list:
        p1 = ((dX[:len(circles)] <= ep**AEXP) & (dy[:len(circles)] <= ep**AEXP)[:, None]).any(0); p2 = ((dX <= ep**AEXP) & (dy <= ep**AEXP)[:, None]).any(0)
        res[ep][a] = [best(nn[ok & ~p1], ep), best(nn[ok & ~p2], ep), best(nn[ok & p1], ep), best(nn[ok], ep)]
        res[ep][a] /= ok.sum()
print('   eps     not pure (list 1): mean/max    not pure (list 2): mean/max    pure (list 1): mean/max     all: mean')
for ep in eps_list:
    m, M = res[ep].mean(0), res[ep].max(0)
    print(f'  {ep:7.0e}   {m[0]:.4f} / {M[0]:.4f}              {m[1]:.4f} / {M[1]:.4f}              {m[2]:.4f} / {M[2]:.4f}          {m[3]:.4f}')
e_ = np.log(np.array(eps_list)); f_ = np.array([res[ep].mean(0) for ep in eps_list])
print('  exponents of the means between eps=1e-1 and 1e-8: not pure', ' '.join(f'{np.log(f_[0, k]/f_[-1, k])/(e_[0]-e_[-1]):.2f}' for k in (0, 1)), '; pure', f'{np.log(f_[0, 2]/f_[-1, 2])/(e_[0]-e_[-1]):.2f}')
