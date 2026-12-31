"""[P] Prop. 1.1: from (P1)-(P3) to (a),(b),(c) of [R], Prop. 4, on small systems with two clusters far away from each other.
U_J has an arbitrary large constant on each cluster, so only the restricted Lipschitz condition (P1) holds, not a global one."""
import sys, math, itertools
import numpy as np
from t_reduction import transport, cycles, lemma1, arclen, EPS
A0 = 2.0
def main(seed):
    g = np.random.default_rng(seed); N = int(g.integers(4, 7)); n = int(g.integers(2, 4)); h0 = float(g.choice([.02, .04])); mesh = h0/6
    cl = [np.array([0., 0.]), np.array([50., 0.])]; pts = [tuple(np.round(cl[k]+g.uniform(0, .15, 2), 4)) for k in (0, 1) for _ in range(5)]
    ys = []
    for l in range(N):
        me = {}
        for _ in range(int(g.integers(2, 5))):
            k = int(g.integers(0, 2)); i, j = 5*k+g.choice(5, 2, replace=False); w = g.uniform(.2, 1); me[pts[i]] = me.get(pts[i], 0)-w; me[pts[j]] = me.get(pts[j], 0)+w
        tr = transport(me); nm = sum(w*math.dist(p, q) for w, p, q in tr); ys.append([(w/nm, p, q) for w, p, q in tr])
    Js = list(itertools.combinations(range(N), n)); PJ = 1/len(Js); arcs = []; chains = []
    for jx, J in enumerate(Js):
        me = {}
        for l in J:
            for w, p, q in ys[l]: me[p] = me.get(p, 0)+w/n; me[q] = me.get(q, 0)-w/n
        kap = transport(me); assert all(math.dist(p, q) < 1 for _, p, q in kap)
        ed = [[w/n, p, q, (l, i)] for l in J for i, (w, p, q) in enumerate(ys[l])]+[[w, p, q, None] for w, p, q in kap]
        for w, c in cycles(ed):
            for ch, gp in lemma1(c, h0, mesh, EPS)[0]:
                ids = []
                for a in ch: ids.append(len(arcs)); arcs.append((jx, w, round(arclen(a), 9), a))
                chains.append((jx, w, ids))
    ch_of = {ai: ci for ci, (_, _, ids) in enumerate(chains) for ai in ids}
    vk = float(g.choice([.05, .2, .5])); byS = {}
    for ai, (jx, w, la, a) in enumerate(arcs):
        for e in a:
            if e[2] is not None: byS.setdefault(e[2], []).append((e[3], e[4], jx, w, la, ai))
    # U_J(zeta) = Phi_J(x) + const_J(cluster), on a random set G_J
    par = {jx: (g.uniform(0, .15, (3, 2)), g.uniform(-.05, .05, 3), g.uniform(-1e4, 1e4, 2)) for jx in range(len(Js))}
    fc = [(g.uniform(0, .15, (4, 2)), g.uniform(-.05, .05, 4)) for _ in range(N)]
    def cone(x, c, h): v = h+np.sqrt(((x-c)**2).sum(-1)); i = int(np.argmin(v)); return float(v[i]), (x-c[i])/max(1e-15, math.dist(x, c[i]))
    pg = float(g.choice([.5, .8, .97])); P2 = P3 = b = c = 0.0; GC = {}; b2 = c2 = 0.0
    for (l, i), iv in byS.items():
        w0, p, q = ys[l][i]; e = (np.array(q)-np.array(p))/math.dist(p, q); ends = sorted({round(x, 9) for v in iv for x in v[:2]}); js = [jx for jx, J in enumerate(Js) if l in J]
        for u, v in zip(ends[:-1], ends[1:]):
            if v-u < 1e-7: continue
            m = (u+v)/2; act = [x for x in iv if x[0] < m < x[1]]; pos = np.array(p)+m*e; k = int(pos[0] > 25); loc = pos-cl[k]
            F = lambda R: sum(x[3] for x in act if x[4] >= R)/(w0/n)/len(js)
            rs = max(R for R in {x[4] for x in act} if F(R) >= vk-1e-9); st = [x for x in act if x[4] >= rs]; tw = sum(x[3] for x in st); fd = float(np.dot(cone(loc, *fc[l])[1], e))
            for jx in js:
                val, gr = cone(loc, par[jx][0], par[jx][1]); dU = A0*float(np.dot(gr, e)); U = A0*val+par[jx][2][k]
                inG = g.random(len(st)) < pg; vpi = sum(x[3] for x, t in zip(st, inG) if t)/tw
                for x, t in zip(st, inG):                        # integrals over Z with E^l (uniform on js)
                    if t: P2 += PJ*x[3]*(v-u)*abs(dU-fd)/len(js)
                    else: P3 += PJ*x[3]*(v-u)/len(js)
                for x in act:
                    if x[2] != jx: continue
                    if x[4] <= rs and vpi >= .5: b += PJ*x[3]*(v-u)*abs(dU-fd); GC.setdefault(ch_of[x[5]], []).append((pos, U, x[4], rs))
                    else: c += PJ*x[3]*(v-u)
                    # second derivation: zeta(z) chosen at random with the law varpi_z, independent of J; mean over the choice
                    if x[4] <= rs: b2 += PJ*x[3]*(v-u)*vpi*abs(dU-fd); c2 += PJ*x[3]*(v-u)*(1-vpi)
                    else: c2 += PJ*x[3]*(v-u)
    assert b <= 2*P2/vk+1e-9 and c <= vk+2*P3/vk+1e-9 and b2 <= P2/vk+1e-9 and c2 <= vk+P3/vk+1e-9
    worst = 0.0
    for ci, L in GC.items():
        X = np.array([t[0] for t in L]); U = np.array([t[1] for t in L]); la = min(t[2] for t in L); rr = min(t[3] for t in L); d = np.sqrt(((X[:, None]-X[None])**2).sum(-1))
        assert d.max() <= 4*la+1e-7 and rr >= la-1e-7                 # so (P1) applies to the zeta, zeta' of the proof
        dU = np.abs(U[:, None]-U[None]); assert (dU <= A0*d+1e-6).all(); worst = max(worst, float(d.max()/la))
    return b/(2*P2/vk) if P2 else 0, c/(vk+2*P3/vk), b2/(P2/vk) if P2 else 0, c2/(vk+P3/vk), worst, len(arcs)
if __name__ == '__main__':
    a, z = int(sys.argv[1]), int(sys.argv[2]); R = np.array([main(s) for s in range(a, z)])
    print('RESULT Prop 1.1: systems', z-a, 'max ratios (b),(c), second derivation (b),(c):', R[:, :4].max(0).round(4), 'max diameter of a chain / arc length', R[:, 4].max().round(3), 'arcs', int(R[:, 5].sum()))
