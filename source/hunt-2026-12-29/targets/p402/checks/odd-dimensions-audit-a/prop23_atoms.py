import sys; sys.path.insert(0, '.')
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from prop23_group import build, dimension
rng = np.random.default_rng(1)
def atoms(C, R2, tau, delta, name, na=5, nap=300):
    P, Q, L, F, E = build(C, R2, tau); n = len(L); big=[]; same=[]
    for a in rng.integers(0, n, na):
        for a1 in rng.integers(0, n, nap // na):
            ok = (F != E[a]) & (E != F[a1])
            with np.errstate(divide='ignore'):
                z = L / tau / ((P - Q[a]) ** 2).sum(1) / ((P[a1] - Q) ** 2).sum(1)
            w = np.where(ok, z ** delta, 0.0); w = w / w.sum(); z = z / np.median(z[ok])
            big.append(w.max())
            zz = np.round(z[ok], 9); u, inv = np.unique(zz, return_inverse=True); same.append(np.bincount(inv, w[ok]).max())
    print(name, "n =", n, "tau^(1/4) =", round(tau**.25, 3), "median largest atom", np.median(big), " median largest mass of one value of zeta", np.median(same))
th = 2 * np.pi * np.arange(8) / 8
atoms(np.stack([np.cos(th), np.sin(th)], 1), 0.35**2, 1e-4, 0.906, "d=2, 8 balls")
x = np.arange(6) * 1.0
atoms(np.stack([x, 0 * x], 1), 0.42**2, 1e-4, 0.662, "Fuchsian")
g = np.arange(3) - 1.0
C3 = np.array([[x, y, z] for x in g for y in g for z in g])
atoms(C3, 0.45**2, 0.002, 1.334, "d=3, 27 balls", na=3, nap=60)
