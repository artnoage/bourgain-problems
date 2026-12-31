"""Numerical test of [Q], Sections 1.1-1.3: random systems with q groups of labels, weights c_k and probabilities pi_k (some of them very
small), P(i_k=0)=1/2.  Checked for EVERY J: (1.1), (1.2) with the true norm of y^J, (1.3); the definition of r^*; Lemma 1.1 for random
g_J >= 0; the inequality in the proof of Proposition 1.2 and the one of the second derivation (AUDIT-DUNFORD-PETTIS-PLANE-4.md) for random (U_J, G_J).
The functions transport, cycles, lemma1 are those of the earlier audit (t_reduction.py, copied to this folder)."""
import sys, math, itertools
import numpy as np
from t_reduction import transport, cycles, lemma1, arclen, check_arc, EPS


def main(seed, sizes, h0, npts, nmol, varkappa, A0=2.0):
    g = np.random.default_rng(seed); mesh = h0/6; q = len(sizes)
    pts = [tuple(np.round(g.uniform(0, 1, 2), 3)) for _ in range(npts)]
    labels = []; group = {}; pi = {}
    c = g.choice([1e-3, 0.05, 1.0, 1.0], q)*g.uniform(0.3, 1, q); c = c/c.sum()
    for k, m in enumerate(sizes):
        w = g.choice([1e-3, 0.1, 1.0, 1.0], m)*g.uniform(0.3, 1, m); w = w/w.sum()
        for i in range(m):
            l = len(labels); labels.append(l); group[l] = k; pi[l] = float(w[i])
    Ik = [[l for l in labels if group[l] == k] for k in range(q)]
    ys = []
    for l in labels:
        me = {}
        for _ in range(nmol):
            i, j = g.choice(npts, 2, replace=False); w = g.uniform(0.2, 1)
            me[pts[i]] = me.get(pts[i], 0)-w; me[pts[j]] = me.get(pts[j], 0)+w
        tr = transport(me); nm = sum(w*math.dist(p, r) for w, p, r in tr)
        ys.append([(w/nm, p, r) for w, p, r in tr])
    fs = []
    for l in labels:
        cc = g.uniform(0, 1, (6, 2)); h = g.uniform(-0.3, 0.3, 6)
        fs.append(lambda x, cc=cc, h=h: float(np.min(h+np.sqrt(((np.array(x)-cc)**2).sum(-1)))))
    Js = list(itertools.product(*[[None]+I for I in Ik]))
    PJ = [math.prod(0.5 if i is None else 0.5*pi[i] for i in J) for J in Js]
    assert abs(sum(PJ)-1) < 1e-12
    Pk = {l: 0.5*pi[l] for l in labels}
    allarcs = []; tot_err = 0; Egap = Emu = 0; lhs = 0
    for jx, J in enumerate(Js):
        on = [(k, i) for k, i in enumerate(J) if i is not None]
        if not on: continue
        me = {}
        for k, i in on:
            for w, p, r in ys[i]:
                me[p] = me.get(p, 0)+c[k]*w; me[r] = me.get(r, 0)-c[k]*w
        kap = transport(me); nu = sum(w*math.dist(p, r) for w, p, r in kap)
        ed = [[c[k]*w, p, r, (i, s)] for k, i in on for s, (w, p, r) in enumerate(ys[i])]+[[w, p, r, None] for w, p, r in kap]
        # very small weights: rescale for the cycle decomposition (absolute tolerances there)
        base = sum(c[k] for k, i in on)+nu; totlen = mu = gap = 0; cover = {}
        for w, cy in cycles(ed):
            ch, st = lemma1(cy, h0, mesh, EPS)
            for arcs, gp in ch:
                lens = [arclen(a) for a in arcs]; assert max(lens)-min(lens) < 1e-7
                P = np.array([e[0] for a in arcs for e in a]); dia = np.sqrt(((P[:, None]-P[None])**2).sum(-1)).max()
                assert dia <= 4*lens[0]+1e-9
                gap += w*gp
                for a, la in zip(arcs, lens):
                    totlen += w*la; allarcs.append((jx, w, la, a))
                    for e in a:
                        if e[2] is None: mu += w*math.dist(e[0], e[1])
                        else: cover.setdefault(e[2], []).append((e[3], e[4], w))
        assert totlen <= base*(1+EPS/(1-EPS))+1e-6 and gap <= 2*EPS*base+1e-9 and mu <= nu+2*EPS*base+1e-9      # (1.2)
        Egap += PJ[jx]*gap; Emu += PJ[jx]*mu
        for k, i in on:                                                                                        # (1.1), for every J
            lhs += PJ[jx]*c[k]*sum(w*(fs[i](r)-fs[i](p)) for w, p, r in ys[i])
            for s, (w, p, r) in enumerate(ys[i]):
                iv = cover[(i, s)]; ends = sorted({round(x, 9) for v in iv for x in v[:2]})
                assert abs(ends[0]) < 1e-7 and abs(ends[-1]-math.dist(p, r)) < 1e-7
                for u, v in zip(ends[:-1], ends[1:]):
                    if v-u < 1e-7: continue
                    m = (u+v)/2; tot_err = max(tot_err, abs(sum(x[2] for x in iv if x[0] < m < x[1])/(c[k]*w)-1))
    TL = sum(PJ[jx]*w*la for jx, w, la, a in allarcs)                                                           # (1.3)
    # (U_J, G_J): U_J = an A0-Lipschitz function of the position (then (P1) holds), G_J random
    UJ = {}
    def U(jx):
        if jx not in UJ:
            cc = g.uniform(0, 1, (4, 2)); hh = g.uniform(-0.2, 0.2, 4)
            on = [i for i in Js[jx] if i is not None]
            if on and g.uniform() < 0.7: UJ[jx] = lambda x, i=on[int(g.integers(len(on)))]: fs[i](x)            # U_J = one of the f_i
            else: UJ[jx] = lambda x, cc=cc, hh=hh: A0*float(np.min(hh+np.sqrt(((np.array(x)-cc)**2).sum(-1))))
        return UJ[jx]
    pbad = float(g.choice([0.0, 0.02, 0.2])); byS = {}
    for ai, (jx, w, la, a) in enumerate(allarcs):
        for e in a:
            if e[2] is not None: byS.setdefault(e[2], []).append((e[3], e[4], jx, w, round(la, 9), ai))
    Lg = Rg = P2 = P3 = 0; minr = 9; Eb2 = Ec2 = Eb1 = Ec1 = 0
    for (l, s), iv in byS.items():
        k = group[l]; w0, p, r = ys[l][s]; js = [jx for jx, J in enumerate(Js) if J[k] == l]; L = math.dist(p, r)
        e0 = ((r[0]-p[0])/L, (r[1]-p[1])/L)
        ends = sorted({round(x, 9) for v in iv for x in v[:2]})
        for u, v in zip(ends[:-1], ends[1:]):
            if v-u < 1e-7: continue
            m = (u+v)/2; act = [x for x in iv if x[0] < m < x[1]]
            byJ = {}
            for x in act: byJ.setdefault(x[2], []).append(x)
            assert set(byJ) == set(js)                                      # every J with i_k = i passes through every point of D_i
            pc = {jx: PJ[jx]/Pk[l] for jx in js}                            # P^{k,i}(J)
            om = lambda x: x[3]/(c[k]*w0)
            F = lambda R: sum(pc[x[2]]*om(x) for x in act if x[4] >= R)
            rs = max(R for R in {x[4] for x in act} if F(R) >= varkappa-1e-9)
            assert sum(pc[x[2]]*om(x) for x in act if x[4] > rs) <= varkappa+1e-7
            Z = [x for x in act if x[4] >= rs]; S = sum(PJ[x[2]]*x[3] for x in Z)
            minr = min(minr, S/(varkappa*Pk[l]*c[k]*w0))
            vz = {x[:2]+x[2:3]+x[5:6]: PJ[x[2]]*x[3]/S for x in Z}          # varpi_z
            P0 = (p[0]+e0[0]*u, p[1]+e0[1]*u); P1 = (p[0]+e0[0]*v, p[1]+e0[1]*v); df = fs[l](P1)-fs[l](P0)
            # work with increments over [u,v]: U_J and f_i are compared through their increments (a lower bound for the integrals)
            for jx in js:
                gg = {z: float(g.exponential()*(g.uniform() < 0.3)) for z in vz}
                Lg += PJ[jx]*c[k]*w0*(v-u)*sum(vz[z]*gg[z] for z in vz)
                Rg += (1/varkappa)*pc[jx]*(v-u)*sum(vz[z]*S*gg[z] for z in vz)
                good = {z: g.uniform() >= pbad for z in vz}; dU = U(jx)(P1)-U(jx)(P0)
                P2 += pc[jx]*sum(vz[z]*S for z in vz if good[z])*abs(dU-df)
                P3 += pc[jx]*sum(vz[z]*S for z in vz if not good[z])*(v-u)
                mass = sum(vz[z] for z in vz if good[z]); long_ = sum(om(x) for x in byJ[jx] if x[4] > rs)
                wt = PJ[jx]*c[k]*w0
                if mass >= 0.5: Eb1 += wt*(1-long_)*abs(dU-df); Ec1 += wt*long_*(v-u)
                else: Ec1 += wt*(v-u)
                Eb2 += wt*(1-long_)*mass*abs(dU-df); Ec2 += wt*(long_+(1-long_)*(1-mass))*(v-u)
    assert Lg <= Rg+1e-9                                                    # Lemma 1.1
    assert Eb1 <= 2*P2/varkappa+1e-9 and Ec1 <= varkappa+2*P3/varkappa+1e-9  # first derivation (text)
    assert Eb2 <= P2/varkappa+1e-9 and Ec2 <= varkappa+P3/varkappa+1e-9      # second derivation (random strand)
    rhs = A0*(Egap+Emu); assert lhs <= rhs+Eb1+(A0+1)*Ec1+1e-6 and lhs <= rhs+Eb2+(A0+1)*Ec2+1e-6
    return dict(seed=seed, sizes=sizes, nJ=len(Js), arcs=len(allarcs), cmin='%.1e' % c.min(), pmin='%.1e' % min(Pk.values()), err11='%.1e' % tot_err,
                minratio=round(minr, 4), L=round(Lg, 5), R=round(Rg, 5), len_=round(TL, 3), lhs=round(lhs, 4), rhs1=round(rhs+Eb1+(A0+1)*Ec1, 4),
                rhs2=round(rhs+Eb2+(A0+1)*Ec2, 4))


if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2]); n = 0
    for seed in range(a, b):
        g = np.random.default_rng(4242+seed)
        sizes = [int(x) for x in g.integers(1, 4, int(g.integers(2, 4)))]
        r = main(seed, sizes, h0=float(g.choice([0.06, 0.1, 0.2])), npts=int(g.integers(4, 9)), nmol=int(g.integers(1, 4)), varkappa=float(g.choice([0.05, 0.2, 0.5])))
        n += 1; print(r, flush=True)
    print('RESULT', n, 'systems, all assertions hold')
