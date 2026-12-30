"""Test 5 (double precision, consistency check only, NOT evidence for the theorems, whose s_0 and t* are far out of reach):
D = 2, p = 1, H = Delta + V on a box of 21 x 21 sites, V_x uniform on [0, W], large disorder.  Strang splitting with the exact
propagator of H and the exact phase of the nonlinear term.  Printed: maximum, participation number, norm outside |x| <= 3 and
second moment, in comparison with the right-hand sides of Theorems 2-4 read as qualitative statements (no growth).
"""
import numpy as np

rng = np.random.default_rng(42)
R = 10
sites = [(i, j) for i in range(-R, R + 1) for j in range(-R, R + 1)]
idx = {y: k for k, y in enumerate(sites)}
n = len(sites)
A = np.zeros((n, n))
for (i, j), k in idx.items():
    for d in ((1, 0), (0, 1)):
        z = (i + d[0], j + d[1])
        if z in idx:
            A[k, idx[z]] = A[idx[z], k] = 1.0
rad = np.array([max(abs(i), abs(j)) for i, j in sites])


def run(W, lam, nu, tmax, dt=0.05):
    V = rng.uniform(0, W, n)
    E, P = np.linalg.eigh(A + np.diag(V))
    U = (P * np.exp(-1j * dt * E)) @ P.T
    u = np.zeros(n, complex)
    u[idx[(0, 0)]] = np.sqrt(nu)
    steps = int(tmax / dt)
    rec = []
    Mmin, Pmax, outmax, D2max = np.inf, 0, 0, 0
    u *= np.exp(-0.5j * dt * lam * np.abs(u) ** 2)
    for k in range(1, steps + 1):
        u = U @ u
        a2 = np.abs(u) ** 2
        if k % 20 == 0:
            M = a2.max()
            Mmin = min(Mmin, M)
            Pmax = max(Pmax, nu ** 2 / np.sum(a2 ** 2))
            outmax = max(outmax, a2[rad > 3].sum())
            D2max = max(D2max, np.sqrt((rad ** 2 * a2).sum()))
        u *= np.exp(-1j * dt * lam * a2)
        if k in (steps // 100, steps // 10, steps):
            rec.append((k * dt, Mmin / nu, Pmax, outmax / nu, D2max / np.sqrt(nu), abs(a2.sum() / nu - 1)))
    return rec


print("W  lam nu    t        min M/nu   max particip.  max norm(|x|>3)/nu   max D/sqrt(nu)  |norm error|")
# W = 150 satisfies the condition |eps|^alpha C_rho = 1/150 < 1/(32 D^2) = 1/128 of the note; W = 20 does not.
# dt < 2 pi / W avoids resonances of the time step with energy differences.
for W, dt, tm in ((150.0, 0.02, 3000.0), (20.0, 0.05, 5000.0)):
    for lam, nu in ((1.0, 0.1), (1.0, 1.0), (-1.0, 1.0), (1.0, 10.0)):
        for rep in range(2):
            for t, a, b, c, d, e in run(W, lam, nu, tm, dt):
                print(f"{W:4.0f} {lam:3.0f} {nu:5.1f} {t:8.0f}  {a:9.3f}  {b:9.3f}       {c:9.2e}          {d:9.3f}      {e:8.1e}")
