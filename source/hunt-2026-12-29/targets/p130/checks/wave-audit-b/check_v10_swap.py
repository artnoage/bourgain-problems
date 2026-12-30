"""Is the observation of check_v10_lemma71.py (exchange of theta_1 and theta_2 has the property with the OLD index set l_j != 0) above rounding level?
Prints the largest |q_{1,l}| with l_2 != 0 and the largest |q_{2,l}| with l_1 != 0.  After the exchange these are the coefficients of
q^_1 with l'_1 != 0 and of q^_2 with l'_2 != 0;  the exchanged basis has the old property iff the first is at l = -e_2 and the second at l = -e_1."""
import warnings
import numpy as np
warnings.filterwarnings('ignore')
exec(open('check_torus.py').read().split("for N, I, mu, n in [")[0])

for tau, I, mu, n in [(0.9, [1.0, 1e-3, 1e-6], 1e-3, 12), (0.9, [1.0, 1e-3, 1e-6], 1e-3, 16), (0.1, [1.0, 1e-4, 1e-12], 1e-3, 12)]:
    lam, om, a, Yh, act, qh, L, err, ej, mj, T = torus(3, I, mu, n, tau=tau, iters=150)
    print(f"tau={tau} I={I} mu={mu} grid={n}: residual {err:.1e}")
    for j, other in ((0, 1), (1, 0)):
        d = np.where(L[other] != 0, np.abs(qh[j]), 0).ravel()
        o = np.argsort(-d)[:4]
        print(f"   |q_{j+1},l| with l_{other+1} != 0: " + ", ".join(f"l=({int(L[0].ravel()[k])},{int(L[1].ravel()[k])},{int(L[2].ravel()[k])}): {d[k]:.3e}" for k in o))
    # the new condition for the exchanged basis: j=1, complement of {0}: the largest coefficient of q_1 with l != 0 must be at -e_2
    d = np.abs(qh[0]).ravel().copy()
    d[(L[0].ravel() == 0) & (L[1].ravel() == 0) & (L[2].ravel() == 0)] = 0
    k = d.argmax()
    print(f"   new condition fails for the exchange at j=1: largest |q_1,l|, l != 0, is at l=({int(L[0].ravel()[k])},{int(L[1].ravel()[k])},{int(L[2].ravel()[k])}): {d[k]:.3e}")
