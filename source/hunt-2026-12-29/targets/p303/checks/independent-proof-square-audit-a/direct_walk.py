"""R(C) directly from the walk on Z^2 (first-return amplitudes a_n, monitored walk) versus formula (0.3)."""
import numpy as np, time, sys
from qw import haar
rng = np.random.default_rng(1)
C0 = haar(rng); C0 = haar(rng)
from walls import herm
from scipy.linalg import expm
A = herm(rng); A /= np.linalg.norm(A)
n = 16; h = 0.06
t = h * np.cos((n // 2 + 0.5) * np.pi / n)
C = C0 @ expm(1j * t * A)
Nmax = int(sys.argv[1])
L = Nmax // 2 + 2          # an excursion of length <= Nmax returning to 0 stays within distance Nmax/2
S = 2 * L + 1
psi = np.zeros((S, S, 4, 4), complex)          # x, y, chirality, initial vector
psi[L, L] = np.eye(4)
R = np.zeros((4, 4), complex)
t0 = time.time()
part = {}
for m in range(1, Nmax + 1):
    r = min(m, L)
    psi = np.einsum('ij,xyjk->xyik', C, psi, optimize=True)      # 1 x C
    q = np.zeros_like(psi)
    q[1:, :, 0] = psi[:-1, :, 0]; q[:-1, :, 1] = psi[1:, :, 1]
    q[:, 1:, 2] = psi[:, :-1, 2]; q[:, :-1, 3] = psi[:, 1:, 3]
    a = q[L, L].copy()
    R += a.conj().T @ a
    q[L, L] = 0
    psi = q
    if m in (100, 200, 400, 600, 800):
        part[m] = np.linalg.eigvalsh(R); print(m, part[m], '%.0fs' % (time.time() - t0), flush=True)
np.save('R_direct.npy', R)
