"""Direct test of the linearisations (5.8), (5.9), (5.11), of Lemma 5.1 and of the flat / non-flat statistics on concrete groups."""
import numpy as np
from sim import gens, delta_and_h, INV, deriv, apply
rng = np.random.default_rng(3)

def mul(a, b):   # (3.3), arrays (...,3) = (q,p,c)
    q = a[..., 0]-a[..., 2]/(b[..., 0]-a[..., 1]); p = b[..., 1]-b[..., 2]/(a[..., 1]-b[..., 0])
    k = a[..., 2]*b[..., 2]/(b[..., 0]-a[..., 1])**2
    return np.stack([q, p, k], -1)

def letters(g, tau, A0=3.0):
    m = len(g); G0 = g.copy(); first = np.arange(m); last = np.arange(m); out = []
    while len(G0):
        a = np.abs(G0[:, 2]); ok = (a >= tau/A0) & (a <= A0*tau)
        out.append(np.concatenate([G0[ok], first[ok, None], last[ok, None]], 1))
        go = a >= tau/A0
        G0, first, last = G0[go], first[go], last[go]
        nG, nf, nl = [], [], []
        for j in range(m):
            ok = last != INV(j)
            nG.append(mul(G0[ok], g[j][None])); nf.append(first[ok]); nl.append(np.full(ok.sum(), j))
        G0 = np.concatenate(nG); first = np.concatenate(nf); last = np.concatenate(nl)
    o = np.concatenate(out)
    return o[:, :3], o[:, 3].real.astype(int), o[:, 4].real.astype(int)

for kind, e in ([("fuchs", 0), ("turn", 0), ("turn2", 0), ("near", 0.03)] if __name__ == "__main__" else []):
    g = gens(kind, eps=e); s, m1, W, Zp, mu = delta_and_h(g, 5)
    print("==", kind, "delta", round(s, 4))
    for tau in [1e-2, 1e-3, 1e-4]:
        S, fi, la = letters(g, tau)
        n = len(S)
        # x_g : a limit point near q_g : g(limit point in a disc not hit)
        base = np.array([Zp[(W[:, 0] == j)][0] for j in range(6)])
        jj = np.array([(l+2) % 6 for l in la])           # letter different from inv(last)
        xg = S[:, 0]-S[:, 2]/(base[jj]-S[:, 1])
        c0 = 1/8/9
        def adm(i, j): return np.abs(xg[j]-S[i, 1]) >= 2*c0
        # random admissible words of length L
        L = 8; T = 4000
        w = rng.integers(0, n, (T, L)); ok = np.ones(T, bool)
        for k in range(L-1): ok &= adm(w[:, k], w[:, k+1])
        w = w[ok]; T = len(w)
        z = Zp[rng.integers(0, len(Zp), T)]; zt = Zp[rng.integers(0, len(Zp), T)]
        good = (np.abs(z-S[w[:, -1], 1]) >= 4*c0) & (np.abs(zt-S[w[:, -1], 1]) >= 4*c0) & (np.abs(z-zt) > 1e-6)
        w, z, zt = w[good], z[good], zt[good]
        P = S[w[:, 0]]
        for k in range(1, L): P = mul(P, S[w[:, k]])
        dy = P[:, 2]*(z-zt)/((z-P[:, 1])*(zt-P[:, 1]))
        # product formula with free middle letters at positions 1 and 4 (blocks (0,1,2),(3,4,5)), other letters single
        def zeta(c, b, d):
            cb = mul(S[c], S[b]); return cb[..., 2]/(xg[d]-cb[..., 1])**2
        pr = zeta(w[:, 0], w[:, 1], w[:, 2])
        pr = pr*S[w[:, 2], 2]/(xg[w[:, 3]]-S[w[:, 2], 1])**2
        pr = pr*zeta(w[:, 3], w[:, 4], w[:, 5])
        pr = pr*S[w[:, 5], 2]/(xg[w[:, 6]]-S[w[:, 5], 1])**2
        pr = pr*S[w[:, 6], 2]/(xg[w[:, 7]]-S[w[:, 6], 1])**2
        gl = S[w[:, 7]]
        pr = pr*gl[:, 2]*(z-zt)/((z-gl[:, 1])*(zt-gl[:, 1]))
        err = np.abs(dy/pr-1)
        # Lemma 5.1 (l=1): average of A_sigma over d, for a few c; statistic of flatness
        out = []
        for c in rng.integers(0, n, 3):
            bs = np.where(adm(c, np.arange(n)))[0]; bs = bs if len(bs) < 700 else rng.choice(bs, 700, replace=False)
            ds = rng.integers(0, n, 60); acc = {sg: [] for sg in (1e-1, 1e-2, 1e-3)}; fl = []
            for d in ds:
                b2 = bs[np.abs(xg[d]-S[bs, 1]) >= 2*c0]
                if len(b2) < 5: continue
                zt_ = zeta(np.full(len(b2), c), b2, np.full(len(b2), d))/tau**2
                D = np.abs(zt_[:, None]-zt_[None])
                for sg in acc: acc[sg].append((D <= sg).mean())
                a = np.angle(zt_) % (2*np.pi); ar = np.floor(a/tau**0.97).astype(int)
                u, ct = np.unique(ar, return_counts=True); fl.append(ct[ct >= len(b2)*tau**0.1].sum()/len(b2))
            out.append(([round(float(np.mean(v)), 4) for v in acc.values()], round(float(np.mean(fl)), 3)))
        print(f" tau={tau:.0e} #S={n} tau^d#S={n*tau**s:.2f} words={len(w)} max|ratio-1|/tau={err.max()/tau:.2f} median/tau={np.median(err)/tau:.2f}")
        print("    avg A_sigma at 1e-1,1e-2,1e-3 and share of letters in arcs with share>=tau^0.1:", out, " sigma^(d/2):", [round(x**(s/2), 3) for x in (1e-1, 1e-2, 1e-3)])
