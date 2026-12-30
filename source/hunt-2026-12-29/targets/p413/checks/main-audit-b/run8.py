"""phi = 1/2 + k omega, D = {n1-n2=k}, psi(n)=(-1)^{n2} on D: check G(T) = sum_{l in D} psi(l) (e^{-iT(H-u)} delta_n)(l) = psi(n)
(conservation law behind: bounded moments of order q>1  =>  u=f(k) is an eigenvalue), and the orthogonality used for the
countability of the exceptional u:  (u-u') <chi_u, P_{D^c} chi_u'> = 0 for (H^{(u)}-u)chi_u = 0.   Normalised operator, box."""
import numpy as np
from run5box import box
from numpy.linalg import eigh
OM = (np.sqrt(5) - 1) / 2
L = 12
for k, lam, u in [(0, 20, 3.0), (0, 20, 60.0), (1, 10, 8.0)]:
    phi = 0.5 + k * OM
    f = {k: u}
    H, n1, n2 = box(lam, 0.1234, phi, f, L)
    D = (n1 - n2 == k)
    psi = np.where(D, (-1.0)**n2, 0.0)
    i0 = np.where((n1 == k) & (n2 == 0))[0][0]
    e, U = eigh(H)
    vals = []
    for T in (0.0, 1.0, 10.0, 100.0, 1000.0):
        g = U @ (np.exp(-1j * T * (e - u / lam)) * U[i0])
        far = np.abs(n1) + np.abs(n2) >= 2 * L - 3
        vals.append((T, abs(psi @ g - psi[i0]), np.abs(g[far]).max(), np.sqrt((np.abs(g)**2 * np.maximum(abs(n1), abs(n2))**2).sum())))
    print(f'k={k} lam={lam} u={u}: max|(H-u)psi| inside = {np.abs((H@psi-u/lam*psi)[(np.abs(n1)<L)&(np.abs(n2)<L)]).max():.1e};',
          '; '.join(f'T={T:g}: |G-G0|={d:.1e}, tail {t:.1e}, rms |l| {r:.2f}' for T, d, t, r in vals))
