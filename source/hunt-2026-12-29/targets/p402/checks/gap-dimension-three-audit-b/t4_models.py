"""Adversarial test of the incidence statement behind Prop. 18 in model groups.
Fix a time i in the middle of a word.  Right data: R = e_{i+1}...e_m, x, and a heavy circle L with x, q_R in L; (x_i, d) = (R(x), direction of
R(L) at x_i).  Left data: y = q_l and ANY normal n (chosen by an adversary, depending on l only).  (5.5) <=> R_{x_i-y} n = +-d.
For every y we compute the largest share (over n in S^2/+-) of the right data with |R_{x_i-y}d - n|_pm <= eps among the pairs (y,x_i) that do
NOT lie on one common heavy circle, and among those that do.  Prop. 18 predicts: the first share tends to 0 with eps (power law), the second
may be of order one."""
import numpy as np, sys, itertools
from collections import defaultdict
from moeb import *
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 11)
cfg = sys.argv[1]
e = np.eye(4)
def circ(a, b): return lambda t: (np.cos(t)*a+np.sin(t)*b, -np.sin(t)*a+np.cos(t)*b)
def gens_circle(C, k, refl, kap):
    """k generators with fixed points on the circle C, preserving C"""
    th = (np.arange(2*k)+0.25*rng.random(2*k))*2*np.pi/(2*k)+rng.random(); perm = rng.permutation(2*k); out = []
    for j in range(k):
        (x, tx), (y, ty) = C(th[perm[2*j]]), C(th[perm[2*j+1]])
        v, u = st(x), st(y); t = dst(x, tx)
        out.append(loxo(u, v, kap*np.exp(rng.uniform(-.3, .3)), rot_about(rng, t, refl)))
    return out
def gens_sphere(nu, k, refl, kap, sep=.75):
    """k generators with fixed points on the 2-sphere <x,nu>=0 of S^3, preserving it"""
    pts = []
    while len(pts) < 2*k:
        x = rng.normal(size=4); x -= (x@nu)*nu; x /= np.linalg.norm(x)
        if all(np.linalg.norm(x-z) > sep for z in pts): pts.append(x)
    out = []
    for j in range(k):
        v, u = st(pts[2*j]), st(pts[2*j+1]); t = dst(pts[2*j], nu)
        out.append(loxo(u, v, kap*np.exp(rng.uniform(-.3, .3)), rot_about(rng, t, refl)))
    return out
C1, C2 = circ(e[0], e[1]), circ(e[2], e[3])
kap = 150.
if cfg == 'linked':      fam = [gens_circle(C1, 3, False, kap), gens_circle(C2, 3, False, kap)]; circles = [C1, C2]
elif cfg == 'linkedrefl': fam = [gens_circle(C1, 3, True, kap), gens_circle(C2, 3, True, kap)]; circles = [C1, C2]
elif cfg == 'sphere+circle': fam = [gens_circle(C2, 3, True, kap), gens_sphere(e[3], 4, True, kap)]; circles = [C2]   # S={x4=0}, C2 orthogonal to S
elif cfg == 'orthcircles': C3 = circ(e[0], e[2]); fam = [gens_circle(C1, 3, True, kap), gens_circle(C3, 3, True, kap)]; circles = [C1, C3]
elif cfg == 'insphere': fam = [gens_circle(C1, 3, True, kap), gens_sphere(e[3], 4, True, kap)]; circles = [C1]  # everything in S={x4=0}
elif cfg == 'sphere_containing_C1_+C2': fam = [gens_circle(C2, 3, True, kap), gens_sphere(e[2], 4, True, kap), gens_circle(C1, 3, True, kap)]; circles = [C2, C1]
letters = []; typ = []
for a, F in enumerate(fam):
    for g in F: letters += [g, g.inv()]; typ += [a, a]
n = len(letters); inv = [j ^ 1 for j in range(n)]
P = np.array([g.p for g in letters]); Q = np.array([g.q for g in letters])
gap = min(np.linalg.norm(P[j]-Q[i]) for i in range(n) for j in range(n) if j != inv[i])
lam = np.array([g.lam for g in letters])
# Markov chain ~ Patterson-Sullivan: weight lam_j^d |p_j-q_i|^{-2d}
def spec(d):
    A = np.array([[0 if j == inv[i] else (lam[j]/np.sum((P[j]-Q[i])**2))**d for j in range(n)] for i in range(n)])
    w, U = np.linalg.eig(A); k = np.argmax(w.real); return w[k].real, np.abs(U[:, k].real), A
lo, hi = 0.01, 3.
for _ in range(60):
    mid = (lo+hi)/2; lo, hi = (mid, hi) if spec(mid)[0] > 1 else (lo, mid)
delta = lo; ev, h, A = spec(delta)
T = A*h[None, :]; T /= T.sum(1, keepdims=True); cT = np.cumsum(T, 1)
pi = np.linalg.matrix_power(T, 200)[0]
print(f'config {cfg}: letters {n}, min |p_j-q_i| {gap:.2f}, lambda in [{lam.min():.1e},{lam.max():.1e}], delta ~ {delta:.3f}')
def walk(start, k):
    w = [start]
    for _ in range(k-1): w.append(min(n-1, int(np.searchsorted(cT[w[-1]], rng.random()))))
    return w
def tangent(C, x):
    ts = np.linspace(0, 2*np.pi, 721); X = np.array([st(C(t)[0]) for t in ts]); t0 = ts[np.argmin(((X-x)**2).sum(1))]
    # refine by Newton on the angle
    from math import pi as PI
    lo_, hi_ = t0-.01, t0+.01
    for _ in range(80):
        a, b = lo_+(hi_-lo_)/3, hi_-(hi_-lo_)/3
        if np.sum((st(C(a)[0])-x)**2) < np.sum((st(C(b)[0])-x)**2): hi_ = b
        else: lo_ = a
    t = (lo_+hi_)/2; return dst(*C(t)), np.linalg.norm(st(C(t)[0])-x)
# right data
NR = 60000; tail = 2; mid = 3
data = []
for _ in range(NR):
    j = rng.integers(len(circles))                      # the heavy circle L = circles[j] at the end
    fam_id = [a for a in range(len(fam)) if a == {'linked': j, 'linkedrefl': j, 'sphere+circle': 0, 'orthcircles': j, 'insphere': 0,
              'sphere_containing_C1_+C2': (0 if j == 0 else 2)}[cfg]][0]
    idx = [a for a in range(n) if typ[a] == fam_id]
    # tail letters and x inside the family of L
    def walk_in(start, k):
        w = [start]
        while len(w) < k:
            pr = np.array([T[w[-1], a] if typ[a] == fam_id else 0 for a in range(n)]); w.append(int(rng.choice(n, p=pr/pr.sum())))
        return w
    head = walk(int(rng.choice(n, p=pi)), rng.integers(1, mid+1))
    while T[head[-1]][idx].sum() == 0: head = walk(int(rng.choice(n, p=pi)), 2)
    pr = np.array([T[head[-1], a] if typ[a] == fam_id else 0 for a in range(n)]); s = int(rng.choice(n, p=pr/pr.sum()))
    w = walk_in(s, tail+4)                              # tail letters, then letters that code x in C_j
    xw = w[tail:]; z = letters[xw[-1]].p
    for a in reversed(xw[:-1]): z = letters[a](z)
    t, dd = tangent(circles[j], z)
    d = t; pure_family = True
    for a in reversed(head+w[:tail]):
        g = letters[a]; d = g.O@(R(z-g.q)@d); z = g(z)
    data.append((z, d, head[0], j, all(typ[a] == fam_id for a in head)))
X = np.array([q[0] for q in data]); Dd = np.array([q[1] for q in data]); first = np.array([q[2] for q in data]); jj = np.array([q[3] for q in data]); pure = np.array([q[4] for q in data])
print('share of right data with x_i on the circle L itself:', pure.mean())
# left data
NY = 150; eps_list = [.3, .1, .03, .01, .003, .001]
res = {ep: [[], []] for ep in eps_list}
for _ in range(NY):
    w = walk(int(rng.choice(n, p=pi)), 5); rw = w[::-1]
    y = letters[w[0]].q
    for a in w[1:]: y = letters[a].inv()(y)
    last = w[-1]
    ok = first != inv[last]                              # word condition
    u = X-y; uu = (u**2).sum(1); nn = Dd-2*((u*Dd).sum(1)/uu)[:, None]*u
    # y on circle j?
    onc = np.array([tangent(C, y)[1] < 1e-3 for C in circles])
    pur = pure & onc[jj]
    for which, sel in enumerate((ok & ~pur, ok & pur)):
        v = nn[sel]
        for ep in eps_list:
            if len(v) == 0: res[ep][which].append(0.); continue
            best = 0
            # candidates: cluster centres among data, counted with a grid hash
            s_ = np.sign(v[np.arange(len(v)), np.argmax(np.abs(v), 1)]); vv = v*s_[:, None]
            for sh in range(2):
                key = np.floor(vv/(2*ep)+0.5*sh).astype(np.int64); _, c = np.unique(key, axis=0, return_counts=True)
                cand = np.argsort(-c)[:1]; k0 = np.unique(key, axis=0)[cand[0]]; cen = vv[(key == k0).all(1)].mean(0); cen /= np.linalg.norm(cen)
                best = max(best, (np.minimum(((v-cen)**2).sum(1), ((v+cen)**2).sum(1)) <= ep**2).sum())
            res[ep][which].append(best/ok.sum())
print('  eps    non-pure: mean, max over y      pure: mean, max over y')
for ep in eps_list:
    a, b = np.array(res[ep][0]), np.array(res[ep][1]); print(f'  {ep:6.3f}   {a.mean():.4f}  {a.max():.4f}                {b.mean():.4f}  {b.max():.4f}')
