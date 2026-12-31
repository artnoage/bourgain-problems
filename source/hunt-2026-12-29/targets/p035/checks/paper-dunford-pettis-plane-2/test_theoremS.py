#!/usr/bin/env python3
"""Own test of Theorem S: the construction of S.1 - S.3 is carried out for explicit families f_{k,i}, W_J (all J of a
small product space, exact probabilities).  W_J is arbitrary apart from (W0); its slopes along some strands are of
order 1 for some labels and for some pairs of labels, so there are many exceptional labels at all scales 1 ... 1e-6.
Measured are the constants in (S2), (S3), (S5) divided by (Abar+1); they must stay bounded for all scales.
"""
import numpy as np, itertools, sys, math
rng = None
TH0 = 0.01; ELL = 1.0

def tri(x):                      # 1-Lipschitz triangular wave of period 1 (values in [0,1/2])
    y = x-np.floor(x); return np.minimum(y, 1-y)

class Bump:
    """a (1/2)-Lipschitz bump around the line c(t)=a+bt, lateral size h, with slopes 1/2 in t"""
    def __init__(s, a, b, h, amp):
        s.a, s.b, s.h, s.amp = a, b, h, amp; s.ph = rng.random(); s.sg = rng.choice([-1, 1]); s.per = h*rng.uniform(1, 4)
    def __call__(s, t, y):
        lat = np.maximum(0, s.h-np.abs(y-s.a-s.b*t))/2
        return s.sg*s.amp*np.minimum(lat, s.per*tri(t/s.per+s.ph)/2)

class Zero:
    def __call__(s, t, y): return 0*t+0*y

def run(seed, nw=26, n=6, q=3, stats=None, verbose=False):
    global rng
    rng = np.random.default_rng(seed)
    # strands
    a = [0.0]; b = [0.0]
    while len(a) < nw:
        j = rng.integers(len(a)); a.append(np.clip(a[j]+rng.choice([-1, 1])*10**(-rng.uniform(0, 6)), -4, 4))
        b.append(b[j] if rng.random() < .5 else rng.uniform(-2*TH0, 2*TH0)*rng.choice([1, .1, .001]))
    a, b = np.array(a), np.array(b)
    Y = lambda w, t: a[w]+b[w]*t
    # functions
    def bump(amp):
        w = rng.integers(nw); h = 10**(-rng.uniform(0, 6)); return Bump(a[w]+h*rng.uniform(-.5, .5), b[w], h, amp)
    f = [[Zero()]+[bump(1.0) for _ in range(n)] for _ in range(q)]
    G = [[Zero()]+[bump(1.0) if rng.random() < .8 else Zero() for _ in range(n)] for _ in range(q)]
    GG = {}
    for k in range(q):
        for l in range(k):
            for i in range(1, n+1):
                for j in range(1, n+1):
                    if rng.random() < .25: GG[k, i, l, j] = bump(1.0)
    Abar = (q+q+q*(q-1)/2)/2                     # sure lateral Lipschitz constant of all U_J
    Js = list(itertools.product(range(n+1), repeat=q)); index = {J: m for m, J in enumerate(Js)}
    pr = np.array([np.prod([.5 if i == 0 else .5/n for i in J]) for J in Js])
    Jarr = np.array(Js)
    def W(J, t, y):
        s = 0*t+0*y
        for k in range(q): s = s+G[k][J[k]](t, y)
        for (k, i, l, j), g in GG.items():
            if J[k] == i and J[l] == j: s = s+g(t, y)
        return s
    def fJ(J, t, y):
        s = 0*t+0*y
        for k in range(q): s = s+f[k][J[k]](t, y)
        return s
    # time nodes: uniform and clusters
    tn = list(np.linspace(-5, 5, 41))
    for _ in range(4):
        c = rng.uniform(-5, 5)
        for u in np.linspace(0, 6, 13):
            for s in (-1, 1):
                if abs(c+s*10**-u) <= 5: tn.append(c+s*10**-u)
    tn = np.unique(np.array(tn)); nt = len(tn)
    ww, tt = np.meshgrid(np.arange(nw), tn, indexing='ij'); yy = a[ww]+b[ww]*tt
    WT = np.stack([W(J, tt, yy) for J in Js]); FT = np.stack([fJ(J, tt, yy) for J in Js])      # [J,w,t]
    fk = [[g(tt, yy) for g in f[k]] for k in range(q)]
    off = np.zeros((len(Js), q), int)
    for m, J in enumerate(Js):
        for k in range(q): L = list(J); L[k] = 0; off[m, k] = index[tuple(L)]
    # points
    P = []
    for w in range(nw):
        for it in rng.choice(nt, 26, replace=False):
            P.append((w, it, 0.0))
            if rng.random() < .35: P.append((w, it, 10**(-rng.uniform(0, 6))))
    pw = np.array([p[0] for p in P]); pt = np.array([p[1] for p in P]); pD = np.array([p[2] for p in P])
    px = tn[pt]; py = a[pw]+b[pw]*px; NP = len(P)
    etaS = 0.002; kappa = .5; nu2 = .5; nu3 = .25
    S = np.zeros((len(Js), NP), bool); Fl = np.zeros((len(Js), NP), bool)
    for m in range(NP):
        w, it, D = P[m]
        den = np.maximum(np.abs(tn-tn[it]), D); den[it] = max(D, 1e-300)
        S[:, m] = np.all(np.abs(WT[:, w, :]-WT[:, w, it][:, None]) <= etaS*den+1e-13, axis=1)
        inc = np.stack([np.stack([np.abs(fk[k][i][w]-fk[k][i][w][it]) for i in range(n+1)]) for k in range(q)])  # [k,i,t]
        tot = sum(inc[k][Jarr[:, k]] for k in range(q))
        okk = np.stack([np.all(tot-inc[k][Jarr[:, k]] <= kappa*den+1e-13, axis=1) for k in range(q)])
        Fl[:, m] = okk.any(axis=0)
    cond = lambda ev, k, i: (pr[Jarr[:, k] == i] @ ev[Jarr[:, k] == i])/pr[Jarr[:, k] == i].sum()
    adm = (pr @ (~S) <= nu3)
    for k in range(q):
        for i in range(n+1): adm &= cond(~Fl, k, i) <= nu3
    A = np.where(adm)[0]
    if len(A) < 30: return
    Nki = np.zeros((q, n+1, NP), bool)
    for k in range(q):
        for i in range(1, n+1): Nki[k, i] = adm & (cond(~S, k, i) > nu2)
    # distances
    nor = lambda dx, dy: np.abs(dy)+TH0*np.abs(dx)
    DX = px[:, None]-px[None]; DY = py[:, None]-py[None]; NN = nor(DX, DY); EE = np.hypot(DX, DY)
    What = np.full((len(Js), NP), np.nan); kept = np.zeros((len(Js), NP), bool)
    dki = {}; phi = {}; case = np.zeros((len(Js), NP), int)-1
    for k in range(q):
        for i in range(1, n+1):
            H = np.where(adm & ~Nki[k, i])[0]; Np = np.where(Nki[k, i])[0]
            if len(H) == 0: dki[k, i] = np.full(NP, np.inf); phi[k, i] = None; continue
            d = np.min(np.maximum(NN[:, H], pD[H][None]), axis=1); dki[k, i] = d
            ref = {}
            pos = [p for p in Np if d[p] > 0]
            cen = []
            for p in sorted(pos, key=lambda p: -d[p]):          # maximal family with disjoint balls
                if all(NN[p, c] > (d[p]+d[c])/20 for c in cen): cen.append(p)
            zc = {c: H[np.argmin(np.maximum(NN[c, H], pD[H]))] for c in cen}
            for p in pos:
                psi = {c: min(1., max(0., 2-8*NN[p, c]/d[c])) for c in cen}
                psi = {c: v for c, v in psi.items() if v > 0}; s = sum(psi.values()); assert s >= 1
                ref[p] = {}
                for c, v in psi.items():
                    z = zc[c]; ref[p][z] = ref[p].get(z, 0)+v/s; assert max(NN[p, z], pD[z]) <= 3*d[p]*(1+1e-9)
            for p in Np:
                if d[p] == 0:
                    if pD[p] == 0: continue                      # A_*
                    z = H[np.argmin(np.maximum(NN[p, H], pD[H]))]; ref[p] = {z: 1.0}
            phi[k, i] = ref
    WP = WT[:, pw, pt]; FP = FT[:, pw, pt]
    for m, J in enumerate(Js):
        ex = np.stack([Nki[k, J[k]] for k in range(q)]); cnt = ex.sum(axis=0)
        for p in A:
            if not Fl[m, p]: continue
            if cnt[p] == 0:
                if S[m, p]: kept[m, p] = True; What[m, p] = WP[m, p]; case[m, p] = 0
            elif cnt[p] == 1:
                k = int(np.argmax(ex[:, p])); i = J[k]; o = off[m, k]
                if not S[o, p]: continue
                if phi[k, i] is None: kept[m, p] = True; What[m, p] = WP[o, p]; case[m, p] = k+1; continue
                if p not in phi[k, i]: continue
                R = phi[k, i][p]
                if all(S[m, z] and S[o, z] for z in R):
                    kept[m, p] = True; case[m, p] = k+1
                    What[m, p] = WP[o, p]+sum(v*(WP[m, z]-WP[o, z]) for z, v in R.items())
    # (S2), (S3)
    R = np.maximum(EE, np.maximum(pD[:, None], pD[None]))
    for m in range(len(Js)):
        K = np.where(kept[m])[0]
        if len(K) < 2: continue
        g = (FP[m]+What[m])[K]; dif = np.abs(g[:, None]-g[None]); r = R[np.ix_(K, K)]; ok = r > 1e-12
        ratio = np.where(ok, dif/np.where(ok, r, 1), 0); s2 = ratio.max()/(Abar+1)
        c = case[m][K]; two = (c[:, None] != c[None]) & (c[:, None] > 0) & (c[None] > 0)
        same = (c[:, None] == c[None]) & (c[:, None] > 0)
        stats['S2'] = max(stats['S2'], s2); stats['S2 two labels'] = max(stats['S2 two labels'], (ratio*two).max()/(Abar+1))
        stats['S2 same label'] = max(stats['S2 same label'], (ratio*same).max()/(Abar+1))
        stats['pairs'] += len(K)**2//2; stats['kept, corrected'] += int((c > 0).sum()); stats['kept'] += len(K)
        stats['pairs two labels'] += int(two.sum())//2
        z = pD[K] == 0; sm = (pw[K][:, None] == pw[K][None]) & (c[:, None] == c[None]) & z[:, None] & z[None]
        dt = np.abs(px[K][:, None]-px[K][None]); ok = sm & (dt > 1e-12)
        w_ = What[m][K]; sl = np.where(ok, (np.abs(w_[:, None]-w_[None])-etaS*dt-1e-12)/np.where(ok, dt, 1), 0).max()
        stats['S3/(theta0(A+1))'] = max(stats['S3/(theta0(A+1))'], sl/(TH0*(Abar+1)))
        # uncorrected law, for comparison
        gg = (FP[m]+WP[m])[A]; 
        # slope of the uncorrected W_J along strands at the points with one exceptional label
    # (S5) in the situations A3 and B
    etaO = 0.01
    for _ in range(60):
        p0 = rng.choice(A); rho = 10**(-rng.uniform(0, 6)); xs = np.array([px[p0], py[p0]])+rho*rng.uniform(-1, 1, 2)*np.array([1, .7])
        if abs(xs[0]) > 5: continue
        near = np.array([p for p in A if math.hypot(px[p]-xs[0], py[p]-xs[1]) <= rho and pD[p] <= rho])
        if len(near) < 2: continue
        th3 = 10**(-rng.uniform(0, 2))
        m = rng.integers(len(Js)); J = Js[m]
        grid = lambda b: np.concatenate([xs[1]+100*b*np.linspace(-1, 1, 401), xs[1]+b*np.linspace(-1, 1, 101)])
        for k in range(q):
            i = J[k]; o = off[m, k]
            KK = lambda e: {l for l in range(q) if Nki[l, J[l], e]}
            ds = np.inf
            if i:
                H = np.where(adm & ~Nki[k, i])[0]
                if len(H): ds = np.min(np.maximum(nor(px[H]-xs[0], py[H]-xs[1]), pD[H]))
            osc = lambda JJ, b: np.ptp(W(JJ, xs[0]+0*grid(b), grid(b)))
            e_ = max(osc(J, rho), osc(Js[o], rho))/rho
            if i and 6*rho < ds < np.inf: e_ = max(e_, max(osc(J, ds), osc(Js[o], ds))/ds)
            ff = np.array([[g(x, y) for x in xs[0]+100*rho*np.linspace(-1, 1, 9)[:, None] for y in [xs[1]+100*rho*np.linspace(-1, 1, 41)]]
                           for l, g in ((l, f[l][J[l]]) for l in range(q)) if l != k])
            e_ = max(e_, sum(np.ptp(v) for v in ff)/rho, etaS/TH0)
            # net from the sample
            cls = {}
            for p in near:
                cl = (int(px[p]/(.17*th3*rho)//1), int(py[p]/(.17*th3*rho)//1), 0 if pD[p] <= .5*th3*rho else int(2*math.log2(pD[p]/rho)//1)+100)
                cls.setdefault(cl, p)
            E = list(rng.choice(near, min(3, len(near)), replace=False))
            if not all(KK(e) <= {k} for e in list(cls.values())+E): continue
            Kp = [p for p in near if kept[m, p]]
            if len(Kp) < 2: continue
            v = What[m][Kp]; D_ = pD[Kp]
            case_ = 'B' if (i and ds > 6*rho) else 'A'
            for v0 in ([W(J, xs[0], xs[1])] if case_ == 'A' else [v[0]]):
                Ek = [e for e in E if kept[m, e]]
                big = 60*(Abar+1)*np.maximum(D_, th3*rho)
                ex = np.maximum(0, np.abs(v-v0)-big).max()/(e_*rho)
                exE = max([abs(What[m, e]-v0) for e in Ek]+[0])/(e_*rho)
                stats['S5 '+case_] = max(stats['S5 '+case_], ex, exE); stats['#S5 '+case_] += 1
    stats['A3'] += int(sum(case[m][p] > 0 for m in range(0, len(Js), 7) for p in A[:5]))
    stats['admissible'] += len(A); stats['points'] += NP
    stats['exceptional (p,k,i)'] += int(Nki.sum())

if __name__ == '__main__':
    import collections
    st = collections.defaultdict(float)
    n0 = int(sys.argv[1]); n1 = int(sys.argv[2])
    for sd in range(n0, n1): run(sd, stats=st)
    for k in sorted(st): print(f'{k:22s} {st[k]:.4g}')
