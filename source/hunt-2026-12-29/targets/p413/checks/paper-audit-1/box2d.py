"""Finite boxes for the two-particle operator (v=cos(2 pi x), f=u*delta_0).  Illustration only, not a proof.

H = Delta + lam*(v(th1+n1 w)+v(th2+n2 w)) + u*1_{n1=n2} on [-L,L]^2, Dirichlet.
For every eigenvector we take the centre of mass q and the largest distance (sup norm) from q at which |psi| >= 1e-3 ("width").
Reported: the maximal and the 99.9% width among eigenvectors with centre in the inner box [-L/2,L/2]^2, separately for the energies near 0,
near u, and elsewhere; plus the smallest decay rate fitted from the tails.
"""
import sys
import numpy as np
import scipy.linalg as sl

OMEGA = (np.sqrt(5) - 1) / 2


def run(L, lam, u, th1, phi, label):
    s = np.arange(-L, L + 1)
    n = len(s)
    v1 = lam * np.cos(2 * np.pi * (th1 + s * OMEGA))
    v2 = lam * np.cos(2 * np.pi * (th1 + phi + s * OMEGA))
    T = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    H = np.kron(np.diag(v1) + T, np.eye(n)) + np.kron(np.eye(n), np.diag(v2) + T)
    d = np.arange(n) * n + np.arange(n)
    H[d, d] += u
    w, V = sl.eigh(H, overwrite_a=True, check_finite=False, driver="evd")
    P = V ** 2
    n1 = np.repeat(s, n)
    n2 = np.tile(s, n)
    q1, q2 = n1 @ P, n2 @ P
    big = np.abs(V) >= 1e-3
    width = np.empty(len(w))
    ipr = 1 / (P ** 2).sum(axis=0)
    rate = np.empty(len(w))
    for i in range(len(w)):
        # distance from the maximum of |psi|
        m = np.argmax(P[:, i])
        dist = np.maximum(np.abs(n1 - n1[m]), np.abs(n2 - n2[m]))
        width[i] = dist[big[:, i]].max()
        a = np.abs(V[:, i])
        # smallest rate over d in [8, ...]: -log max_{dist=d}|psi| / d, evaluated at the largest d before 1e-13
        prof = np.zeros(2 * L + 1)
        np.maximum.at(prof, dist, a)
        ds = np.arange(2 * L + 1)
        ok = (ds >= 6) & (prof > 1e-13)
        rate[i] = np.min(-np.log(prof[ok]) / ds[ok]) if ok.any() else np.inf
    inner = (np.abs(q1) <= L / 2) & (np.abs(q2) <= L / 2)
    out = []
    for name, sel in [("|E|<0.5", np.abs(w) < 0.5), ("|E-u|<0.5", np.abs(w - u) < 0.5), ("all", np.ones(len(w), bool))]:
        k = inner & sel
        if k.any():
            out.append(f"{name}: {k.sum():5d} states, max width {int(width[k].max()):3d}, 99% {np.quantile(width[k], .99):5.1f}, max 1/IPR {ipr[k].max():6.1f}, min rate {rate[k].min():5.2f}")
        else:
            out.append(f"{name}: none")
    print(f"[{label}] L={L} lam={lam} u={u} th1={th1:.4f} phi={phi:.6f}")
    for o in out:
        print("    " + o)
    sys.stdout.flush()


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    L = 24
    lam = 6.0
    # typical phases, no interaction / interaction inside the spectrum / strong interaction
    for u in [0.0, 3.0, 6.0, 12.0]:
        for k in range(2):
            run(L, lam, u, rng.uniform(), 0.1234, "typical")
    # equal phases
    for u in [0.0, 3.0, 6.0]:
        run(L, lam, u, rng.uniform(), 0.0, "phi=0")
    # exact type I crossing: th1+th2+N w = 1/2 -> the potential vanishes on n1+n2=N (only the kinetic energy acts there)
    for u in [0.0, 3.0]:
        run(L, lam, u, (0.5 - 0.1234) / 2, 0.1234, "crossing phase N=0")
        run(L, lam, u, (0.5 - 0.1234 + 1e-3) / 2, 0.1234, "crossing phase, off by 1e-3")
    # phi close to 1/2: type II
    for phi in [0.45, 0.49, 0.499, 0.5]:
        for u in [3.0, 100.0]:
            run(L, lam, u, rng.uniform(), phi, "phi near 1/2")
