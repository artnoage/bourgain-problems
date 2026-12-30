"""Is the exponent 1/2 in Lemma 4(b) attained?  Look for beta with a double zero of f (d=1, eps=0.05 and eps=0) and measure the sublevel sets.
Also check the statement of the second derivation: {|f|<=eta} is contained in two arcs of length C rho^-3 eta^(1/2)."""
import numpy as np
from test_lemma4_core import LamF, F, rho_of
from scipy.optimize import brentq, fsolve
rng = np.random.default_rng(7)

def find_double(L, l, tries=400):
    for _ in range(tries):
        b = rng.random(4)[:len(l)]; phi = rng.random()
        def g(v):
            bb = b.copy(); bb[-1] = v[1]
            f, f1, _ = F(L, l, bb, np.array([v[0]]))
            return [f[0], f1[0]]
        try:
            v, info, ier, _ = fsolve(g, [phi, b[-1]], full_output=True, xtol=1e-14)
        except Exception:
            continue
        if ier == 1:
            bb = b.copy(); bb[-1] = v[1] % 1
            r = rho_of(bb)
            f, f1, f2 = F(L, l, bb, np.array([v[0]]))
            if r > 0.03 and abs(f[0]) < 1e-10 and abs(f1[0]) < 1e-8 and abs(f2[0]) > 1e-3:
                return bb, v[0] % 1, r, f2[0]
    return None

for eps in (0.0, 0.05):
    L = LamF(1, eps)
    for l in [(1, 1, -1, -1), (2, -1, -1), (1, -1)]:
        r = find_double(L, l)
        if r is None:
            print(f"eps={eps} l={l}: no double zero found"); continue
        b, p0, rho, f2 = r
        out = []
        for eta in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
            # measure near p0 by a fine local grid, elsewhere by a coarse one
            g = p0 + np.linspace(-0.3, 0.3, 1_200_001)
            f, _, _ = F(L, l, b, g)
            out.append(np.mean(np.abs(f) <= eta) * 0.6)
        print(f"eps={eps} l={l}: beta={np.round(b,5)}, rho={rho:.3f}, double zero at {p0:.6f}, f''={f2:.3g}; local measure/eta^(1/2) for eta=1e-2..1e-6: "
              + " ".join(f"{m/e**0.5:.3g}" for m, e in zip(out, (1e-2, 1e-3, 1e-4, 1e-5, 1e-6))))
