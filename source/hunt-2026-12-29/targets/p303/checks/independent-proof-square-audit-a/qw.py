"""Numerical tools for the audit: coined walk on Z^2, critical points in the sense of 0.3 of the audited text.

Conventions of the text: order E,W,N,S; D(k)=diag(e^{ik1},e^{-ik1},e^{ik2},e^{-ik2}); critical point (T,[u]), TCu=u, u balanced;
D(k)C u = e^{-iE(k)} u, so that s = E(k) is a singularity of (1-e^{is}D(k)C)^{-1} and T=e^{iE}D(k).
"""
import numpy as np

np.seterr(all='ignore')
Z = np.array([[1., -1., 0., 0.], [0., 0., 1., -1.]])


def haar(rng, n=4):
    A = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    Q, R = np.linalg.qr(A)
    d = np.diag(R)
    return Q * (d / abs(d))


def eig_unitary(V):
    """batch eigen-decomposition of unitary (normal) matrices with orthonormal eigenvectors.
    Uses eigh of a generic Hermitian function of V: H = cos-type combination; returns lam, U (columns)."""
    a, b = 0.7341, 0.6790
    Vh = np.conj(np.swapaxes(V, -1, -2))
    H = a * (V + Vh) / 2 + b * (V - Vh) / (2j)
    H = (H + np.conj(np.swapaxes(H, -1, -2))) / 2
    w, U = np.linalg.eigh(H)
    lam = np.einsum('...ij,...ik,...kj->...j', np.conj(U), V, U)
    return lam, U


def bands(C, k):
    """k: (...,2). returns lam (...,4), U (...,4,4)"""
    ph = np.exp(1j * (k @ Z))
    V = ph[..., :, None] * C
    return np.linalg.eig(V)


def grad_hess(lam, U, j):
    """lam (n,4), U (n,4,4), j (n,) band index: gradient and Hessian of E_j (H_ab=-2Re<d_b u,Z_a u>)"""
    n = lam.shape[0]
    idx = np.arange(n)
    u = U[idx, :, j]
    u = u / np.linalg.norm(u, axis=1, keepdims=True)
    lj = lam[idx, j]
    g = -np.einsum('ni,ai,ni->na', np.conj(u), Z, u).real
    # full Hessian also away from critical points: (1-mu)du = i(Z_b + dE_b)u on the complement
    H = np.zeros((n, 2, 2))
    Zu = Z[None, :, :] * u[:, None, :]  # n,a,i
    for l in range(4):
        ul = U[idx, :, l]
        ul = ul / np.linalg.norm(ul, axis=1, keepdims=True)
        mu = lam[idx, l] / lj
        mask = (l != j)
        c = np.einsum('ni,nai->na', np.conj(ul), Zu)  # <u_l,Z_a u>
        denom = np.where(mask, 1 - mu, 1.0)
        du = 1j * c / denom[:, None]  # coefficient of d_b u on u_l
        H += np.where(mask, 1.0, 0.0)[:, None, None] * (-2 * np.real(np.conj(du)[:, None, :] * c[:, :, None]))
    return g, H, u


def critical_points(C, N=48, iters=60, tol=1e-11, verbose=False):
    """all critical points (up to the deck transformation), generic coins (simple eigenvalues).
    returns list of dicts k, omega (mod pi), u, H, det, type"""
    ks = np.arange(N) * 2 * np.pi / N
    kk = np.stack(np.meshgrid(ks + 0.0137, ks + 0.0291, indexing='ij'), -1).reshape(-1, 2)
    # only half of the torus is needed because of the deck transformation, but we take all and use it as a check
    lam, U = bands(C, kk)
    g_all = -np.einsum('nij,ai,nij->naj', np.conj(U), Z, U).real / np.einsum('nij,nij->nj', np.conj(U), U).real[:, None, :]
    starts_k, starts_u = [], []
    n0 = kk.shape[0]
    for j in range(4):
        starts_k.append(kk)
        starts_u.append(U[:, :, j])
    k = np.concatenate(starts_k)
    u = np.concatenate(starts_u)
    gn = np.concatenate([np.linalg.norm(g_all[:, :, j], axis=1) for j in range(4)])
    keep = gn < 0.75
    k, u = k[keep], u[keep]
    for it in range(iters):
        lam, U = bands(C, k)
        ov = abs(np.einsum('ni,nij->nj', np.conj(u), U))
        j = np.argmax(ov, axis=1)
        g, H, u = grad_hess(lam, U, j)
        det = H[:, 0, 0] * H[:, 1, 1] - H[:, 0, 1] ** 2
        det = np.where(abs(det) < 1e-14, 1e-14, det)
        s0 = -(H[:, 1, 1] * g[:, 0] - H[:, 0, 1] * g[:, 1]) / det
        s1 = -(-H[:, 0, 1] * g[:, 0] + H[:, 0, 0] * g[:, 1]) / det
        st = np.stack([s0, s1], -1)
        nr = np.linalg.norm(st, axis=1)
        lim = 0.25
        st = st * np.minimum(1, lim / np.maximum(nr, 1e-300))[:, None]
        k = k + np.nan_to_num(st, nan=0.1, posinf=0.1, neginf=0.1)
    lam, U = bands(C, k)
    ov = abs(np.einsum('ni,nij->nj', np.conj(u), U))
    j = np.argmax(ov, axis=1)
    g, H, u = grad_hess(lam, U, j)
    ok = np.linalg.norm(g, axis=1) < tol
    lamj = lam[np.arange(len(j)), j]
    E = -np.angle(lamj)
    res = []
    for i in np.where(ok)[0]:
        T = np.exp(1j * E[i]) * np.exp(1j * (k[i] @ Z))
        new = True
        for r in res:
            if np.linalg.norm(r['T'] - T) < 1e-6 and abs(abs(np.vdot(r['u'], u[i])) - 1) < 1e-8:
                new = False
                r['hits'] += 1
                break
        if new:
            h = H[i]
            ev = np.linalg.eigvalsh(h)
            typ = 'min' if ev[0] > 0 else ('max' if ev[1] < 0 else 'sad')
            res.append(dict(k=np.mod(k[i], 2 * np.pi), omega=np.mod(E[i], np.pi), E=E[i], T=T, u=u[i], H=h,
                            det=np.linalg.det(h), type=typ, hits=1))
    res.sort(key=lambda r: r['omega'])
    return res


def check_cp(C, r):
    T, u = r['T'], r['u']
    e1 = np.linalg.norm(T * (C @ u) - u)
    b = [np.vdot(u, Z[a] * u).real for a in (0, 1)]
    return e1, b, abs(T[0] * T[1] - T[2] * T[3])


def summary(res):
    n = {t: sum(1 for r in res if r['type'] == t) for t in ('min', 'max', 'sad')}
    return n


if __name__ == '__main__':
    rng = np.random.default_rng(1)
    import time
    for t in range(12):
        C = haar(rng)
        t0 = time.time()
        r = critical_points(C)
        s = summary(r)
        om = np.array([x['omega'] for x in r])
        gaps = np.diff(np.concatenate([om, [om[0] + np.pi]]))
        mu = min(min(abs(x['u'])) for x in r)
        print(t, s, 'index sum', s['min'] + s['max'] - s['sad'], 'min gap %.2e' % gaps.min(), 'min |det H| %.2e' % min(abs(x['det']) for x in r),
              'min|u_m| %.2e' % mu, 'resid %.1e' % max(check_cp(C, x)[0] for x in r), 'min hits', min(x['hits'] for x in r), '%.1fs' % (time.time() - t0))
