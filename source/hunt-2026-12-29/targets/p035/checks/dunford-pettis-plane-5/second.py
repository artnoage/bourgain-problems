"""Test of the second derivation of Lemma 6.1 (AUDIT-DUNFORD-PETTIS-PLANE-5.md, Section 4): the level n(x0,rho) := the n with delta_n(x0) > K7 rho >= delta_{n+1}(x0)
(delta_1 = infinity) replaces 'the largest level of C'; only (S5), (G5), (4.6) are used in both cases, neither (S2) nor PF.
Checked: Claim 1 (levels n, n+1), agreement with the cases (alpha), (beta) of the text, the inclusion in P_0 and Q_n(x0), D(a)<=90 rho or a in E,
and the bound |V(p)-v| <= (90 Ah + 2) rho by linear programming."""
import sys, random, os
from lpq import *

def nlevel(cf, x0, y0, rho):
    n = 1
    while n+1 <= cf.K and cf.delta(n+1, x0, y0) > K7*rho:
        n += 1
    # monotonicity delta_{i+1} <= s_i <= delta_i
    last = None
    for i in range(1, cf.K+1):
        si = cf.s(i, x0, y0)
        di = None if i == 1 else cf.delta(i, x0, y0)
        assert di is None or si <= di, "s_i<=delta_i"
        assert last is None or di <= last, "delta_{i+1}<=s_i"
        last = si
    return n

def check(cf, x0, y0, rho, good, Ah, rng, st):
    C = [q for k in cf.Bk for q in cf.Bk[k] if cf.dist(x0, y0, cf.pts[q]) <= rho and cf.pts[q][3] <= rho and cf.pts[q][2]*8*K0 >= rho]
    n = nlevel(cf, x0, y0, rho)
    if not C: return
    lev = {cf.level[q] for q in C}
    assert lev <= {n, n+1}, "Claim 1"
    deep = cf.s(n, x0, y0)*10*K0 >= rho*IEPS
    assert deep or n+1 not in lev, "Claim 1, second part"
    j = max(lev)
    alpha = j == 1 or cf.delta(j, x0, y0) > K7*rho
    assert (alpha and j == n) or (not alpha and j == n+1), "alpha/beta"
    st['levels'] = st.get('levels', 0)+1
    r1 = 10*K7*rho if deep else 3*rho
    if n >= 2:
        Qn = cf.square('Q', n, x0, y0)
        if cf.bdist('Q', n, Qn, x0, y0) < r1: return
    big = cf.sigma(n, x0, y0) >= K8*rho
    if big:
        P0 = cf.square('P', n, x0, y0)
        if cf.bdist('P', n, P0, x0, y0) < r1: return
        assert r1 <= (mpz(1) << P0[0]), "rho_1 <= l(P_0)"
    pts = [q for q in C if good.get(q)]
    if not pts: return
    U = rho
    lp = LP()
    forms = []
    for p in pts:
        x, y, T, D, e = cf.pts[p]
        if cf.level[p] == n: a = p; t = []
        else:
            Q = cf.square('Q', n+1, x, y)
            a = cf.oQ(n+1, Q)
            assert a is not None, "attached"
            t = [(('W', p), 1.0)]
            sq, act = active_square(cf, p)
            lp.add([(('W', p), 1.0)], ETA*flt(mpz(1) << sq[1][0], U) if act else 0.0)
            assert (mpz(1) << sq[1][0]) <= rho, "l(P_{n+1}(x)) <= rho"
        ao = cf.pts[a]
        assert cf.dist(x0, y0, ao) <= 5*K7*rho and ao[3] <= 5*K7*rho or a == p
        if n >= 2: assert cf.square('Q', n, ao[0], ao[1]) == Qn, "Q_n"
        sqa, acta = active_square(cf, a)
        if not big:
            assert (mpz(1) << sqa[1][0]) <= 2*K8*rho
            lp.add([(('W', a), 1.0)], ETA*flt(mpz(1) << sqa[1][0], U) if acta else 0.0)
            forms.append(t+[(('W', a), 1.0)])
        else:
            assert acta and sqa[1] == P0, "active in P_0"
            if a != p and (mpz(1) << Q[0]) >= rho: bd = ETA*flt(r1, U); st['E'] = st.get('E', 0)+1
            else:
                assert ao[3] <= 90*rho, "D(o)<=90 rho"
                bd = Ah*max(flt(ao[3], U), 1.0)+ETA*flt(r1, U)
                if a != p: st['l(Q)<rho'] = st.get('l(Q)<rho', 0)+1
            lp.add([(('W', a), 1.0), (('v',), -1.0)], bd)
            forms.append(t+[(('W', a), 1.0), (('v',), -1.0)])
    for f in forms:
        val = lp.maximum(f)
        assert val <= 90*Ah+2, "bound"
        st['max'] = max(st.get('max', 0.0), val)
        st['pts'] = st.get('pts', 0)+1
    key = ('deep' if deep else 'flat')+(' big' if big else ' small')
    st[key] = st.get(key, 0)+1

def main(seed0, nconf, M, Ah):
    st = {}
    err = 0
    angs = [[0], [0, 4, 8], [0, 4, 8, 12], [0, 6, 12, 300], [0, 300]]
    for c in range(nconf):
        seed = seed0*1000003+c
        rng = random.Random(seed ^ 0x77)
        cf = Config(seed, rng.randrange(4, M+1), rng.choice(angs), rng.choice([1.0, 0.8, 0.5]), rng.choice([4, 8, 16]))
        for g in range(4):
            cf.new_grids(g)
            good = {i: bool(cf.geom_good(i)) for k in cf.Bk for i in cf.Bk[k]}
            for t in range(40):
                p = cf.pts[rng.randrange(cf.M)]
                k = cf.level[cf.pts.index(p)]
                if rng.random() < 0.3: rho = cf.logu(1, 150)
                else:
                    base = [cf.s(k, p[0], p[1])//IEPS, p[3], p[2], cf.sigma(k, p[0], p[1])//K8]
                    if k >= 2:
                        de = cf.delta(k, p[0], p[1])
                        base += [de//K7, de, de//40, de//1200, cf.sigma(k-1, p[0], p[1])//K8]
                    rho = (rng.choice(base)*int(2**rng.uniform(-4, 4)*2**20)) >> 20
                if rho < (1 << 40): continue
                x0, y0 = cf.shift(p[0], p[1], rho)
                try: check(cf, x0, y0, rho, good, Ah, rng, st)
                except AssertionError as e:
                    err += 1; print("FAILED", seed, g, t, e)
    print(f"second derivation of 6.1: seed0={seed0} configs={nconf} M<={M} Ah={Ah} failures={err}", st)

main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]))
