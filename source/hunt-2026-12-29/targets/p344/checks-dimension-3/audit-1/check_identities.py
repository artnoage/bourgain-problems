"""Numerical checks of the exact identities used in Sections 2-5 of the object.

(2.2), the identity of Lemma 3.4 (enriched functions), (4.2), the identity in Lemma 4.3,
the map in Section 1, and Lemma 2.6 (a), (b), (c) on random special systems.
Floating point; these are sanity checks, not proofs.
"""
import numpy as np

rng = np.random.default_rng(1)


def report(name, val):
    print(f"{name:70s} {val:.3e}")


# --- (2.2) -------------------------------------------------------------
worst = 0
for _ in range(2000):
    B = rng.normal(size=(3, 3)); B = B + B.T
    gam = rng.normal(size=3); c = rng.normal(); Ci = rng.uniform(1e-4, 1); i = rng.integers(3)
    g = lambda z: B @ z + gam
    w = lambda z: z[i] / Ci + 2 * gam @ z + z @ B @ z + c
    z, zp = rng.normal(size=3), rng.normal(size=3)
    ei = np.eye(3)[i]
    lhs = (ei + Ci * (g(z) + g(zp))) @ (z - zp)
    worst = max(worst, abs(lhs - Ci * (w(z) - w(zp))), np.abs(g(z) - g(zp) - B @ (z - zp)).max())
report("(2.2) max error", worst)

# --- identity in the proof of Lemma 4.3 ---------------------------------
worst = 0
for _ in range(2000):
    B = rng.normal(size=(3, 3)); B = B + B.T
    gam = rng.normal(size=3); c = rng.normal(); Ci = rng.uniform(0.05, 1); i = rng.integers(3)
    R = rng.uniform(0.1, 1)
    g = lambda z: B @ z + gam
    w = lambda z: z[i] / Ci + 2 * gam @ z + z @ B @ z + c
    z, z0, gA = rng.normal(size=3), rng.normal(size=3), rng.normal(size=3)
    nA = np.eye(3)[i] + 2 * Ci * gA
    ze = (z - z0) / R
    lhs = nA @ (z - z0) / (Ci * R * R)
    rhs = 2 * (gA - g(z0)) @ ze / R - ze @ B @ ze + (w(z) - w(z0)) / R ** 2
    worst = max(worst, abs(lhs - rhs) / (1 + abs(lhs)))
report("identity of Lemma 4.3, max rel. error", worst)

# --- (4.2): n.grad |U|^2 for a trigonometric polynomial, exact divergence form -----------
# F(x) = sum_a c_a e(z_a x), one component; words truncated at length Nmax, v integrated by quadrature
from itertools import product


def check42(Nmax=5):
    B0 = rng.normal(size=(3, 2)) * 0.3
    B = B0 @ B0.T
    i = rng.integers(3); Ci = rng.uniform(0.05, 1); gam = rng.normal(size=3) * 0.1; c = 0.0
    g = lambda z: B @ z + gam
    w = lambda z: z[i] / Ci + 2 * gam @ z + z @ B @ z + c
    Z = rng.normal(size=(4, 3)) * 0.05
    # shift c so that |w| <= eps s^2 =: W0
    ws = np.array([w(z) for z in Z]); c = -ws.mean(); ws = ws + c
    W0 = np.abs(ws).max() * 1.01
    gs = np.array([g(z) for z in Z]); g0 = gs.mean(0)
    mup = np.abs(gs - g0).max() * 8 * 1.01
    ca = rng.normal(size=4) + 1j * rng.normal(size=4)
    n = np.eye(3)[i] + 2 * Ci * g0
    vs = np.linspace(-12, 12, 4001); dv = vs[1] - vs[0]
    beta = (1 + vs ** 2) ** (-5.0); beta /= beta.sum() * dv
    dbeta = -10 * vs / (1 + vs ** 2) * beta
    x = rng.normal(size=3) * 3
    phase = np.exp(2j * np.pi * (Z @ x))
    lett = (gs - g0) / mup                       # 4 x 3
    # sum over words = geometric series in the pair kernel: sum_W prod lett_a prod lett_b = 1/(1 - lett_a.lett_b)
    G = 1 / (1 - lett @ lett.T)                  # exact sum over all words
    mod = np.array([[np.sum(beta * np.exp(2j * np.pi * vs * (ws[a] - ws[b]) / W0)) * dv for b in range(4)] for a in range(4)])
    dmod = np.array([[np.sum(dbeta * np.exp(2j * np.pi * vs * (ws[a] - ws[b]) / W0)) * dv for b in range(4)] for a in range(4)])
    P = np.outer(ca * phase, np.conj(ca * phase))
    diff = Z[:, None, :] - Z[None, :, :]
    lhs = np.sum(P * G * mod * 2j * np.pi * (diff @ n)).real
    # divergence part: H_l = -2 C_i Re sum_W int <U_{lW},U_W> beta
    rhs = 0
    for l in range(3):
        # d_l of Re sum lett_a[l] ... symmetrised
        S = (lett[:, None, l] + lett[None, :, l])      # = 2 Re after symmetrisation
        rhs += mup * np.sum(P * G * mod * (-Ci) * S * 2j * np.pi * diff[:, :, l]).real
    rhs += (-Ci * W0) * np.sum(P * G * dmod).real
    u = np.sum(P * G * mod).real
    H = [(-2 * Ci) * np.sum(P * G * mod * lett[:, None, l]).real for l in range(3)]
    J = (-Ci) * np.sum(P * G * dmod).real
    return abs(lhs - rhs) / (abs(lhs) + 1e-12), max(abs(h) for h in H) / u, abs(J) / u


e = [check42() for _ in range(60)]
report("(4.2) relative error of the divergence identity", max(a for a, _, _ in e))
report("(4.2) max |H_l|/|U|^2 (claimed <= 2)", max(b for _, b, _ in e))
report("(4.2) max |J'|/(eps |U|^2) (claimed <= C, C=5 from |beta'|<=5 beta)", max(d for _, _, d in e))

# --- Section 1: affine map ----------------------------------------------------------------
h = np.array([.5, .5]); worst = 0
for _ in range(1000):
    xi = rng.uniform(-.5, .5, 2); eta = rng.normal()
    xi2 = xi + h; eta2 = eta + 2 * h @ xi + h @ h
    worst = max(worst, abs((eta2 - xi2 @ xi2) - (eta - xi @ xi)))
report("Section 1 affine map preserves eta-|xi|^2", worst)

# tiling claim
bad = 0
for _ in range(2000):
    rho = rng.uniform(0.01, 1)
    N = int(np.floor(1 / rho))
    js = np.arange(-N, N + 1)
    sub = [j for j in js if (j - N) % 2 == 0]
    iv = [(rho / 2 * (j - 1), rho / 2 * (j + 1)) for j in sub]
    ok = abs(iv[0][0] + rho / 2 * (N + 1)) < 1e-12 and abs(iv[-1][1] - rho / 2 * (N + 1)) < 1e-12
    ok &= all(abs(iv[k][1] - iv[k + 1][0]) < 1e-12 for k in range(len(iv) - 1))
    bad += not ok
print("Section 1 tiling claim failures:", bad)

# --- Lemma 2.6 on random matrices L1 -------------------------------------------------------
cnt = 0; worst_a = 0; worst_b = 0; minc = 9
bstar = 0.2
while cnt < 3000:
    L1 = rng.normal(size=(3, 2)) * rng.uniform(0.3, 2)
    m12 = abs(np.linalg.det(L1[[0, 1]])); m23 = abs(np.linalg.det(L1[[1, 2]]))
    if np.linalg.norm(L1, 2) > 1 / bstar or min(m12, m23) < bstar:
        continue
    cnt += 1
    v0 = np.cross(L1[:, 0], L1[:, 1])
    u = rng.normal(size=2); x = L1 @ u
    worst_a = max(worst_a, np.linalg.norm(x) / max(abs(x[1]), abs(x[2])), np.linalg.norm(x) / max(abs(x[0]), abs(x[1])))
    assert abs(v0[0]) / np.linalg.norm(v0) >= bstar ** 3 - 1e-12 and abs(v0[2]) / np.linalg.norm(v0) >= bstar ** 3 - 1e-12
    for j in range(3):
        minc = min(minc, np.linalg.norm(L1[j]))
report("Lemma 2.6(a): max |x|/max_{j != i}|x_j|, i in {1,3}", worst_a)
report("   bound sqrt(2) b_*^-3", 2 ** .5 * bstar ** -3)
report("Lemma 2.6(c): min row length", minc)
report("   bound b_*^2", bstar ** 2)
