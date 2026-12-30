"""Sanity check (not a proof): pairs of spheres and the kernel |x-y|^{2i/h}.

(1) d=2, S = {x_2=0}, S' = {x_1=0} (two orthogonal circles through 0 and infinity):
    the h-neighbourhood operator has norm ~ ||T_h|| with T_h f(t)= int e^{2i log|x(s)-y(t)|/h} f(s) ds.
    The mixed derivative of log(s^2+t^2) vanishes at s=0, so the expected size is h^{1/4}.
(2) d=3, linked circles with constant distance: exponent (d-p-p')/2 = 1/2.
(3) the exponent formula  1/2 dim((T_xS + R_e N_yS')/T_xS)  for random pairs of spheres: it is >= 1/2.
"""
import numpy as np

rng = np.random.default_rng(0)


def opnorm(h, tr=(1.0, 2.0), sr=(-0.5, 0.5)):
    n = int(6 / h)
    s = np.linspace(*sr, n)
    t = np.linspace(*tr, n)
    K = np.exp(1j * np.log(s[None, :] ** 2 + t[:, None] ** 2) / h)
    ds = s[1] - s[0]
    dt = t[1] - t[0]
    # power iteration
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    for _ in range(60):
        v = K.conj().T @ (K @ v)
        v /= np.linalg.norm(v)
    return np.linalg.norm(K @ v) * np.sqrt(ds * dt)


prev = None
for k in range(4, 11):
    h = 2.0 ** (-k)
    a = opnorm(h)
    print("h=2^-%d  norm=%.4f" % (k, a), "" if prev is None else "local exponent %.3f" % (np.log2(prev / a)))
    prev = a


def rand_sphere(d, p):
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    return rng.normal(size=d), np.exp(rng.normal()), Q[:, : p + 1]


def tangent(S, d):
    z0, r, P = S
    u = P @ rng.normal(size=P.shape[1])
    u /= np.linalg.norm(u)
    x = z0 + r * u
    # tangent space: P minus u
    M = P - np.outer(u, u @ P)
    U, s, _ = np.linalg.svd(M, full_matrices=True)
    k = np.sum(s > 1e-9)
    return x, U[:, :k], U[:, k:]


mn = 9
for _ in range(20000):
    d = rng.integers(2, 6)
    S, Sp = rand_sphere(d, rng.integers(1, d)), rand_sphere(d, rng.integers(1, d))
    x, T, _ = tangent(S, d)
    y, _, N = tangent(Sp, d)
    e = (x - y) / np.linalg.norm(x - y)
    RN = N - 2 * np.outer(e, e @ N)
    # Euclidean normal space of S' at y inside R^d
    dimq = np.linalg.matrix_rank(np.hstack([T, RN]), tol=1e-8) - T.shape[1]
    mn = min(mn, dimq)
print("min over random pairs of dim((T_xS+R_e N_yS')/T_xS) =", mn, "(exponent = half of it)")
# linked circles in S^3 -> R^3: unit circle in the (1,2)-plane and the 3-axis
x, y = np.array([1.0, 0, 0]), np.array([0, 0, 0.7])
T = np.array([[0.0, 1, 0]]).T
N = np.array([[1.0, 0, 0], [0, 1.0, 0]]).T
e = (x - y) / np.linalg.norm(x - y)
RN = N - 2 * np.outer(e, e @ N)
print("linked circles, d=3:", np.linalg.matrix_rank(np.hstack([T, RN])) - 1, "-> exponent 1/2")
