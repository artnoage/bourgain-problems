"""M(s;C) = int (1-e^{is}D(k)C)^{-1} dk : k1-integral by residues, k2-integral adaptively. Test of (1.4),(1.5)."""
import numpy as np
from scipy.integrate import quad_vec
from qw import haar, critical_points, Z, summary


def inner_k1(z, w, C):
    """exact int dk1/2pi (1-zD(k)C)^{-1}, e^{ik2}=w, |z|<1; vectorised over w (n,)"""
    n = len(w)
    A0 = np.zeros((n, 4, 4), complex)
    A1 = np.zeros((n, 4, 4), complex)
    A0[:, 0, 0] = 1
    A1[:, 0, :] = -z * C[0]
    A1[:, 1, 1] = 1
    A0[:, 1, :] = -z * C[1]
    A0[:, 2, :] = -z * w[:, None] * C[2]
    A0[:, 2, 2] += 1
    A0[:, 3, :] = -z / w[:, None] * C[3]
    A0[:, 3, 3] += 1
    d0 = np.linalg.det(A0)
    dp = np.linalg.det(A0 + A1)
    dm = np.linalg.det(A0 - A1)
    c0 = d0
    c1 = (dp - dm) / 2
    c2 = (dp + dm) / 2 - d0
    sq = np.sqrt(c1 ** 2 - 4 * c0 * c2)
    sg = np.where(np.real(np.conj(c1) * sq) >= 0, 1, -1)
    q = -(c1 + sg * sq) / 2
    r1 = q / c2
    r2 = c0 / q
    inside = np.where(abs(r1) < abs(r2), r1, r2)
    outside = np.where(abs(r1) < abs(r2), r2, r1)
    Az = A0 + inside[:, None, None] * A1
    # residue of A'^{-1} at inside root : adj/(c2 (z0 - outside)); rank one adj from null vectors
    Um, S, Vh = np.linalg.svd(Az)
    x = np.conj(Vh[:, 3, :])
    y = np.conj(Um[:, :, 3])  # y^T A' = 0 in the sense conj(u)^T A = 0
    yA1x = np.einsum('ni,nij,nj->n', y, A1, x)
    res = np.einsum('ni,nj->nij', x, y) / yA1x[:, None, None]
    D = np.ones((n, 4), complex)
    D[:, 1] = inside
    part1 = res * D[:, None, :] / inside[:, None, None]
    I0 = np.linalg.inv(A0)
    I0[:, :, 1] = 0
    return part1 + I0


def M(s, C, epsabs=1e-11):
    z = np.exp(1j * s)

    def f(k2):
        return inner_k1(z, np.array([np.exp(1j * k2)]), C)[0].ravel()

    val, err = quad_vec(f, 0, 2 * np.pi, epsabs=epsabs, epsrel=1e-12, limit=4000, quadrature='gk21')
    return val.reshape(4, 4) / (2 * np.pi), err


def M_brute(s, C, N=400):
    ks = np.arange(N) * 2 * np.pi / N
    kk = np.stack(np.meshgrid(ks, ks, indexing='ij'), -1).reshape(-1, 2)
    ph = np.exp(1j * (kk @ Z))
    A = np.eye(4) - np.exp(1j * s) * ph[:, :, None] * C
    return np.linalg.inv(A).mean(0)


if __name__ == '__main__':
    rng = np.random.default_rng(1)
    C = haar(rng)
    s = 0.3 + 0.2j
    a, e = M(s, C)
    b = M_brute(s, C)
    print('check of the k1 residue formula', np.abs(a - b).max(), e)
    for trial in range(3):
        C = haar(rng) if trial else C
        cps = critical_points(C)
        print('coin', trial, summary(cps))
        for r in cps:
            others = [min(abs(r['omega'] - q['omega']), np.pi - abs(r['omega'] - q['omega'])) for q in cps if q is not r]
            gap = min(others)
            rad = min(gap / 8, 0.02)
            pts, vals = [], []
            for rho in (rad, rad / 2, rad / 4):
                for ph in np.linspace(0.12, 0.88, 6) * np.pi:
                    sp = rho * np.exp(1j * ph)
                    pts.append(sp)
                    vals.append(M(r['E'] + sp, C)[0].ravel())
            pts = np.array(pts)
            L = np.log(pts)
            cols = []
            for p in range(5):
                cols += [pts ** p, pts ** p * L]
            B = np.stack(cols, 1)
            scale = np.abs(B).max(0)
            sol, *_ = np.linalg.lstsq(B / scale, np.array(vals), rcond=None)
            a0 = (sol[1] / scale[1]).reshape(4, 4)
            u = r['u']
            eps = {'min': 1j, 'max': -1j, 'sad': -1}[r['type']]
            pred = eps / (2 * np.pi * np.sqrt(abs(r['det']))) * np.outer(u, np.conj(u)) / np.vdot(u, u).real
            print('  %s omega=%.4f gap=%.3f |detH|=%.3f  |a_fit-a_pred|/|a|=%.2e' % (r['type'], r['omega'], gap, abs(r['det']), np.linalg.norm(a0 - pred) / np.linalg.norm(pred)))
