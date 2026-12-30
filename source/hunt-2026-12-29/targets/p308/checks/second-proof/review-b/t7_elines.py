"""t7: Prop. 8.2 (B).  Cluster {0,e,b}; row e of Xi and kappa_e vanish.  A = [-1,1] minus gaps of relative density d near 0 (period p).
A(zeta)/pi = (W-1)/(W+1), W=exp(i pi h/2), h=(1/(pi i)) sum log((r-zeta)/(l-zeta)) (Lemma 3.1, closed form).
mu by the formula of Lemma 8.1 (also cross-checked against the definition in Lemma 2.1 by quadrature).
sup over kappa of E_phi[|mu|T]/E_phi T = largest generalised eigenvalue; random search + local refinement over Xi, ||Xi||<=eps2 sqrt(sigma).
Expected: sup|mu| = O(1) for every d, but the averaged ratio tends to 0 with d, uniformly in Xi and kappa."""
import numpy as np, time
rng = np.random.default_rng(8)
h1 = .1
Zs0 = np.array([[0., -1., .3], [-1., 0., -1.], [.3, -1., -.4]])   # order 0,e,b
phi0 = np.array([1., .8, -.7])
Zs = Zs0.copy()
Zs[0, 0] = -(Zs0 @ phi0)[0]          # c(phi0)=0
Zs[1, 1] = .35                      # E delta_ee - 1_{b~e}
nE, nB = 1500, 8
pe = phi0[1] + h1 * (2 * (np.arange(nE) + .5) / nE - 1)
pb = phi0[2] + h1 * (2 * (np.arange(nB) + .5) / nB - 1)
PE, PB = np.meshgrid(pe, pb, indexing='ij')
PH = np.stack([np.ones_like(PE), PE, PB], -1)
ZP = PH @ Zs.T
c = ZP[..., 0]
Mff = np.zeros(PE.shape + (2, 2))
Mff[..., 0, 0] = ZP[..., 1] / PE - Zs[1, 1]
Mff[..., 1, 1] = ZP[..., 2] / PB - Zs[2, 2]
Mff[..., 0, 1] = Mff[..., 1, 0] = -Zs[1, 2]


class Aset:
    def __init__(s, d, p):
        cen = np.arange(-.6, .6, p) + .37 * p
        ed = [-1.]
        for x in cen:
            ed += [x - d * p / 2, x + d * p / 2]
        ed.append(1.)
        s.iv = np.array(ed).reshape(-1, 2) if d > 0 else np.array([[-1., 1.]])

    def cal(s, ze):
        l = np.zeros(ze.shape, complex)
        for a, b in s.iv:
            l += np.log(b - ze) - np.log(a - ze)
        W = np.exp(l / 2)               # i*pi*h/2 = (1/2) * int_A dv/(v-ze)
        return np.pi * (W - 1) / (W + 1)


def setup(A, sg):
    xb = c + 1j * sg
    Ax = A.cal(xb)
    return Ax, Ax.imag / np.pi


def run(A, sg, Xi, Ax, Zsig):
    X = np.zeros((3, 3), complex)
    X[np.ix_([0, 2], [0, 2])] = Xi
    XP = PH @ X
    Xff = Mff - X[1:, 1:]
    det = Xff[..., 0, 0] * Xff[..., 1, 1] - Xff[..., 0, 1] ** 2
    r = XP[..., 1:]
    Nx = np.stack([Xff[..., 1, 1] * r[..., 0] - Xff[..., 0, 1] * r[..., 1], Xff[..., 0, 0] * r[..., 1] - Xff[..., 0, 1] * r[..., 0]], -1) / det[..., None]
    q = -1j * sg - np.sum(PH * XP, -1) - np.sum(r * Nx, -1)
    pt0, ptb = 1., PH[..., 2] + Nx[..., 1]
    ze = c - 1j * sg - q
    ze = ze.real + 1j * np.maximum(ze.imag, 1e-14)
    xb = c + 1j * sg
    mu = -q / (np.pi * Zsig) * (A.cal(ze) - Ax) / (ze - xb)
    good = Zsig >= .5 * a1
    T = sg / abs(q) ** 2 * good
    am = abs(mu)
    v = np.stack([np.ones_like(ptb), ptb], -1)
    M0 = np.einsum('xy,xya,xyb->ab', T, v.conj(), v)
    M1 = np.einsum('xy,xya,xyb->ab', T * am, v.conj(), v)
    L = np.linalg.cholesky(M0)
    Li = np.linalg.inv(L)
    K = Li @ M1 @ Li.conj().T
    return np.linalg.eigvalsh((K + K.conj().T) / 2)[-1], (am * good).max(), mu, ze, q


def mkXi(p, S2):
    R = np.array([[p[0], p[1]], [p[1], p[2]]])
    B = np.array([[10 ** p[3], 0], [p[4] * 10 ** p[3], 10 ** p[5]]])
    X = R + 1j * (B @ B.T)
    return X / max(1., np.linalg.norm(X, 2)) * S2


t0 = time.time()
for sg in (1e-3, 2e-4):
    for d in (0., .02, .05, .1, .2, .4):
        A = Aset(d, .05)
        a1 = 1.
        a0 = A.cal(np.array([1e-6j]))[0].imag / np.pi
        a1 = a0 if a0 > .3 else .5
        Ax, Zsig = setup(A, sg)
        S2 = .2 * np.sqrt(sg)
        if d == .2:   # cross-check of mu with its definition
            Xi = mkXi(np.array([.3, -.2, .5, -.5, .3, -.7]), S2)
            _, _, mu, ze, q = run(A, sg, Xi, Ax, Zsig)
            i = (400, 3)
            v = np.concatenate([np.linspace(a, b, 40001)[:-1] + (b - a) / 80000 for a, b in A.iv])
            dv = np.concatenate([np.full(40000, (b - a) / 40000) for a, b in A.iv])
            av = A.cal(v + 1e-12j).imag / np.pi
            f = sg / np.pi / ((v - c[i]) ** 2 + sg ** 2) * av
            m2 = q[i] ** 2 / sg * (np.sum(f * dv / (v - ze[i])) / np.sum(f * dv) - 1 / q[i])
            print("   mu formula %s  definition %s" % (np.round(mu[i], 5), np.round(m2, 5)))
        best = [0, 0]
        n = 0
        tl = time.time()
        while time.time() - tl < 8:
            p = np.concatenate([rng.normal(size=3) * 10 ** rng.uniform(-2, .3), [rng.uniform(-6, 0), rng.normal(), rng.uniform(-6, 0)]])
            cur = run(A, sg, mkXi(p, S2), Ax, Zsig)[:2]
            for it in range(12):
                p2 = p + rng.normal(size=6) * [.2, .2, .2, .5, .3, .5] * 10 ** rng.uniform(-2, 0)
                new = run(A, sg, mkXi(p2, S2), Ax, Zsig)[:2]
                n += 1
                if new[0] > cur[0]:
                    p, cur = p2, new
            best = [max(best[0], cur[0]), max(best[1], cur[1])]
        print("sigma=%.0e gap density %.2f: sup_(Xi,kappa) E[|mu|T]/E[T] = %.3f   sup|mu| = %.2f   (%d Xi)" % (sg, d, best[0], best[1], n), flush=True)
print("%.0f s" % (time.time() - t0))
