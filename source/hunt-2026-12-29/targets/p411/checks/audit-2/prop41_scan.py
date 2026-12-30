"""Interface check (not my part): how large can dN1{s : |N2(E-s)-beta-mu N1(s)|<=eps} be?  N from boxes of size n, golden mean."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from multiprocessing import Pool

om = (np.sqrt(5) - 1) / 2
n = 6000


def ev(lam, x=0.2137):
    d = 2 * lam * np.cos(2 * np.pi * (x + om * np.arange(n)))
    return eigh_tridiagonal(d, np.ones(n - 1), eigvals_only=True)


EV = {lam: ev(lam) for lam in (1.5, 2.0, 2.5)}


def best(a):
    l1, l2, E, eps = a
    s = EV[l1]
    N1 = (np.arange(n) + 0.5) / n
    t = EV[l2]
    N2 = np.searchsorted(t, E - s) / n
    # only s with E-s within eps of the spectrum is relevant; keep all (larger set)
    top = 0.0
    arg = None
    for mu in np.linspace(-1, 1, 401):
        z = np.sort(N2 - mu * N1)
        # window of length 2 eps with most points
        j = np.searchsorted(z, z + 2 * eps, side="right") - np.arange(n)
        k = j.max() / n
        if k > top:
            top = k
            arg = (mu, z[j.argmax()] + eps)
    # discard s for which E-s is in a long gap (dist(E-s, Sigma2)>1e-3): same with restriction
    dist = np.abs(t[np.clip(np.searchsorted(t, E - s), 0, n - 1)] - (E - s))
    dist = np.minimum(dist, np.abs(t[np.clip(np.searchsorted(t, E - s) - 1, 0, n - 1)] - (E - s)))
    ok = dist <= 2e-3
    top2 = 0.0
    for mu in np.linspace(-1, 1, 401):
        z = np.sort((N2 - mu * N1)[ok])
        if len(z) == 0:
            break
        j = np.searchsorted(z, z + 2 * eps, side="right") - np.arange(len(z))
        top2 = max(top2, j.max() / n)
    return l1, l2, E, eps, top, arg, top2


if __name__ == "__main__":
    jobs = [(l1, l2, E, eps) for (l1, l2) in ((2.0, 2.0), (1.5, 1.5), (2.0, 2.5), (1.5, 2.0))
            for E in (0.0, 0.02, 0.1, 0.5, 1.0, 2.0, 4.0) for eps in (1e-2, 3e-3, 1e-3)]
    with Pool(8) as p:
        res = p.map(best, jobs)
    print("lam1 lam2    E    eps    max_{mu,beta} dN1(...)  (mu,beta)   same with dist(E-s,Sigma2)<=2e-3")
    for r in res:
        print("%.1f  %.1f  %5.2f  %.3f   %.3f  (%.2f,%.3f)   %.3f" % (r[0], r[1], r[2], r[3], r[4], r[5][0], r[5][1], r[6]))
