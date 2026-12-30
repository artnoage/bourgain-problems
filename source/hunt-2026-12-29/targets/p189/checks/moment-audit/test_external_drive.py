"""Sanity check for Section 4 of AUDIT.md (an observation, not a proof).
Linear equation i a' = (H + Phi(t)) a in the eigenbasis of a random box H, Phi real, external.
(1) The first-order current J_1 = -i sum [U_0, Phi]_{im} conj(a_i) a_m has a real antisymmetric matrix, so the
    antisymmetry is NOT lost for an external potential.
(2) If Phi(t) = delta cos((E_1-E_2) t) at one site, the resonance moves the norm from mode 1 to mode 2 in a time ~ 1/delta,
    while a static Phi of the same size does not.
"""
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(5)
n = 9
V = rng.uniform(-6, 6, n)
H = np.diag(V) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
E, phi = np.linalg.eigh(H)

b, x = 4, 5
A0 = np.outer(phi[b], phi[x]) - np.outer(phi[x], phi[b])          # J_0 = -i sum A0_{il} conj(a_i) a_l
assert np.allclose(A0, -A0.T)
gap = E[None, :] - E[:, None]                                     # f for conj(a_i) a_l is E_l - E_i
with np.errstate(divide="ignore", invalid="ignore"):
    U0 = np.where(gap != 0, -A0 / gap, 0.0)                       # U_0 = -i J_0 / f, real symmetric
assert np.allclose(U0, U0.T)
Phi = phi.T @ np.diag(rng.normal(size=n)) @ phi                   # arbitrary real external potential
C = U0 @ Phi - Phi @ U0
print("antisymmetry error of [U_0, Phi]: %.1e (size %.2f)" % (abs(C + C.T).max(), abs(C).max()))

# (2) choose the pair of modes and the site with the largest coupling
best = max(((abs(phi[y, i] * phi[y, l]), y, i, l) for y in range(n) for i in range(n) for l in range(i)))
cpl, y, i, l = best
for delta in (0.1, 0.05, 0.025):
    out = []
    for w in (E[i] - E[l], 0.0):
        P = np.outer(phi[y], phi[y])
        f = lambda t, a: -1j * (E * a + delta * np.cos(w * t) * (P @ a))
        T = 2 * np.pi / (delta * cpl)
        a0 = np.zeros(n, complex); a0[i] = 1
        s = solve_ivp(f, (0, T), a0, rtol=1e-9, atol=1e-11, max_step=0.05)
        out.append((abs(s.y[l]) ** 2).max())
    print("delta=%.3f: largest norm moved to the other mode within time %.0f: resonant %.3f, static %.4f" % (delta, T, *out))
