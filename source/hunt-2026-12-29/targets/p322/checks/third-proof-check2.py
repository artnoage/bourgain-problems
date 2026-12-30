"""Monte Carlo sanity check (NOT part of the proof) of
   N(E2)-N(E1) = P( tau^+ in (T-eta, T] ),  T ~ nu_{E2} (t-coordinate), 1/tau^+ ~ nu_{E1}, independent
and of l-statistics."""
import numpy as np
rng = np.random.default_rng(5)

def sample_nu(E, lam, M, burn=600):
    t = rng.standard_cauchy(M)
    for _ in range(burn):
        v = rng.choice([-1.0, 1.0], size=M)
        t = E - lam*v - 1.0/t
    return t

def ids_diff(E1, E2, lam, n, reps):
    # eigenvalue counting by Sturm: number of negative t_j's in t_{j} = E - lam v - 1/t_{j-1}, t_0 = inf.
    # number of eigenvalues of H_[1,n] greater than E equals number of j with t_j<0
    tot = np.zeros(2)
    V = rng.choice([-1.0, 1.0], size=(reps, n))
    for i, E in enumerate((E1, E2)):
        t = np.full(reps, np.inf); c = np.zeros(reps)
        for j in range(n):
            t = E - lam*V[:, j] - 1.0/t
            c += (t < 0)
        tot[i] = c.mean()/n
    return tot[0]-tot[1], (reps*n)

for (E1, eta, lam) in ((0.3, 0.02, 0.3), (1.7, 0.05, 0.4), (2.1, 0.05, 0.3), (-0.9, 0.01, 0.15)):
    E2 = E1+eta
    M = 4_000_000
    T = sample_nu(E2, lam, M); tp = 1.0/sample_nu(E1, lam, M)
    p = np.mean((tp > T-eta) & (tp <= T))
    d, _ = ids_diff(E1, E2, lam, 20000, 400)
    print(f"E1={E1} eta={eta} lam={lam}:  P={p:.6f} +- {np.sqrt(p/M):.6f}   N(E2)-N(E1)={d:.6f}")
