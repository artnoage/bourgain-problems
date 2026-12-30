"""One-particle statistics at lambda = 20 (evidence only) for (Delta), (S), Prop. 19.3.
h_Lambda(x), Lambda = [-60,60]; eigenfunctions with centre |a| <= 40; x random in [0,1].
 - localization: max over i, |n-a_i|>=3 of |psi_i(n)| e^{+|n-a_i|}  (19.1 claims decay e^{-|n-a|} up to l(|a|));
 - fraction of x for which the smallest slope / the smallest gap (centres |a|<=K) is below delta: should go to 0 like a power of delta.
"""
import numpy as np
from pairs_core import ham, v, A, tp, om, lam  # noqa

rng = np.random.default_rng(3)


def dv(kind, x):
    k = 3 if kind == 1 else 2
    return tp*(np.cos(tp*x)+0.5*k*np.cos(k*tp*x))/A[kind]


for kind in (1, 2):
    X = rng.random(1500)
    n = np.arange(-60, 61)
    loc, smin, gmin = [], {5: [], 20: [], 40: []}, {5: [], 20: [], 40: []}
    for x in X:
        E, V = np.linalg.eigh(ham(kind, x, -60, 60)[0])
        a = n[np.argmax(np.abs(V), axis=0)]
        s = (V**2*dv(kind, x+n*om)[:, None]).sum(0)
        D = np.abs(n[:, None]-a[None, :])
        ok = np.abs(a) <= 40
        W = np.where((D >= 3) & (np.abs(V) > 1e-13), np.log(np.abs(V)+1e-300)+D, -np.inf)
        loc.append(W[:, ok].max())
        for K in smin:
            m = np.abs(a) <= K
            smin[K].append(np.abs(s[m]).min())
            e = np.sort(E[m])
            gmin[K].append(np.diff(e).min())
    print(f"v{kind}: log of the largest l_i needed in |psi_i(n)| <= l_i e^(-|n-a_i|):  median {np.median(loc):.2f}, 99% {np.quantile(loc, .99):.2f}, max {np.max(loc):.2f}")
    for K in smin:
        s, g = np.array(smin[K]), np.array(gmin[K])
        print(f"   centres |a|<={K:2d}: P(min slope<d), d=1,1e-1,1e-2,1e-3: ", "  ".join(f"{np.mean(s < d):.4f}" for d in (1, .1, .01, .001)),
              "   P(min gap<d), d=1e-2,1e-3,1e-4,1e-5,1e-6: ", "  ".join(f"{np.mean(g < d):.4f}" for d in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6)))
