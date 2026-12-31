"""End-to-end test of (6.5) and Lemma 6.2 of NOTE-DUNFORD-PETTIS-PLANE (so of 5.2, 6.1 and the full recursion (4.6) together).
Configurations: a few strands zeta, each with several phases (T_i,D_i) at ONE position, T_1>=|A|/K0, D_i<=T_i/2, D_i/K0<=T_{i+1}<=D_i, last phase D=0;
all phases are base points; additional strand points as before.  Random grids.  zeta is accepted if (geometrically) all phases satisfy (G2) and (N1),(N2) hold
for ALL exceptional scales rho in E(zeta).  For a pair of accepted strands the linear program maximizes |U_J(zeta)-U_J(zeta')|/r over all values of f_J, W^,
which satisfy (S2),(G3),(G5),(G6),(G7), Lemma 2.3, PF(x,rho) and (N3) for rho in E(zeta), E(zeta'); V is the full recursion (4.6), all V(Q) being unknowns
which are linked by V(Q)=W^(o(Q))+V(Q_{j-1}(x(o(Q)))).  Bound of the text: A_0 = A_2+12A_3+2."""
import sys, random
from lpq import *

class Strands(Config):
    def __init__(self, seed, ns, angles, extra):
        rng = random.Random(seed)
        self.rng, self.seed, self.angles = rng, seed, angles
        self.pts, self.zeta = [], []
        pw = lambda a, b: int(2**rng.uniform(a, b)*2**40)
        for z in range(ns):
            if z == 0:
                X, Y = mpz(0), mpz(0); L = self.logu(0, 10)
            else:
                z0 = self.zeta[rng.randrange(len(self.zeta))]
                p0 = self.pts[rng.choice(z0['ph'])]
                base = [p0[2]//IEPS2, p0[3], p0[2], p0[2]//K0, self.pts[rng.choice(z0['ph'])][3]]
                b = max(rng.choice(base), mpz(1) << 120)
                r = b*pw(-12, 3) >> 40
                X, Y = self.shift(p0[0], p0[1], r)
                L = max(r, z0['L'] if rng.random() < 0.5 else r*pw(0, 60) >> 40)
                if L.bit_length() > B+3: L = z0['L']
            ph = []
            T = L*pw(-6.6, 0) >> 40
            while True:
                last = rng.random() < 0.3 or T.bit_length() < 500 or len(ph) >= 5
                u = rng.random()
                D = mpz(0) if last else (T*pw(-12, -1) >> 40 if u < 0.5 else (T >> int(rng.uniform(1, 200))))
                self.pts.append((X, Y, T, D, rng.choice(angles) if rng.random() < 0.6 else angles[0]))
                ph.append(len(self.pts)-1)
                if last: break
                T = D*pw(-6.6, 0) >> 40
            self.zeta.append({'ph': ph, 'L': L})
        n0 = len(self.pts)
        for _ in range(extra):
            p0 = self.pts[rng.randrange(n0)]
            if p0[3] > (1 << 120) and rng.random() < 0.8: r = p0[3]*pw(-1.5, 1.5) >> 40      # rivals of the phase p0 as attached points
            else: r = max(rng.choice([p0[3], p0[2]//IEPS2, p0[2]]), mpz(1) << 120)*pw(-20, 2) >> 40
            X, Y = self.shift(p0[0], p0[1], r)
            T = p0[2]*pw(-3, 3) >> 40
            self.pts.append((X, Y, T, mpz(0) if rng.random() < 0.5 else min(T >> 1, r*pw(-3, 1) >> 40), p0[4] if rng.random() < 0.7 else rng.choice(angles)))
        self.M = len(self.pts)
        self.flag = [True]*self.M
        self.build_levels()
        self.rank = list(range(self.M)); rng.shuffle(self.rank)

def exceptional(cf, z):
    """E(zeta): D_1..D_{m-1} and the powers of 2 (here: times the unit) with some r in (rho/2,rho], r<=4|A|, without i: D_i<=r<=eps2 T_i"""
    P = [cf.pts[i] for i in z['ph']]
    out = [p[3] for p in P[:-1]]
    iv = sorted((p[3], p[2]//IEPS2) for p in P if p[3] <= p[2]//IEPS2)
    e = 60
    while True:
        lo, hi = mpz(1) << (e-1), min(mpz(1) << e, 4*z['L'])
        if lo >= 4*z['L']: break
        c = lo+1                                              # is (lo,hi] covered by the intervals?
        for a, b in iv:
            if a <= c <= b: c = b+1
        if c <= hi: out.append(mpz(1) << e)
        e += 1
    return out

def place(cf, x0, y0, rho):
    """the data of Lemma 6.1 at (x0,rho) in the form of the text; None if (N1) or (N2) fails; {} if C is empty"""
    CC = [q for k in cf.Bk for q in cf.Bk[k] if cf.dist(x0, y0, cf.pts[q]) < 2*rho and cf.pts[q][3] <= rho and cf.pts[q][2]*8*K0 >= rho]
    if not CC: return {}
    j = max(cf.level[q] for q in CC)
    assert all(cf.level[q] >= j-1 for q in CC), "6.1 levels"
    alpha = j == 1 or cf.delta(j, x0, y0) > K7*rho
    m = j if alpha else j-1
    if m >= 2 and cf.bdist('Q', m, cf.square('Q', m, x0, y0), x0, y0) < (3 if alpha else 10*K7)*rho: return None
    big = cf.sigma(m, x0, y0) >= K8*rho
    P0 = cf.square('P', m, x0, y0) if big else None
    if big and cf.bdist('P', m, P0, x0, y0) < (3 if alpha else 10*K7)*rho: return None
    return dict(j=j, alpha=alpha, m=m, big=big, P0=P0, rho=rho, x0=x0, y0=y0)

def linkV(cf, lp, i, done):
    k = cf.level[i]
    t = [(('W', i), 1.0)]
    if k >= 2:
        Q = cf.square('Q', k, cf.pts[i][0], cf.pts[i][1])
        t.append((('Z', k, Q), 1.0))
        while (k, Q) not in done:
            done.add((k, Q))
            o = cf.oQ(k, Q)
            if o is None:
                lp.add([(('Z', k, Q), 1.0)], 0.0); break
            row = [(('Z', k, Q), 1.0), (('W', o), -1.0)]
            if k-1 >= 2:
                Q1 = cf.square('Q', k-1, cf.pts[o][0], cf.pts[o][1])
                row.append((('Z', k-1, Q1), -1.0))
            lp.add(row, 0.0)
            if k-1 < 2: break
            k, Q = k-1, Q1
    return t

def build(cf, zs, U, Ah, rng):
    """all constraints for the strands zs in the unit U"""
    good = [i for z in zs for i in z['ph']]
    S = set(good)
    for i in good:
        k = cf.level[i]
        if k >= 2:
            o = cf.oQ(k, cf.square('Q', k, cf.pts[i][0], cf.pts[i][1]))
            if o is not None: S.add(o)
    lp = LP(); done = set()
    V = {i: linkV(cf, lp, i, done) for i in good}
    base_constraints(cf, lp, S, U, Ah)
    for i in good: good_constraints(cf, lp, i, S, U, rng)
    if len(zs) == 2:
        for i in zs[0]['ph']:
            for l in zs[1]['ph']:
                lemma23(cf, lp, i, l, U, rng); lemma23(cf, lp, l, i, U, rng)
    for z in zs:
        for pl in z['pl']:
            rho, x0, y0 = pl['rho'], pl['x0'], pl['y0']
            PF_constraints(cf, lp, good, x0, y0, rho, U)                                  # (A2): PF(A(s),rho)
            if not pl.get('j') or rho > U << 40: continue
            if pl['alpha']:
                PF_constraints(cf, lp, S, x0, y0, 4*rho, U)
                PF_constraints(cf, lp, [u for u in S if cf.dist(x0, y0, cf.pts[u])+cf.pts[u][3]//100 <= 4*rho], x0, y0, 4*rho, U, hat=True)
            elif pl['big']:
                r1 = 10*K7*rho; name = ('v', x0, y0, rho); j = pl['j']
                for u in S:
                    if cf.level[u] != j-1: continue
                    (kk, sq), act = active_square(cf, u)
                    if act and sq == pl['P0'] and cf.dist(x0, y0, cf.pts[u]) <= r1 and cf.pts[u][3] <= r1:
                        lp.add([(('W', u), 1.0), ((name,), -1.0)], Ah*flt(max(cf.pts[u][3], rho), U)+ETA*flt(r1, U))
                for u in good:
                    if cf.level[u] == j and cf.dist(x0, y0, cf.pts[u]) <= rho:
                        Q = cf.square('Q', j, cf.pts[u][0], cf.pts[u][1]); o = cf.oQ(j, Q)
                        if o is not None and (mpz(1) << Q[0]) >= rho and cf.square('P', j-1, cf.pts[o][0], cf.pts[o][1]) == pl['P0'] \
                                and cf.dist(x0, y0, cf.pts[o]) <= r1 and cf.pts[o][3] <= r1:
                            lp.add([(('W', o), 1.0), ((name,), -1.0)], ETA*flt(r1, U))
    return lp, V

def strand65(cf, z, Ah, rng):
    """(6.5) for all phases of one strand, each one in the unit D_i.  Returns max |V(p_b)-V(p_i)|/D_i and whether o != p_i occurred"""
    best = 0.0
    la = z['ph'][-1]
    for i in z['ph'][:-1]:
        lp, V = build(cf, [z], cf.pts[i][3], Ah, rng)
        best = max(best, lp.maximum(V[la]+[(n, -c) for n, c in V[i]]), lp.maximum(V[i]+[(n, -c) for n, c in V[la]]))
    return best

def pair(cf, a, b, Ah, rng):
    za, zb = cf.zeta[a], cf.zeta[b]
    pa, pb = cf.pts[za['ph'][0]], cf.pts[zb['ph'][0]]
    r = cf.dist(pa[0], pa[1], pb)
    if r > 4*min(za['L'], zb['L']) or r < (1 << 60): return None
    lp, V = build(cf, [za, zb], r, Ah, rng)
    la, lb = za['ph'][-1], zb['ph'][-1]
    val = lp.maximum([(('f', la), 1.0)]+V[la]+[(('f', lb), -1.0)]+[(n, -c) for n, c in V[lb]])
    Pa, Pb = [cf.pts[i] for i in za['ph']], [cf.pts[i] for i in zb['ph']]
    case1 = any(p[3] <= r and r*IEPS2 <= p[2] for p in Pa) and any(p[3] <= r and r*IEPS2 <= p[2] for p in Pb)
    return ('case 1' if case1 else 'case 2'), val, len(set(cf.level[i] for i in za['ph']+zb['ph']))

def main(seed0, nconf, Ah):
    A2 = 12*Ah+31; A3 = 90*Ah+3; A0 = A2+12*A3+2
    st, viol, acc, tot, lev = {}, 0, 0, 0, {}
    m65 = 0.0; n65 = [0, 0]
    for c in range(nconf):
        seed = seed0*1000003+c
        rng = random.Random(seed ^ 0x99)
        cf = Strands(seed, rng.choice([2, 3, 4]), rng.choice([[0], [0, 4, 8], [0, 12], [0, 6, 12, 300]]), rng.choice([2, 6, 12]))
        for z in cf.zeta:
            z['E'] = exceptional(cf, z)
        for g in range(8):
            cf.new_grids(4*g)                                                 # purely random grids
            ok = []
            for iz, z in enumerate(cf.zeta):
                tot += 1
                if not all(cf.geom_good(i) for i in z['ph']): continue
                x0, y0 = cf.pts[z['ph'][0]][:2]
                z['pl'] = []
                good = True
                for rho in z['E']:
                    pl = place(cf, x0, y0, rho)
                    if pl is None: good = False; break
                    pl.setdefault('rho', rho); pl.setdefault('x0', x0); pl.setdefault('y0', y0)
                    z['pl'].append(pl)
                if good:
                    ok.append(iz); acc += 1
                    v65 = strand65(cf, z, Ah, rng)
                    m65 = max(m65, v65); n65[0] += v65 > 1e-3; n65[1] += 1
                    if not v65 <= 4*A3*(1+1e-6): viol += 1; print("(6.5) VIOLATED", seed, g, iz, v65)
            for u in range(len(ok)):
                for w in range(u):
                    for a, b in ((ok[u], ok[w]), (ok[w], ok[u])):
                        try: R = pair(cf, a, b, Ah, rng)
                        except AssertionError as e:
                            viol += 1; print("ASSERTION", seed, g, a, b, e); continue
                        if R is None: continue
                        case, val, nl = R
                        s = st.setdefault(case, [0, 0.0]); s[0] += 1; s[1] = max(s[1], val)
                        lev[nl] = lev.get(nl, 0)+1
                        if not val <= A0*(1+1e-6): viol += 1; print("6.2 VIOLATED", seed, g, a, b, case, val)
    print(f"Lemma 6.2: seed0={seed0} configs={nconf} Ah={Ah} accepted strands {acc}/{tot} violations={viol}")
    for k in sorted(st): print(f"    {k}: pairs {st[k][0]}  max |U_J-U_J'|/r = {st[k][1]:.4f}  (A_0 = {A0})")
    print(f"    (6.5): max |V(p_b)-V(p_i)|/D_i = {m65:.4f}  (4A_3 = {4*A3}), > 0.001 for {n65[0]} of {n65[1]} strands;  number of different levels in a pair: {dict(sorted(lev.items()))}")

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]))
