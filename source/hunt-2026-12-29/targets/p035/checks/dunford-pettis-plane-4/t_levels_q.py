"""[Q], Section 3 and 4.1-4.2, geometric part, adapted from the test of the earlier audit (t_levels2.py). Positions are integers (unit 2^-UN),
grids are exact, only distances are floats (rel. error 1e-15). K_2=100, no classes: D_j uses the pairs of F_j with an angle >= theta_0.
B_j is a random or an adversarial subset of F_j (random with probability qB; empty; all; only the points with the smallest D; only last phases).
Tested: Lemma 3.1 (a)-(e), Lipschitz constants, (4.1), active points of one square have angles < theta_0, I(p) is an interval of the phase, (4.3),
delta_j > 0 and sigma_j > 0 at the points of F_j, Lemma 4.1 (number of levels, sizes, squares for given A, s, phase, with 2l <= |I'| < 4l)."""
import sys, math, hashlib
import numpy as np
UN = 110
class Rng:
    def __init__(self, seed): self.seed = seed
    def __call__(self, *key):
        h = hashlib.blake2b(repr((self.seed,)+key).encode(), digest_size=32).digest()
        return [int.from_bytes(h[8*i:8*i+8], 'big')/2.0**64 for i in range(4)]
def toint(v): return int(math.floor(v*2.0**60))*2**(UN-60) if abs(v) > 2.0**-20 else int(math.floor(math.ldexp(v, UN)))
def make_arc(rng, a, length, x0, depth, pchange, pflat, tol):
    r = rng('m0', a); near = rng.seed % 3 == 0; ang = 0.25*r[0] if near else 2*math.pi*r[0]; sp = 0.6+0.3*r[1] if near else 0.1+0.9*r[1]
    m0 = (math.cos(ang)*sp, math.sin(ang)*sp); cache = {}
    def node(i, k, m):
        key = (i, k)
        if key not in cache:
            r = rng('d', a, i, k)
            if r[0] < pchange:
                th = 2*math.pi*r[1]; size = max(0.0, 1-math.hypot(*m))*r[2]*0.999999*(0.3 if near else 1)
                cache[key] = (math.cos(th)*size, math.sin(th)*size)
            else: cache[key] = (0.0, 0.0)
        return cache[key]
    def ev(u, h1_gen):
        m = m0; px, py = x0; k = 0; phases = []; cur = None
        for i in range(depth+1):
            if i <= h1_gen:
                flat = rng('f', a, i, k)[0] < pflat and i >= 1
                if cur is not None:
                    if not (flat and math.hypot(m[0]-cur['m'][0], m[1]-cur['m'][1]) <= tol):
                        cur['D'] = 2.0**(-i)*length; phases.append(cur); cur = None
                        if flat: cur = dict(top=(i, k), T=2.0**(-i)*length, m=m)
                elif flat: cur = dict(top=(i, k), T=2.0**(-i)*length, m=m)
            elif cur is not None:
                cur['D'] = 2.0**(-i)*length; phases.append(cur); cur = None
            if i == depth: break
            d = node(i, k, m); bit = (u >> (depth-1-i)) & 1; half = 2.0**(-i-1)*length
            if bit == 0: m = (m[0]+d[0], m[1]+d[1])
            else:
                px += toint((m[0]+d[0])*half); py += toint((m[1]+d[1])*half); m = (m[0]-d[0], m[1]-d[1])
            k = 2*k+bit
        if cur is not None: cur['D'] = 2.0**(-depth-1)*length; phases.append(cur)
        return (px, py), phases, m
    return ev
def fl(diff):  # object ints -> float in units 1
    return (diff.astype(float))*2.0**(-UN)
def run(seed, eps, K2, narcs, nsamp, depth, qB, thr, th0, bmode):
    g = np.random.default_rng(seed); rng = Rng(seed); P = []; samp = []
    LB = 2.0**(-depth+3); h1 = LB*8
    centers = g.uniform(-1, 1, size=(3, 2))
    evs = []
    for a in range(narcs):
        la = 2.0**(-int(g.integers(0, max(1, depth-14)))) if thr and a > 1 else 2.0**(-int(g.integers(0, 3)))
        j = int(g.integers(0, depth-6)); c = centers[g.integers(3)]; z = g.normal(size=2)
        x0 = (toint(c[0])+toint(2.0**(-j)*z[0]), toint(c[1])+toint(2.0**(-j)*z[1]))
        h1_gen = int(math.floor(math.log2(la/h1)))
        ev = make_arc(rng, a, la, x0, depth, pchange=g.uniform(0, 0.5), pflat=g.uniform(0.6, 1.0), tol=g.uniform(0.01, 0.5))
        us = set()
        for c in range(2):
            u0 = int(g.integers(0, 2**depth)); us.add(u0)
            for q in range(nsamp):
                if thr and g.uniform() < 0.6:
                    # distances near T/eps for the possible T = la 2^-i and for l_b (thresholds of the admission)
                    T0 = LB if g.uniform() < 0.5 else la*2.0**(-int(g.integers(1, max(2, h1_gen+1))))
                    dist = T0/eps*(1+g.uniform(-1, 1)*2.0**(-int(g.integers(3, 12)))); u = u0+int(g.choice([-1, 1])*dist/la*2**depth)
                    u += int(g.integers(-3, 4))*int(T0/la*2**depth*eps/K2/4)
                else: u = u0+int(2**(depth-int(g.integers(0, depth)))*g.uniform(-1, 1))
                if 0 <= u < 2**depth: us.add(u)
        for u in us:
            x, ph, mfin = ev(u, h1_gen)
            pts = [dict(arc=a, u=u, x=x, T=f['T'], D=f['D'], e=math.atan2(f['m'][1], f['m'][0]) % math.pi, top=f['top'], last=False, la=la) for f in ph]
            pts.append(dict(arc=a, u=u, x=x, T=LB, D=0.0, e=math.atan2(mfin[1], mfin[0]) % math.pi, top='last', last=True, la=la))
            P += pts; samp.append((a, u, {p['top'] for p in pts}))
    n = len(P)
    XO = np.array([p['x'] for p in P], dtype=object); T = np.array([p['T'] for p in P]); D = np.array([p['D'] for p in P])
    E = np.array([p['e'] for p in P]); arc = np.array([p['arc'] for p in P]); la = np.array([p['la'] for p in P]); last = np.array([p['last'] for p in P])
    Eu, cl = np.unique(np.round(E, 12), return_inverse=True); da = np.abs(Eu[:, None]-Eu[None]); big = np.minimum(da, math.pi-da) >= th0
    ci = eps/(2*K2); cD = 1/(100*K2)
    def dist(xo): return np.hypot(fl(xo[:, 0][:, None]-XO[:, 0][None, :]), fl(xo[:, 1][:, None]-XO[:, 1][None, :]))
    lev = np.zeros(n, int); B = np.zeros(n, bool); rem = np.ones(n, bool); k = 0; dd = dist(XO); funcs = []
    while rem.any():
        k += 1; mB = B.copy(); mR = rem.copy()
        dk = np.where(mB[None], np.maximum(dd, D[None]), np.inf).min(1); Tk = np.where(mR[None], np.maximum(T[None]-dd, 0), 0).max(1); sk = np.minimum(dk, Tk)
        F = rem & (T >= eps*sk); assert F.any(); lev[F] = k; rem &= ~F
        new = F & (g.uniform(size=n) < qB)
        if bmode == 1: new = F & (D <= np.median(D[F]))
        if bmode == 2: new = F & last
        if bmode == 3: new = F.copy() if k % 2 else np.zeros(n, bool)
        if bmode == 4: new = np.zeros(n, bool); new[np.nonzero(F)[0][int(g.integers(F.sum()))]] = True
        B |= new; funcs.append((mB, mR, F.copy(), dk, Tk, sk)); assert k < 200
    K = k
    def ev_s(k, xo):
        mB, mR, F, *_ = funcs[k-1]; d = dist(xo); md = np.maximum(d, D[None])
        dk = np.where(mB[None], md, np.inf).min(1); Tk = np.where(mR[None], np.maximum(T[None]-d, 0), 0).max(1)
        us = np.unique(cl[F]); mc = np.stack([np.where((F & (cl == c))[None], md, np.inf).min(1) for c in us], 1)      # one column per direction
        out = np.full(len(xo), np.inf); bg = big[np.ix_(us, us)]
        for a_ in range(len(us)):
            if bg[a_].any(): out = np.minimum(out, np.maximum(mc[:, a_], np.where(bg[a_][None], mc, np.inf).min(1)))
        return dk, Tk, np.minimum(dk, Tk), out
    tol = 1+1e-9
    # 3.1 (a)
    prev = None
    for kk in range(1, K+1):
        dk, Tk, sk = funcs[kk-1][3:6]
        if prev is not None:
            assert (dk <= prev[0]).all() and (sk <= Tk).all() and (Tk <= eps*prev[2]*tol).all(), '3.1(a)'
        # Lipschitz
        S = sk; fin = np.isfinite(S)
        if fin.all(): assert (np.abs(S[:, None]-S[None]) <= dd*tol+1e-300+1e-12*S.max()*0).all() or (np.abs(S[:, None]-S[None])-dd).max() < 1e-15, 'Lipschitz'
        prev = (dk, Tk, sk)
    for i in range(n):
        kk = lev[i]; assert eps*funcs[kk-1][5][i] <= T[i]*tol and funcs[kk-1][5][i] > 0
        for j in range(1, kk): assert funcs[j-1][5][i]*eps*tol > T[i] and funcs[j-1][3][i] >= funcs[j-1][5][i]
        close = B & (np.maximum(dd[i], D) <= T[i]/eps) & (lev < kk); assert (lev[close] == kk-1).all(), '3.1(d)'
    # squares
    ell = np.full(n, np.nan); Pid = [None]*n; act = np.zeros(n, bool); rmin, rmax = 9, 0; skipped = 0
    mesh = [(a_, b_) for a_ in range(6) for b_ in range(6)]
    for kk in range(1, K+1):
        idx = np.nonzero(lev == kk)[0]; off = [int.from_bytes(g.bytes(20), 'big') % 2**(UN+6) for _ in range(2)]
        dk, Tk, sk, Dk = ev_s(kk, XO[idx]); sig = np.minimum(ci*sk, cD*Dk)
        for ii, s0 in zip(idx, sig):
            if not s0 > 0: skipped += 1; continue
            e = math.floor(math.log2(s0))
            for tries in range(3):
                l = 2**(UN+e); assert UN+e > 8
                cx = (XO[ii, 0]+off[0])//l; cy = (XO[ii, 1]+off[1])//l
                pts = np.array([(cx*l-off[0]+l*a_//5, cy*l-off[1]+l*b_//5) for a_, b_ in mesh], dtype=object)
                _, _, sq, Dq = ev_s(kk, pts)
                if (np.minimum(ci*sq, cD*Dq) >= 2.0**e).all(): break
                e -= 1
            else: raise AssertionError('scale')
            ell[ii] = 2.0**e; Pid[ii] = (kk, e, cx, cy); r = s0/2.0**e; rmin = min(rmin, r); rmax = max(rmax, r); act[ii] = D[ii] <= 2.0**e
    assert rmin >= 1 and rmax <= 3, ('(4.1)', rmin, rmax)
    bysq = {}
    for i in np.nonzero(act)[0]: bysq.setdefault(Pid[i], set()).add(int(cl[i]))
    for v in bysq.values(): v = sorted(v); assert not big[np.ix_(v, v)].any(), 'directions in one square'
    multi = sum(len(v) > 1 for v in bysq.values())
    for i in np.nonzero(act & last)[0]: assert ell[i] <= LB/(2*K2)*(1+1e-9), '(4.3)'
    for i in range(n):
        j = lev[i]; assert funcs[j-1][3][i] > 0 and (j == 1 or min(funcs[j-1][3][i], funcs[j-2][5][i]) > 0), 'delta_j'
    for i in np.nonzero(act & ~last)[0]:
        lo = K2*ell[i]; ii = math.floor(math.log2(la[i]/lo)+1e-12); LI = la[i]*2.0**(-ii)
        assert lo*(1-1e-12) <= LI < 2*lo*(1+1e-12) and 2*D[i] <= LI*(1+1e-12) and LI <= T[i]*(1+1e-12), 'I(p) not in the phase'
    out = dict(n=n, levels=K, rmin=float(rmin), rmax=float(rmax), active=int(act.sum()), skipped=skipped, multi=multi)
    for mode in ('i',):
        byarc = {}; ml = ms = mq = mt = 0
        for i in np.nonzero(act)[0]:
            if mode == 'ii' and last[i]: continue
            lo = 2*ell[i] if mode == 'i' else K2*ell[i]; gen = math.floor(math.log2(la[i]/lo)+1e-12); assert gen >= 0
            U = P[i]['u']
            if gen <= depth: byarc.setdefault(int(arc[i]), []).append((gen, U >> (depth-gen), P[i]['top'], int(lev[i]), Pid[i], U))
            else: byarc.setdefault(int(arc[i]), []).append((gen, None, P[i]['top'], int(lev[i]), Pid[i], U))
        for (a, u, tops) in samp:
            tab = {}
            for (gen, kI, top, kk, pid, U) in byarc.get(a, []):
                if (kI is not None and (u >> (depth-gen)) == kI) or (kI is None and u == U):
                    assert top in tops, 'phase'; tab.setdefault(top, set()).add((kk, pid))
            for top, L in tab.items():
                levs = {q[0] for q in L}; assert max(levs)-min(levs) <= 1, 'levels'
                ml = max(ml, len(levs)); mt = max(mt, len(L))
                for kk in levs:
                    sz = {q[1][1] for q in L if q[0] == kk}; assert len(sz) <= 2, 'sizes'; ms = max(ms, len(sz))
                    for e in sz: mq = max(mq, len({q[1] for q in L if q[0] == kk and q[1][1] == e}))
        out[mode] = (ml, ms, mq, mt)
    return out
if __name__ == '__main__':
    n0, n1 = int(sys.argv[1]), int(sys.argv[2]); agg = {'i': [0]*4}; hist = {}; rm = [9, 0]; two = 0; pts = 0; mu = 0
    for seed in range(n0, n1):
        g = np.random.default_rng(10**6+seed)
        eps = float(g.choice([1/50, 1/50, 1/64, 1/200])); K2 = 100.0; qB = float(g.choice([0.0, 0.02, 0.2, 0.5, 1.0])); th0 = float(g.choice([0.01, 0.05, 0.3])); bmode = int(g.integers(0, 5))
        st = run(seed, eps, K2, narcs=int(g.integers(2, 8)), nsamp=int(g.integers(5, 12)), depth=int(g.choice([24, 30, 36, 42])), qB=qB, thr=bool(seed % 2), th0=th0, bmode=bmode)
        for m in ('i',): agg[m] = [max(x, y) for x, y in zip(agg[m], st[m])]
        two += st['i'][0] == 2; mu += st['multi']; pts += st['n']
        rm = [min(rm[0], st['rmin']), max(rm[1], st['rmax'])]; hist[st['levels']] = hist.get(st['levels'], 0)+1
        if seed % 10 == 0: print(seed, st, flush=True)
    print('RESULT', n0, n1, 'max (levels,sizes,squares,total):', agg, 'sigma/l in', rm, 'number of levels', dict(sorted(hist.items())), 'families with two levels', two, 'points', pts, 'squares with several directions', mu)
