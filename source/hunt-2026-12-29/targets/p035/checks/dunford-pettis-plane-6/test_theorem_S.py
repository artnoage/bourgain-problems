"""Toy test of the deterministic parts (S2), (S3) of Theorem S, by complete enumeration of J.

W_J is an ARBITRARY family with (W0) only: calm on most strands, wild on bands of strands which are attached
to single labels (k,i) (so "own label = exceptional label" occurs), and bands of different labels overlap.
All objects of Section S (admissible points, N_{k,i}, H_{k,i}, d_{k,i}, Whitney partition, reference points,
kept points, hat W_J) are computed literally from their definitions on a finite set of points.
Checked for EVERY J and ALL pairs of kept points: the ratio in (S2) and the slope in (S3), and the same for the
McShane-and-clip variant of my own derivation.  Mutations of the definition are run to see that the test has power.
"""
import itertools
import sys
import numpy as np

TH0 = 0.01
ELL = 1.0


def tri(x):
    return 2 * np.abs(2 * (x - np.floor(x + 0.5))) - 1


TRIVIAL = False      # True: the trivial law W_J = -f_J (U_J = 0), which satisfies (W0), (W1), (W3), but not (W2)


def make(rng, q, n, nw=26, nt=41, wild=1.5, cross=True):
    t = np.linspace(0, 10 * ELL, nt)
    # strands: affine ones and Lipschitz zigzags, slopes <= 2 theta_0
    Y, aff = [], []
    base = np.sort(rng.uniform(-1, 1, nw))
    for w in range(nw):
        if rng.random() < 0.6:
            s = rng.uniform(-2, 2) * TH0 if cross else 0.0
            Y.append(base[w] + s * (t - 5)); aff.append(True)
        else:
            fr = rng.choice([0.2, 0.5, 1.0])
            Y.append(base[w] + 2 * TH0 / (4 * fr) * tri(fr * t + rng.random())); aff.append(False)
    Y = np.array(Y).T            # (nt, nw)
    aff = np.array(aff)
    # functions f_{k,i}: bumps, rare on every strand; label 0 = zero function
    f = np.zeros((q, n + 1, nt, nw))
    for k in range(q):
        for i in range(1, n + 1):
            c = np.array([rng.uniform(0, 10), rng.uniform(-1, 1)])
            r = rng.choice([0.05, 0.1, 0.2, 0.4])
            dist = np.hypot(t[:, None] - c[0], Y - c[1])
            g = np.maximum(0, r - dist)
            if rng.random() < 0.4:   # oscillation inside of the bump
                g = np.minimum(g, np.abs(((Y - c[1]) / (r / 4)) % 2 - 1) * r / 4)
            f[k, i] = rng.choice([-1, 1]) * g
    # exceptional bands
    band = np.zeros((q, n + 1, nt, nw)); bpar = {}
    for k in range(q):
        for i in range(1, n + 1):
            if rng.random() < 0.75:
                a = rng.uniform(-1, 1); b = rng.uniform(0.05, 0.5); bpar[k, i] = (a, b)
                prof = np.maximum(0, b - np.abs(Y - a))        # lateral slope 1
                osc = tri(rng.choice([0.3, 0.8, 1.7]) * t + rng.random())
                band[k, i] = wild * prof * osc[:, None]
    Js = list(itertools.product(range(n + 1), repeat=q))
    PJ = np.array([np.prod([0.5 if i == 0 else 0.5 / n for i in J]) for J in Js])
    fJ = np.zeros((len(Js), nt, nw)); WJ = np.zeros_like(fJ)
    for a, J in enumerate(Js):
        fJ[a] = sum(f[k, J[k]] for k in range(q))
        calm = rng.uniform(-0.45, 0.45) * Y + rng.uniform(-1, 1)
        WJ[a] = calm
        for k in range(q):
            if J[k] and band[k, J[k]].any():      # time dependence is redrawn for every J (not additive in the labels)
                a0, b0 = bpar[k, J[k]]
                prof = np.maximum(0, b0 - np.abs(Y - a0))
                WJ[a] = WJ[a] + wild * prof * tri(rng.choice([0.3, 0.8, 1.7]) * t + rng.random())[:, None]
        if q > 1 and rng.random() < 0.3:          # additional wild band which belongs to no single label
            a0, b0 = rng.uniform(-1, 1), rng.uniform(0.05, 0.4)
            WJ[a] = WJ[a] + wild * np.maximum(0, b0 - np.abs(Y - a0)) * tri(rng.choice([0.3, 0.8, 1.7]) * t + rng.random())[:, None]
    if TRIVIAL:
        WJ = -fJ
    return t, Y, aff, f, Js, PJ, fJ, WJ


def lateral_lip(U, Y):
    """largest lateral Lipschitz constant among the strands at equal times"""
    dy = np.abs(Y[:, :, None] - Y[:, None, :])
    best = 0.0
    for a in range(U.shape[0]):
        du = np.abs(U[a][:, :, None] - U[a][:, None, :])
        m = dy > 1e-12
        best = max(best, (du[m] / dy[m]).max())
        assert du[~m].max(initial=0) < 1e-9
    return best


def run(rng, q, n, nu2, nu3, kappa=0.5, etaS=TH0, mutate=None, verbose=False):
    t, Y, aff, f, Js, PJ, fJ, WJ = make(rng, q, n)
    nt, nw = Y.shape
    nJ = len(Js)
    idx = {J: a for a, J in enumerate(Js)}
    off = np.array([[idx[tuple(0 if kk == k else J[kk] for kk in range(q))] for k in range(q)] for J in Js])
    Abar = max(1.0, lateral_lip(fJ + WJ, Y))
    # points
    Ds = [0.0, 0.15, 0.6]
    pts = [(w, it, D) for D in Ds for w in range(nw) for it in range(nt) if D > 0 or aff[w]]
    w_ = np.array([p[0] for p in pts]); it_ = np.array([p[1] for p in pts]); D_ = np.array([p[2] for p in pts])
    X = np.stack([t[it_], Y[it_, w_]], 1)
    adt = np.abs(t[:, None] - t[None, :])            # t', t
    # events S_J(p), F_J(p)
    S = np.zeros((nJ, len(pts)), bool); Fl = np.zeros_like(S)
    bound = np.maximum(adt[:, it_], D_[None, :])     # (t', p)
    for a, J in enumerate(Js):
        W = WJ[a]
        dif = np.abs(W[:, w_] - W[it_, w_][None, :])
        S[a] = (dif <= etaS * bound + 1e-12).all(0)
        dfs = [np.abs(f[k, J[k]][:, w_] - f[k, J[k]][it_, w_][None, :]) for k in range(q)]
        tot = sum(dfs)
        ok = np.zeros(len(pts), bool)
        for k0 in range(q):
            ok |= ((tot - dfs[k0]) <= kappa * bound + 1e-12).all(0)
        Fl[a] = ok
    PS = (PJ[:, None] * ~S).sum(0)
    adm = PS <= nu3
    condS = {}
    for k in range(q):
        for i in range(n + 1):
            sel = np.array([J[k] == i for J in Js]); pr = PJ[sel].sum()
            adm &= (PJ[sel][:, None] * ~Fl[sel]).sum(0) / pr <= nu3
            condS[k, i] = (PJ[sel][:, None] * ~S[sel]).sum(0) / pr
    A = np.where(adm)[0]
    if len(A) == 0:
        return None
    N = {(k, i): (condS[k, i] > nu2) & adm if i else np.zeros(len(pts), bool) for k in range(q) for i in range(n + 1)}
    norm = lambda d: np.abs(d[..., 1]) + TH0 * np.abs(d[..., 0])
    DX = norm(X[:, None, :] - X[None, :, :])
    EU = np.hypot(X[:, None, 0] - X[None, :, 0], X[:, None, 1] - X[None, :, 1])
    # reference points
    dist = {}; ref = {}; star = np.zeros(len(pts), bool)
    zref = {}
    for key, Nk in N.items():
        k, i = key
        if i == 0 or not Nk.any():
            continue
        H = np.where(adm & ~Nk)[0]
        if len(H) == 0:
            dist[key] = np.full(len(pts), np.inf); ref[key] = None; continue
        M = np.maximum(DX[:, H], D_[H][None, :])
        d = M.min(1); dist[key] = d
        star |= Nk & (D_ == 0) & (d == 0)
        zref[key] = H[M.argmin(1)]
        pos = np.where(d > 0)[0]
        # greedy maximal family of disjoint balls B(x_a, d(x_a)/20)
        fam = []
        for x in pos:
            if all(DX[x, a] >= (d[x] + d[a]) / 20 for a in fam):
                fam.append(x)
        fam = np.array(fam)
        if len(fam):
            psi = np.clip(2 - 8 * DX[:, fam] / d[fam][None, :], 0, 1)
            sm = psi.sum(1)
            assert (sm[pos] >= 1 - 1e-9).all()
            phi = np.where(sm[:, None] > 0, psi / np.maximum(sm[:, None], 1e-300), 0)
            za = np.array([H[np.where(M[a] < 1.5 * d[a])[0][0]] for a in fam])
        else:
            phi = np.zeros((len(pts), 0)); za = np.array([], int)
        ref[key] = (phi, za, d, H, M)
    r2 = 0.0; r3 = 0.0; nkept = 0; ncase = [0, 0]; r2m = 0.0; r3m = 0.0; two = 0; notnear = 0
    disc = 0
    Lm = 4 * Abar + 4
    for a, J in enumerate(Js):
        Kp = np.stack([N[k, J[k]] for k in range(q)])       # (q, pts)
        cnt = Kp.sum(0)
        Wh = np.full(len(pts), np.nan); Wm = np.full(len(pts), np.nan)
        good0 = adm & ~star & Fl[a] & (cnt == 0) & S[a]
        Wh[good0] = WJ[a][it_[good0], w_[good0]]; Wm[good0] = Wh[good0]
        lab = np.full(len(pts), -1); lab[good0] = -1
        for k in range(q):
            key = (k, J[k])
            if J[k] == 0:
                continue
            cand = np.where(adm & ~star & Fl[a] & (cnt == 1) & Kp[k])[0]
            if mutate == 'twolabels':
                cand = np.where(adm & ~star & Fl[a] & (cnt >= 1) & Kp[k])[0]
            if len(cand) == 0:
                continue
            b = off[a, k]
            Sb = S[b]
            cand = cand[Sb[cand]]
            if ref[key] is None:
                Wh[cand] = WJ[b][it_[cand], w_[cand]]; Wm[cand] = Wh[cand]; lab[cand] = k; continue
            phi, za, d, H, M = ref[key]
            DJ = WJ[a] - WJ[b]
            okz = S[a] & S[b]
            for p in cand:
                if d[p] > 0:
                    act = np.where(phi[p] > 0)[0]; zs = za[act]; wt = phi[p][act]
                else:
                    zs = np.array([H[np.where(M[p] < D_[p])[0][0]]]); wt = np.array([1.0])
                if mutate == 'noref' or okz[zs].all():
                    Wh[p] = WJ[b][it_[p], w_[p]] + (wt * DJ[it_[zs], w_[zs]]).sum(); lab[p] = k
            # McShane-and-clip variant, one reference point per point
            Mc = 1e9
            G = H[okz[H]]
            if len(G):
                val = DJ[it_[G], w_[G]]
                cJ = (val[None, :] + Lm * (DX[np.ix_(cand, G)] + D_[G][None, :])).min(1)
                kk = okz[zref[key][cand]]
                Wm[cand[kk]] = WJ[b][it_[cand[kk]], w_[cand[kk]]] + cJ[kk]
        kept = np.where(~np.isnan(Wh))[0]
        nkept += len(kept); disc += (adm & ~star).sum() - len(kept)
        ncase[0] += (lab[kept] < 0).sum(); ncase[1] += (lab[kept] >= 0).sum()
        for WW, which in ((Wh, 0), (Wm, 1)):
            kp = np.where(~np.isnan(WW))[0]
            if len(kp) < 2:
                continue
            V = fJ[a][it_[kp], w_[kp]] + WW[kp]
            R = np.maximum(EU[np.ix_(kp, kp)], np.maximum(D_[kp][:, None], D_[kp][None, :]))
            dV = np.abs(V[:, None] - V[None, :])
            z = R < 1e-12
            if dV[z].max(initial=0) > 1e-9:
                ratio = np.inf
            else:
                ratio = (dV[~z] / R[~z]).max(initial=0)
            if which == 0:
                r2 = max(r2, ratio)
            else:
                r2m = max(r2m, ratio)
            # (S3): D = 0, same strand, same class T_r
            for w in np.unique(w_[kp]):
                for c in range(-1, q):
                    s = kp[(w_[kp] == w) & (D_[kp] == 0) & (lab[kp] == c)] if which == 0 else \
                        kp[(w_[kp] == w) & (D_[kp] == 0) & (np.where(cnt[kp] == 0, -1, Kp[:, kp].argmax(0)) == c)]
                    if len(s) > 1:
                        dt = np.abs(t[it_[s]][:, None] - t[it_[s]][None, :]); m = dt > 0
                        sl = (np.abs(WW[s][:, None] - WW[s][None, :])[m] / dt[m]).max()
                        if which == 0:
                            r3 = max(r3, sl)
                        else:
                            r3m = max(r3m, sl)
    return dict(Abar=Abar, adm=len(A), pts=len(pts), kept=nkept, own=ncase[1], disc=disc, r2=r2, r3=r3, r2m=r2m, r3m=r3m,
                nex=sum(int(v.sum()) for v in N.values()), star=int(star.sum()))


if __name__ == '__main__':
    seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    TRIVIAL = len(sys.argv) > 2 and sys.argv[2] == 'trivial'
    for q, n in ((1, 12), (2, 7), (3, 4)):
        for mut in (None, 'noref', 'twolabels'):
            if q == 1 and mut == 'twolabels':
                continue
            best = dict(r2=0, r3=0, r2m=0, r3m=0); own = 0; kept = 0; disc = 0; nex = 0; star = 0; ab = 0
            for s in range(seeds):
                rng = np.random.default_rng(1000 * q + s)
                res = run(rng, q, n, nu2=0.5, nu3=0.25, mutate=mut)
                if res is None:
                    continue
                for kx in best:
                    best[kx] = max(best[kx], res[kx] / ((res['Abar'] + 1) * (TH0 if kx.startswith('r3') else 1)))
                own += res['own']; kept += res['kept']; disc += res['disc']; nex += res['nex']; star += res['star']; ab = max(ab, res['Abar'])
            print(f"q={q} n={n} mutation={mut}: kept={kept} (class ii: {own}) discarded={disc} A_*={star} maxAbar={ab:.2f} | "
                  f"(S2) ratio/(Abar+1)={best['r2']:.3f}  (S3) slope/(theta0(Abar+1))={best['r3']:.3f} | "
                  f"McShane variant: {best['r2m']:.3f}, {best['r3m']:.3f}", flush=True)
