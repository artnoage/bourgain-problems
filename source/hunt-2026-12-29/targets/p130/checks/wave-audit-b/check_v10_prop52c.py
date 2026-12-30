"""Version 10, list items 6-9: numerical look at the new form of Prop. 5.2(c) for truncated systems with 4 modes.
 S_j = |q_{j,-e_j} - I_j^{1/2}| + sum_{l != -e_j, supp l not in {1..j-1}} |q_{j,l}|,  divided by I_j^{1/2}   (I_j = action integral of the computed torus)
 old_j = the same with l_j != 0 (the old seminorm);  forced_j = sum_{supp l in {1..j-1}} |q_{j,l}| / I_j^{1/2}  (NOT claimed to be small).
Evidence only: 4 modes, floating point, plain Lindstedt iteration; runs which do not converge are reported as such."""
import warnings
import numpy as np
warnings.filterwarnings('ignore')
exec(open('check_torus.py').read().split("for N, I, mu, n in [")[0])

for tau in (0.1, 0.9):
    for I in ([1.0, 1e-2, 1e-4, 1e-6], [1.0, 1e-3, 1e-6, 1e-12], [1.0, 2.0**-20, 3.0**-20, 4.0**-20]):
        for mu in (1e-3, 1e-4, 1e-5):
            lam, om, a, Yh, act, qh, L, err, ej, mj, T = torus(4, I, mu, 12, tau=tau, iters=120)
            tag = f"tau={tau} I=({', '.join(f'{x:.0e}' for x in I)}) mu={mu:.0e}"
            if not (np.isfinite(err) and err < 1e-12):
                print(f"{tag}: iteration not converged ({err:.1e})")
                continue
            new, old, forced = [], [], []
            for j in range(4):
                Ij = act[j][0]
                comp = np.zeros(qh[j].shape, bool)
                for i in range(j, 4):
                    comp |= L[i] != 0
                d = np.abs(qh[j])
                ph = qh[j][mj[j]]
                corr = abs(ph - np.sqrt(Ij)) - abs(ph)
                new.append((d[comp].sum() + corr)/np.sqrt(Ij))
                old.append((d[L[j] != 0].sum() + corr)/np.sqrt(Ij))
                forced.append(d[~comp].sum()/np.sqrt(Ij))
            print(f"{tag}: new " + " ".join(f"{x:.1e}" for x in new) + " | old " + " ".join(f"{x:.1e}" for x in old) + " | forced " + " ".join(f"{x:.1e}" for x in forced))
