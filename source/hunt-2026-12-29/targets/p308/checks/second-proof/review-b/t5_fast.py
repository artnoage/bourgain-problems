"""Fast version of t5_ring2.ratios (cumulative antiderivative in V_1) and adversarial search over the exterior."""
import sys, time
import numpy as np
import t5_ring2 as t
iv, w, z, PH, Mphi, ES = t.iv, t.w, t.z, t.PH, t.Mphi, t.ES
nb = len(iv)


def ratios(Sig, tau, sg, Ss):
    v2, wt = t.v2grid(Sig)
    n2, npn = len(v2), len(PH)
    L = np.zeros((n2, npn, 5, 5), complex)
    L[:, :, :3, :3] = Mphi[None]
    L[:, :, 0, 0] -= 1j * sg
    L[:, :, :3, 3:] = tau
    L[:, :, 3:, :3] = tau.T
    L[:, :, 3, 3] = z - Sig[0, 0]
    L[:, :, 4, 4] = v2[:, None] - Sig[1, 1]
    L[:, :, 3, 4] = L[:, :, 4, 3] = -Sig[0, 1]
    G = np.linalg.inv(L)
    g = G[..., 3, 3]
    ze = z - 1 / g
    ze = ze.real + 1j * np.maximum(ze.imag, 1e-13)
    h = G[..., 3, 0][..., None] * G[..., 3:, 3] / g[..., None]
    Ay = np.sqrt(sg) * (G[..., 3:, 0] - h)
    By = np.sqrt(sg) * h / g[..., None]
    zb = np.conj(z)
    c1, c2, c3 = 1 / ((z - zb) * (z - ze)), 1 / ((zb - z) * (zb - ze)), 1 / ((ze - z) * (ze - zb))
    # F1: antiderivative of P_w/(v-ze); F0 of P_w
    F1 = lambda v: w / np.pi * (c1 * np.log(v - z) + c2 * np.log(v - zb) + c3 * np.log(v - ze))
    F0 = lambda v: np.arctan(v / w) / np.pi
    Fl = w / np.pi * (c1[..., None] * np.log(iv[:, 0] - z) + c2[..., None] * np.log(iv[:, 0] - zb) + c3[..., None] * np.log(iv[:, 0] - ze[..., None]))
    Fr = w / np.pi * (c1[..., None] * np.log(iv[:, 1] - z) + c2[..., None] * np.log(iv[:, 1] - zb) + c3[..., None] * np.log(iv[:, 1] - ze[..., None]))
    C1 = np.concatenate([np.zeros((n2, npn, 1)), np.cumsum(Fr - Fl, -1)], -1)
    C0 = np.concatenate([[0], np.cumsum(F0(iv[:, 1]) - F0(iv[:, 0]))])
    W_ = wt[:, None] / npn

    def B(v):  # v: (n2,) -> cumulative (J0, J1)
        v = np.clip(v, -5, 5)
        i = np.searchsorted(iv[:, 0], v, side='right') - 1
        ii = np.maximum(i, 0)
        x = np.minimum(v, iv[ii, 1])
        J0 = np.where(i >= 0, C0[ii] + F0(x) - F0(iv[ii, 0]), 0)
        r = np.arange(n2)
        J1 = np.where((i >= 0)[:, None], C1[r, :, ii] + F1(np.maximum(x, iv[ii, 0])[:, None]) - Fl[r, :, ii], 0)
        return J0, J1

    def gram(J0, J1):
        J2 = J1.imag / ze.imag
        X = np.zeros((2, 2), complex)
        J0 = J0[:, None]
        for a in range(2):
            for b in range(2):
                X[a, b] = np.sum(W_ * (Ay[..., a].conj() * Ay[..., b] * J0 + Ay[..., a].conj() * By[..., b] * J1
                                       + By[..., a].conj() * Ay[..., b] * J1.conj() + By[..., a].conj() * By[..., b] * J2))
        return (X + X.conj().T) / 2
    T0, T1 = np.full(n2, C0[-1]), C1[..., -1]
    A = gram(T0, T1)
    ev, U = np.linalg.eigh(A)
    U = U[:, 1:] / np.sqrt(ev[1:]) if ev[0] <= 1e-10 * ev[1] else U / np.sqrt(ev)
    d2 = v2 - Sig[1, 1]
    z0 = Sig[0, 0] + Sig[0, 1] ** 2 / d2
    out = np.zeros(len(Ss))
    for e in ES:
        tt = tau.T @ e
        ae = tt[1] ** 2 / d2
        be = (tt[0] + tt[1] * Sig[0, 1] / d2) ** 2
        et = z0.imag
        for k, S in enumerate(Ss):
            p, q, r = abs(ae) ** 2 - S * S, (ae.conj() * be).real, abs(be - 1j * et * ae) ** 2 - S * S * et ** 2
            disc = q * q - p * r
            sd = np.sqrt(np.clip(disc, 0, None))
            qq = -(q + np.where(q >= 0, 1, -1) * sd)
            with np.errstate(all='ignore'):
                r1, r2 = qq / p, np.where(qq != 0, r / qq, 0)
            lo, hi = z0.real + np.minimum(r1, r2), z0.real + np.maximum(r1, r2)
            (a0, a1), (b0, b1) = B(lo), B(hi)
            in0, in1 = b0 - a0, b1 - a1
            neg, dis = p < 0, disc > 0
            J0 = np.where(neg, np.where(dis, in0, 0), np.where(dis, T0 - in0, T0))
            J1 = np.where(neg[:, None], np.where(dis[:, None], in1, 0), np.where(dis[:, None], T1 - in1, T1))
            X = gram(J0, J1)
            out[k] = max(out[k], np.linalg.eigvalsh(U.conj().T @ X @ U)[-1])
    return out, np.trace(A).real


if __name__ == '__main__':
    seed = int(sys.argv[1]); tmax = float(sys.argv[2]); sgs = [float(x) for x in sys.argv[3].split(',')]
    rng = np.random.default_rng(seed)
    t.rng = rng
    # consistency with the slow version
    for _ in range(3):
        tau = rng.normal(size=(3, 2)); tau *= np.sqrt(.1 * 1e-3 * w / 2) / np.linalg.norm(tau, 2)
        S_ = t.mk(t.draw()); Ss = 1e-3 * np.array([1., 10., 100.])
        a, b = ratios(S_, tau, 1e-3, Ss), t.ratios(S_, tau, 1e-3, Ss)
        print("fast/slow:", np.round(a[0], 5), np.round(b[0], 5), "%.6g %.6g" % (a[1], b[1]))
    for sg in sgs:
        mult = np.array([10., 100., 1000., 10000.]); mult = mult[mult * sg <= .5]
        Ss = sg * mult
        best = np.zeros(len(Ss)); arg = [None] * len(Ss); cnt = 0; tl = time.time()
        while time.time() - tl < tmax / len(sgs):
            tau = rng.normal(size=(3, 2)); tau *= np.sqrt(.1 * sg * w / 2) / np.linalg.norm(tau, 2)
            tau[:, rng.integers(2)] *= 10 ** rng.uniform(-1.5, 0)
            p = t.draw(); k = rng.integers(len(Ss))
            cur, tr = ratios(t.mk(p), tau, sg, Ss)
            for it in range(12):
                p2 = p + rng.normal(size=7) * [.02, .02, .7, .7, .5, .3, .3] * 10 ** rng.uniform(-3, 0)
                p2[6] = np.clip(p2[6], -1, 1); p2[2:4] = np.clip(p2[2:4], -9, .5)
                new, tr = ratios(t.mk(p2), tau, sg, Ss)
                cnt += 1
                if new[k] > cur[k]:
                    p, cur = p2, new
            for i in range(len(Ss)):
                if cur[i] > best[i]:
                    best[i], arg[i] = cur[i], (p.copy(), tau.copy())
        print("sigma=%.0e, %d exteriors: S/sigma=%s sup ratio=%s  ratio*(S/sigma)^(1/6)=%s" % (sg, cnt, mult, np.round(best, 5), np.round(best * mult ** (1 / 6), 3)), flush=True)
        for i in range(len(Ss)):
            print("   worst for S/sigma=%g: a=(%.3g,%.3g) log10 Im=(%.1f,%.1f) log10|d|=%.1f" % ((mult[i],) + tuple(arg[i][0][:5])))
