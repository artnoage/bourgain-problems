"""Toy model for Theorem S of [Q] (discrete times): the definitions of Section S are carried out literally (admissible points, exceptional labels K_p(J),
the distance d_{k,i}, partition of unity, reference points, kept points, corrected values), for EVERY J, with functions W_J which are constant along
the strands w for J outside of a set Bad_w and as wild as (W0) allows for J in Bad_w. Bad_w is a union of cylinders {i_k=i}: the strands of the
label (k,i) are the strands along which W_J is bad if i_k=i (the dangerous case).  Printed: the largest quotients in (S2) and (S3), in units of Abar+1.
Labels: q groups, 4 labels each with probability 1/8, i_k=0 with probability 1/2; nu_3=1/4, nu_2=1/2."""
import sys, itertools
import numpy as np


def main(seed, q=4, nw=48, nt=13, th0=0.01, Abar=4.0, etaS=None, kappa=0.5):
    g = np.random.default_rng(seed); etaS = th0*float(g.choice([1.0, 0.1])) if etaS is None else etaS
    T = np.linspace(0, 10, nt); labels = [(k, i) for k in range(q) for i in range(1, 5)]
    Js = np.array(list(itertools.product(range(5), repeat=q))); PJ = np.where(Js == 0, 0.5, 0.125).prod(1); nJ = len(Js)
    # strands: clusters at many scales; affine ones (D=0) and wavy ones
    cen = g.uniform(-2, 2, 3); Y = np.zeros((nw, nt)); affine = np.zeros(nw, bool); hstar = 0.02
    for w in range(nw):
        a = cen[g.integers(3)]+10.0**(-g.uniform(0, 4))*g.normal(); b = g.uniform(-1, 1)*th0*float(g.choice([1, 0.1, 0.0])); t0 = T[g.integers(nt)]
        Y[w] = a+b*(T-t0); affine[w] = g.uniform() < 0.6
        if not affine[w]:
            z = np.cumsum(g.choice([-1, 1], nt))*th0*0.9*(T[1]-T[0]); Y[w] += z-z[nt//2]
    assert np.abs(Y).max() <= 5 and (np.abs(np.diff(Y, axis=1)) <= 2*th0*(T[1]-T[0])+1e-12).all()
    # label functions: tents around horizontal bands, with a large t-derivative inside of the band
    F = {}
    for (k, i) in labels:
        yc = cen[g.integers(3)]+10.0**(-g.uniform(0, 3))*g.normal(); amp = float(g.choice([0.0, 0.01, 0.1, 1.0])); s = float(g.choice([-1, 1])); per = float(g.choice([2.0, 7.0, 40.0]))
        tri = np.abs(((T+g.uniform(0, per)) % per)-per/2)*0.7*s                                   # 0.7-Lipschitz in t
        F[(k, i)] = lambda y, yc=yc, amp=amp, tri=tri: np.sign(tri)*np.minimum(np.abs(tri), np.maximum(amp-0.7*np.abs(y-yc), 0))
    fval = np.zeros((q, 5, nw, nt))
    for (k, i) in labels: fval[k, i] = F[(k, i)](Y)
    fJ = np.zeros((nJ, nw, nt))
    for k in range(q): fJ += fval[k, Js[:, k]]
    # bad sets
    bad = np.zeros((nJ, nw), bool); own = []
    for w in range(nw):
        r = g.uniform()
        if r < 0.45: cy = [labels[g.integers(len(labels))]]
        elif r < 0.6: cy = [labels[g.integers(len(labels))] for _ in range(2)]
        else: cy = []
        if w % 2 and own and g.uniform() < 0.7: cy = own[-1]                                     # neighbours in the list with the same own label
        own.append(cy)
        for (k, i) in cy: bad[:, w] |= Js[:, k] == i
    # W_J at the strands
    W = np.zeros((nJ, nw, nt)); dY = np.abs(Y[:, None]-Y[None])                                   # nw,nw,nt
    for j in range(nJ):
        G = np.nonzero(~bad[j])[0]; Bd = np.nonzero(bad[j])[0]; f = fJ[j]
        De = np.maximum(Abar*dY[np.ix_(G, G)]-np.abs(f[G][:, None]-f[G][None]), 0).min(-1)
        for m in range(len(G)): De = np.minimum(De, De[:, m][:, None]+De[m][None])
        c = g.normal(size=len(G))*10.0**(-g.uniform(0, 3, len(G))); c = (c[None]+De).min(1)
        U = np.zeros((nw, nt)); U[G] = f[G]+c[:, None]; done = list(G)
        if not done: U[Bd[0]] = g.normal(); done = [Bd[0]]; Bd = Bd[1:]
        for w in g.permutation(Bd):
            lo = (U[done]-Abar*dY[done, w]).max(0); hi = (U[done]+Abar*dY[done, w]).min(0); assert (lo <= hi+1e-9).all()
            mode = g.integers(3); u = g.uniform(size=nt) if mode == 0 else (g.integers(0, 2, nt) if mode == 1 else np.full(nt, float(g.integers(0, 2))))
            U[w] = np.clip(lo+u*(hi-lo), np.minimum(lo, hi), np.maximum(lo, hi)) ; done.append(w)
        assert (np.abs(U[:, None]-U[None]) <= Abar*dY+1e-9).all()                                # (W0) at the strands
        W[j] = U-f
    # points
    P = []
    for w in range(nw):
        for m in range(nt):
            if affine[w]: P.append((w, m, 0.0))
            for D in g.choice([hstar, 0.05, 0.2, 0.7, 1.0], 1 if affine[w] else 2, replace=False): P.append((w, m, float(D)))
    pw = np.array([p[0] for p in P]); pm = np.array([p[1] for p in P]); pD = np.array([p[2] for p in P]); n = len(P)
    X = np.stack([T[pm], Y[pw, pm]], 1); Mx = np.maximum(np.abs(T[None]-T[pm][:, None]), pD[:, None])            # n,nt
    tol = 1e-9
    S = np.zeros((nJ, n), bool); Fl = np.zeros((nJ, n), bool)
    for j in range(nJ):
        wj = W[j]; S[j] = (np.abs(wj[pw]-wj[pw, pm][:, None]) <= etaS*Mx+tol).all(1)
        dif = np.stack([np.abs(fval[k, Js[j, k]][pw]-fval[k, Js[j, k]][pw, pm][:, None]) for k in range(q)]); tot = dif.sum(0)
        for k0 in range(q): Fl[j] |= (tot-dif[k0] <= kappa*Mx+tol).all(1)
    nu3, nu2 = 0.25, 0.5; idx = {tuple(J): j for j, J in enumerate(Js)}
    off = np.array([[idx[tuple(np.where(np.arange(q) == k, 0, J))] for k in range(q)] for J in Js])
    adm = ((~S*PJ[:, None]).sum(0) <= nu3+1e-12)
    cond = {}
    for k in range(q):
        for i in range(5):
            m = Js[:, k] == i; pp = PJ[m]/PJ[m].sum(); adm &= (~Fl[m]*pp[:, None]).sum(0) <= nu3+1e-12; cond[(k, i)] = (~S[m]*pp[:, None]).sum(0)
    A = np.nonzero(adm)[0]; norm = lambda a, b: np.abs(a[..., 1]-b[..., 1])+th0*np.abs(a[..., 0]-b[..., 0])
    N = {(k, i): (cond[(k, i)] > nu2+1e-12) & adm for (k, i) in labels}; Astar = np.zeros(n, bool); Ref = {}
    for (k, i) in labels:
        H = np.nonzero(adm & ~N[(k, i)])[0]; Nn = np.nonzero(N[(k, i)])[0]
        if not len(Nn): continue
        if not len(H): Ref[(k, i)] = {p: (np.inf, []) for p in Nn}; continue
        dm = np.maximum(norm(X[Nn][:, None], X[H][None]), pD[H][None]); d = dm.min(1); R = {}
        Astar[Nn[(d <= 1e-13) & (pD[Nn] == 0)]] = True
        pos = np.nonzero(d > 1e-13)[0]; xa = []
        for a in g.permutation(pos):                                                             # maximal disjoint family among these points
            if all(norm(X[Nn[a]], X[Nn[b]]) > (d[a]+d[b])/20 for b in xa): xa.append(a)
        za = [H[int(np.argmax(dm[a] < 1.5*d[a]))] for a in xa]
        for a in range(len(Nn)):
            p = Nn[a]
            if d[a] > 1e-13:
                psi = np.array([min(1.0, max(0.0, 2-8*norm(X[p], X[Nn[b]])/d[b])) for b in xa]); assert psi.sum() >= 1-1e-9
                R[p] = (d[a], [(z, v) for z, v in zip(za, psi/psi.sum()) if v > 0])
                for z, v in R[p][1]: assert max(norm(X[p], X[z]), pD[z]) <= 3*d[a]+1e-12
            elif pD[p] > 0:
                z = H[int(np.argmax(np.maximum(norm(X[p], X[H]), pD[H]) < pD[p]))]; R[p] = (0.0, [(z, 1.0)])
        Ref[(k, i)] = R
    # kept points and corrected values for every J; (S2), (S3)
    r2 = r3 = rc = 0.0; kept2 = tot_k = 0; twolab = 0
    for j in range(nJ):
        wj = W[j]; val = np.full(n, np.nan); va0 = np.full(n, np.nan); kset = np.full(n, -1)
        for p in A:
            if Astar[p] or not Fl[j, p]: continue
            K = [k for k in range(q) if Js[j, k] and N[(k, Js[j, k])][p]]
            if not K:
                if S[j, p]: val[p] = va0[p] = wj[pw[p], pm[p]]; kset[p] = q
            elif len(K) == 1:
                k = K[0]; j0 = off[j, k]; w0 = W[j0]
                if not S[j0, p]: continue
                ref = Ref[(k, Js[j, k])][p][1]
                if all(S[j, z] and S[j0, z] for z, v in ref):
                    val[p] = w0[pw[p], pm[p]]+sum(v*(wj[pw[z], pm[z]]-w0[pw[z], pm[z]]) for z, v in ref); kset[p] = k; kept2 += 1; va0[p] = w0[pw[p], pm[p]]
        kp = np.nonzero(kset >= 0)[0]; tot_k += len(kp)
        if len(kp) < 2: continue
        G = fJ[j][pw[kp], pm[kp]]+val[kp]; XX = X[kp]
        R = np.maximum(np.hypot(XX[:, 0][:, None]-XX[:, 0][None], XX[:, 1][:, None]-XX[:, 1][None]), np.maximum(pD[kp][:, None], pD[kp][None]))
        dG = np.abs(G[:, None]-G[None]); zero = R <= 1e-13; assert dG[zero].max(initial=0) <= 1e-7, 'S2 at one place'
        q2 = np.where(zero, 0, dG/np.where(zero, 1, R)); r2 = max(r2, q2.max()/(Abar+1)); tl = np.minimum(kset[kp][:, None], kset[kp][None]) < q
        twolab += int(((kset[kp][:, None] != kset[kp][None]) & tl & (np.maximum(kset[kp][:, None], kset[kp][None]) < q)).sum()//2)
        G0 = fJ[j][pw[kp], pm[kp]]+va0[kp]; rc = max(rc, np.where(R <= 1e-13, 0, np.abs(G0[:, None]-G0[None])/np.where(zero, 1, R)).max()/(Abar+1))      # control: without c_J
        z0 = pD[kp] == 0; kk = kp[z0]; same = (pw[kk][:, None] == pw[kk][None]) & (kset[kk][:, None] == kset[kk][None]) & (pm[kk][:, None] != pm[kk][None])
        if same.any():
            dt = np.abs(T[pm[kk]][:, None]-T[pm[kk]][None]); dv = np.abs(val[kk][:, None]-val[kk][None]); r3 = max(r3, ((dv[same]/dt[same]-etaS)/th0).max()/(Abar+1))
    return dict(seed=seed, points=n, admissible=len(A), Astar=int(Astar.sum()), exc_pairs=int(sum(v.sum() for v in N.values())), kept=tot_k, kept_with_label=kept2,
                pairs_two_labels=twolab, S2=round(float(r2), 3), control=round(float(rc), 1), S3=round(float(r3), 3))


if __name__ == '__main__':
    a, b = int(sys.argv[1]), int(sys.argv[2]); m2 = m3 = 0
    for s in range(a, b):
        r = main(s, q=int(sys.argv[3]) if len(sys.argv) > 3 else 3); m2 = max(m2, r['S2']); m3 = max(m3, r['S3']); print(r, flush=True)
    print('RESULT largest |f_J+W^ - ...|/((Abar+1)R):', m2, ' largest slope of W^ in (S3), in units (Abar+1)theta_0:', m3)
