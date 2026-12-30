"""t5: Proposition 7.1 with TWO ring sites, cluster of 3 sites, arbitrary passive 2x2 exterior Sigma, all sources at once.
u_y = sqrt(sigma) G_{y0} (y ring sites).  A = E[ubar u^T], A_S = E[ubar u^T ; |e.Xi e|>=S].  The supremum over all sources of
E[T;..]/E T is the largest generalised eigenvalue of (A_S, A).  V_1 is integrated EXACTLY (partial fractions, event = interval),
V_2 on a grid refined at all scales near the special points, phi on a 4x4 grid.  b: solid near v_2=0, fat-Cantor gaps outside, and
a very sparse point at v=.75.  Random search + local refinement over the exterior."""
import sys, time
import numpy as np
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rng = np.random.default_rng(seed)
w = .02
z = -1j * w


def fat(lo, hi, k, kmax):
    if k > kmax:
        return [(lo, hi)]
    m, g = (lo + hi) / 2, (hi - lo) * .5 / (k + 1) ** 1.2
    return fat(lo, m - g / 2, k + 1, kmax) + fat(m + g / 2, hi, k + 1, kmax)


iv = [(-.25, .25)] + fat(-1, -.25, 0, 3) + fat(.25, .7, 0, 2)
for k in range(5, 16):
    th = .3 / (k - 3) ** 2
    iv.append((.75 + 2. ** -k * (1 - th), .75 + 2. ** -k))
iv.append((.75 - 2. ** -16, .75 + 2. ** -17))
iv = np.array(sorted(iv))
ctr = np.concatenate([iv.ravel(), [0., .75]])
Zs = np.array([[.4, -1., .3], [-1., .2, -1.], [.3, -1., -.5]])
gphi = np.linspace(-1, 1, 4) * .1
PH = np.array([[1., .7 + a, -.6 + b] for a in gphi for b in gphi])
Mphi = np.array([np.diag(Zs @ p / p) - Zs for p in PH])


def I1(l, r, ze):
    """(w/pi) int_l^r dv /((v-z)(v-zbar)(v-ze)), Im ze>0"""
    zb = np.conj(z)
    L = lambda p: np.log(r - p) - np.log(l - p)
    return w / np.pi * (L(z) / ((z - zb) * (z - ze)) + L(zb) / ((zb - z) * (zb - ze)) + L(ze) / ((ze - z) * (ze - zb)))


def I0(l, r):
    return (np.arctan(r / w) - np.arctan(l / w)) / np.pi


def v2grid(Sig):
    c = [0., .75]
    for v1 in (z, 0., .75, -1., 1., .25, 1e9):
        c.append((Sig[1, 1] + Sig[0, 1] ** 2 / (v1 - Sig[0, 0])).real)
    c.append(Sig[1, 1].real)
    g = [iv.ravel(), np.linspace(-1, 1, 121)]
    s = 10. ** np.linspace(-10, .3, 56)
    for a in c:
        if abs(a) < 1.5:
            g += [a + s, a - s]
    g = np.unique(np.clip(np.concatenate(g), -1, 1))
    m = (g[1:] + g[:-1]) / 2
    d = g[1:] - g[:-1]
    ins = ((m[:, None] > iv[None, :, 0]) & (m[:, None] < iv[None, :, 1])).any(1) & (d > 1e-15)
    return m[ins], d[ins] * w / np.pi / (m[ins] ** 2 + w ** 2)


ES = np.array([[1., .7, -.6], [0, 1., 0], [0, 0, 1.], [1., 0, 0], [0, 1, 1.], [1, 1, 0]])
ES /= np.linalg.norm(ES, axis=1)[:, None]


def ratios(Sig, tau, sg, Ss):
    v2, wt = v2grid(Sig)
    n2, npn = len(v2), len(PH)
    L = np.zeros((n2, npn, 5, 5), complex)
    L[:, :, :3, :3] = Mphi[None] + Zs * 0
    L[:, :, 0, 0] -= 1j * sg
    # cluster block of the full operator is M(phi) - (Xi) after elimination of the ring; before elimination: M(phi)
    L[:, :, :3, 3:] = tau
    L[:, :, 3:, :3] = tau.T
    L[:, :, 3, 3] = z - Sig[0, 0]
    L[:, :, 4, 4] = v2[:, None] - Sig[1, 1]
    L[:, :, 3, 4] = L[:, :, 4, 3] = -Sig[0, 1]
    G = np.linalg.inv(L)
    g = G[..., 3, 3]
    ze = z - 1 / g
    ze = ze.real + 1j * np.maximum(ze.imag, 1e-13)
    Ay = np.sqrt(sg) * (G[..., 3:, 0] - G[..., 3:, 3] * G[..., 3, 0][..., None] / g[..., None])
    By = np.sqrt(sg) * G[..., 3:, 3] * G[..., 3, 0][..., None] / g[..., None] ** 2

    def gram(l, r):  # l,r: (n2, nb) ; returns 2x2
        ok = r > l
        l_, r_ = np.where(ok, l, 0.)[:, None], np.where(ok, r, 1.)[:, None]
        J1 = np.where(ok[:, None], I1(l_, r_, ze[..., None]), 0).sum(-1)
        J0 = np.where(ok, I0(l_[:, 0], r_[:, 0]), 0).sum(-1)[:, None]
        J2 = J1.imag / ze.imag
        W_ = wt[:, None] / npn
        X = np.zeros((2, 2), complex)
        for a in range(2):
            for b in range(2):
                X[a, b] = np.sum(W_ * (Ay[..., a].conj() * Ay[..., b] * J0 + Ay[..., a].conj() * By[..., b] * J1
                                       + By[..., a].conj() * Ay[..., b] * J1.conj() + By[..., a].conj() * By[..., b] * J2))
        return (X + X.conj().T) / 2
    lb, rb = np.broadcast_to(iv[:, 0], (n2, len(iv))), np.broadcast_to(iv[:, 1], (n2, len(iv)))
    A = gram(lb, rb)
    d2 = v2 - Sig[1, 1]
    z0 = Sig[0, 0] + Sig[0, 1] ** 2 / d2
    out = np.zeros(len(Ss))
    ev, U = np.linalg.eigh(A)
    if ev[0] <= 1e-13 * ev[1]:   # numerically degenerate: restrict to the top eigenvector direction
        U = U[:, 1:] / np.sqrt(ev[1:])
    else:
        U = U / np.sqrt(ev)
    for e in ES:
        t = tau.T @ e
        ae = t[1] ** 2 / d2
        be = (t[0] + t[1] * Sig[0, 1] / d2) ** 2
        et = z0.imag
        for k, S in enumerate(Ss):
            p, q, r = abs(ae) ** 2 - S * S, (ae.conj() * be).real, abs(be - 1j * et * ae) ** 2 - S * S * et ** 2
            disc = q * q - p * r
            sd = np.sqrt(np.clip(disc, 0, None))
            with np.errstate(all='ignore'):
                r1, r2 = (-q - sd) / p, (-q + sd) / p
            lo, hi = z0.real + np.minimum(r1, r2), z0.real + np.maximum(r1, r2)
            none = (p < 0) & (disc <= 0)
            allv = (p >= 0) & (disc <= 0)
            lo, hi = np.where(none, 9, np.where(allv, 9, lo)), np.where(none, 9, np.where(allv, 9, hi))
            ins = gram(np.maximum(lb, lo[:, None]), np.minimum(rb, hi[:, None]))
            if (p >= 0).any():
                sel = p >= 0
                l1, r1_ = np.where(sel[:, None], lb, 9.), np.where(sel[:, None], np.minimum(rb, np.where(allv, 9., lo)[:, None]), 0.)
                l2, r2_ = np.where(sel[:, None], np.maximum(lb, hi[:, None]), 9.), np.where(sel[:, None], rb, 0.)
                lo2, hi2 = np.where(sel, 9., lo), np.where(sel, 9., hi)
                ins = gram(np.maximum(lb, lo2[:, None]), np.minimum(rb, hi2[:, None])) + gram(l1, r1_) + gram(l2, np.where(allv[:, None], 0., r2_))
            lam = np.linalg.eigvalsh(U.conj().T @ ins @ U)[-1]
            out[k] = max(out[k], lam)
    return out, np.trace(A).real


def draw():
    a = [rng.choice([rng.uniform(-1.2, 1.2), .75 + rng.choice([-1, 1]) * 10 ** rng.uniform(-9, -1)]) for _ in range(2)]
    return np.array([a[0], a[1], rng.uniform(-9, .5), rng.uniform(-9, .5), rng.uniform(-6, .7), rng.uniform(0, 2 * np.pi), rng.uniform(-1, 1)])


def mk(p):
    b1, b2 = 10 ** p[2], 10 ** p[3]
    d = 10 ** p[4] * np.cos(p[5]) + 1j * p[6] * np.sqrt(b1 * b2) * .999
    return np.array([[p[0] + 1j * b1, d], [d, p[1] + 1j * b2]])


if __name__ == '__main__':
    t0 = time.time()
    for sg in (1e-3, 1e-5):
        Ss = sg * np.array([10., 100., 1000.]) if sg < 1e-3 else sg * np.array([10., 100., 300.])
        best = np.zeros(3)
        cnt = 0
        tl = time.time()
        while time.time() - tl < 50:
            tau = rng.normal(size=(3, 2))
            tau *= np.sqrt(.1 * sg * w / 2) / np.linalg.norm(tau, 2)
            tau[:, rng.integers(2)] *= 10 ** rng.uniform(-1.5, 0)
            p = draw()
            k = rng.integers(3)
            try:
                cur, tr = ratios(mk(p), tau, sg, Ss)
            except np.linalg.LinAlgError:
                continue
            best = np.maximum(best, cur)
            cnt += 1
            for it in range(8):
                p2 = p + rng.normal(size=7) * [.02, .02, .7, .7, .5, .3, .3] * 10 ** rng.uniform(-3, 0)
                p2[6] = np.clip(p2[6], -1, 1)
                p2[2:4] = np.clip(p2[2:4], -9, .5)
                new, tr = ratios(mk(p2), tau, sg, Ss)
                cnt += 1
                if new[k] > cur[k]:
                    p, cur = p2, new
                best = np.maximum(best, new)
        print("sigma=%.0e, %d exteriors: S/sigma=%s  sup ratio=%s   ratio*(S/sigma)^(1/6)=%s" %
              (sg, cnt, np.round(Ss / sg), np.round(best, 4), np.round(best * (Ss / sg) ** (1 / 6), 3)), flush=True)
