"""Audit 2 of Part 10B: an attempt to break Theorem 19 in finite dimension (plausibility test, no proof).

z_n' = -i omega_n(I) z_n + eps X_n(z), n = 1..4, X_n = -i dF/d conj z_n, F = sum_j c_j Re(e^{i a_j} z^{k_j}) with
z^{k} = prod z_n^{k_n} (conj z_n^{|k_n|} for k_n < 0).
Case A (concave): omega = lambda + Omega(I), Omega_n = -2 sum_l min(n,l) I_l  (as for Benjamin-Ono).
Case B (indefinite): Omega_n = 2 s_n I_n, s = (1,-1,1,-1): (H2) is violated, k = (1,1,0,0) has <D Omega k, k> = 0.
Case C (concave as in A, not Hamiltonian): the field X of case A with X_1, X_2 multiplied by i; (55.1) is violated.
Initial values: random actions, moved to exact double resonances k_1.omega = k_2.omega = 0 for half of the data.
Strang splitting with the exact flow for eps = 0 and RK4 for the perturbation.
Quantity: max over initial values and 0 <= t <= T0/eps of sum n |I_n(t) - I_n(0)|."""
import numpy as np, sys
rng = np.random.default_rng(11)
N = 4
n = np.arange(1, N+1)
KS = np.array([[1,-1,0,0],[0,1,-1,0],[1,1,-1,0],[1,0,1,-1],[2,-1,0,0],[1,1,0,0],[0,0,1,-1]])
CS = np.array([1.0,0.8,0.7,0.6,0.5,0.9,0.7]); AS = rng.uniform(0, 2*np.pi, len(KS))
MIN = np.minimum.outer(n, n).astype(float)
S = np.array([1.,-1.,1.,-1.])
def setup(case):
    if case in ("A", "C"):
        M = -2*MIN
    else:
        M = np.diag(2*S)
    return M
def X(z, case):
    out = np.zeros_like(z)
    for k, c, a in zip(KS, CS, AS):
        # F_j = c/2 (e^{ia} m + conj); m = prod z^{k+} conj z^{k-}
        pos = [z[:, i]**k[i] if k[i] > 0 else (np.conj(z[:, i])**(-k[i]) if k[i] < 0 else None) for i in range(N)]
        for i in range(N):
            if k[i] == 0: continue
            rest = np.ones(len(z), complex)
            for l in range(N):
                if l != i and pos[l] is not None: rest = rest*pos[l]
            if k[i] < 0:
                d = c/2*np.exp(1j*a)*rest*(-k[i])*np.conj(z[:, i])**(-k[i]-1)
            else:
                d = c/2*np.exp(-1j*a)*np.conj(rest)*k[i]*np.conj(z[:, i])**(k[i]-1)
            out[:, i] += -1j*d
    if case == "C":
        # the same field multiplied by i in the first two coordinates: |X| is the same, but it is no longer Hamiltonian
        out[:, :2] *= 1j
    return out
def rk4(z, h, case):
    a = X(z, case); b = X(z+h/2*a, case); c = X(z+h/2*b, case); d = X(z+h*c, case)
    return z + h/6*(a+2*b+2*c+d)
def initial(num, lam, M):
    I = rng.uniform(0.2, 1.5, (num, N))
    for j in range(num):
        r = j % 4
        if r == 0: continue
        ks = KS[rng.choice(len(KS), size=min(r, 2), replace=False)].astype(float)
        for _ in range(3):  # projection to k.omega(I) = 0 along k (small corrections), only if the result is positive
            w = lam + M @ I[j]
            A = ks @ M @ ks.T
            if abs(np.linalg.det(A)) < 1e-9: break
            I2 = I[j] - ks.T @ np.linalg.solve(A, ks @ w)
            if I2.min() > 0.05 and I2.max() < 4: I[j] = I2
            else: break
    if abs(M[0, 0] + M[1, 1]) < 1e-12:      # case B: exact resonance I_1 = I_2 for a quarter of the data
        I[1::4, 1] = I[1::4, 0]
    return np.sqrt(I)*np.exp(2j*np.pi*rng.uniform(size=(num, N)))
T0 = 6.0
num = 240
for case in ("A", "B", "C"):
    M = setup(case)
    lam = {"A": np.array([1.0, 4.3, 8.1, 13.2]), "C": np.array([1.0, 4.3, 8.1, 13.2]), "B": np.array([0.0, 0.0, 0.7, 1.9])}[case]
    z0 = initial(num, lam, M)
    for eps in (0.1, 0.05, 0.025, 0.0125, 0.00625):
        z = z0.copy(); I0 = np.abs(z0)**2
        h = 0.05; steps = int(T0/eps/h); best = np.zeros(num); alive = np.ones(num, bool)
        for s in range(steps):
            I = np.abs(z)**2
            z = z*np.exp(-0.5j*h*(lam + I @ M.T))
            z = rk4(z, h*eps, case)
            I = np.abs(z)**2
            z = z*np.exp(-0.5j*h*(lam + I @ M.T))
            d = (np.abs(I - I0) @ n)
            alive &= (I.max(axis=1) < 25)      # leaves the compact set
            z[~alive] = z0[~alive]
            best = np.where(alive, np.maximum(best, d), best)
        print("case %s eps = %.5f  max %.4f  median %.4f   left the set: %d" % (case, eps, best[alive].max() if alive.any() else np.nan, np.median(best[alive]) if alive.any() else np.nan, (~alive).sum()), flush=True)
