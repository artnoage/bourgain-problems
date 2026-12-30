"""Numerical look at the strengthened (iv) proposed in the report:  S_j = sum_{supp l not in {1..j-1}} |q_{j,l} - I_j^{1/2} delta_{l,-e_j}| <= C |mu|^{1/15} I_j^{1/2}.
Truncated systems with 3 modes; I_j = the action computed from the torus.  For comparison: the part with supp l in {1..j-1} (forced response), which is NOT small relative to I_j^{1/2}."""
import numpy as np, warnings
warnings.filterwarnings('ignore')
exec(open('check_torus.py').read().split("for N, I, mu, n in [")[0])
for tau in (0.1, 0.9):
    for I in ([1.0, 1e-3, 1e-6], [1.0, 1e-4, 1e-12]):
        for mu in (1e-3, 1e-4, 1e-5):
            lam, om, a, Yh, act, qh, L, err, ej, mj, T = torus(3, I, mu, 14, tau=tau)
            if not (np.isfinite(err) and err < 1e-12):
                print(f"tau={tau} I={I} mu={mu:.0e}: iteration not converged ({err:.1e})"); continue
            out = []
            for j in range(3):
                Ij = act[j][0]; out_of = np.zeros(qh[j].shape, bool)
                for i in range(j, 3): out_of |= L[i] != 0
                d = np.abs(qh[j]); ph = qh[j][mj[j]]
                S = d[out_of].sum()-abs(ph)+abs(ph-np.sqrt(Ij)); F = d[~out_of].sum()
                out.append(f"{S/np.sqrt(Ij):.1e} (forced {F/np.sqrt(Ij):.1e})")
            print(f"tau={tau} I={I} mu={mu:.0e}: S_j/I_j^(1/2) for j=1,2,3: " + ", ".join(out))
