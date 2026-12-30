"""As toy_theta.py, but on a full grid 32 x 32 of phases: smallest gap over all grid points with Theta >= 0.1, and how it grows with Theta."""
import numpy as np
from multiprocessing import Pool
from toy import params
from toy_excess import solve_half

R = 0.5
n = 32
PH = -np.pi + 2 * np.pi * (np.arange(n) + 1) / n     # contains 0 and pi


def job(a):
    kap, the, sign, i = a
    par = params(kap=kap)
    e = np.array([np.cos(the), np.sin(the)])
    X0 = np.array([np.pi / 2, np.pi / 2]) / kap
    return [solve_half((0, *(X0 + np.array([PH[i], ph2]) / (2 * kap))), e, par, R, sign, T=60.0)[0] for ph2 in PH]


if __name__ == "__main__":
    mu, eps0 = params()[0], params()[1]
    Th = 2 - np.cos(PH)[:, None] - np.cos(PH)[None, :]
    i0 = int(np.argmin(np.abs(PH)))
    with Pool() as p:
        for kap in (0.5, 0.2, 0.05):
            for the in (0.7, 3.9):
                for sign in (1, -1):
                    S = np.array(p.map(job, [(kap, the, sign, i) for i in range(n)], chunksize=1))
                    gap = (S - S[i0, i0]) / (eps0 * np.sqrt(mu))
                    rows = [f"Theta>={t}: {gap[Th >= t - 1e-12].min():+.4f}" for t in (0.1, 0.3, 1.0, 2.0)]
                    print(f"kappa={kap} angle of e {the} S^{'+' if sign > 0 else '-'}: smallest gap for " + ", ".join(rows) + f"; largest {gap.max():.3f}; "
                          f"smallest gap/Theta over all points but the centre: {(gap[Th > 1e-9] / Th[Th > 1e-9]).min():+.3f}", flush=True)
