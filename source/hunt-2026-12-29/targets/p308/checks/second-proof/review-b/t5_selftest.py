"""check of the exact V_1-integration in t5 against brute force quadrature / Monte Carlo"""
import numpy as np, t5_ring2 as t
rng = np.random.default_rng(5)
sg = 1e-2
for trial in range(3):
    tau = rng.normal(size=(3, 2)); tau *= np.sqrt(.1 * sg * t.w / 2) / np.linalg.norm(tau, 2)
    p = np.array([rng.uniform(-.5, .5), rng.uniform(-.5, .5), rng.uniform(-1.3, -.3), rng.uniform(-1.3, -.3), rng.uniform(-2, -.5), 0, .3])
    Sig = t.mk(p)
    Ss = np.array([2e-5, 6e-5, 1.2e-4])
    out, tr = t.ratios(Sig, tau, sg, Ss)
    # brute force: midpoint grids on both variables
    g = np.concatenate([np.linspace(l, r, max(3, int((r - l) * 300)) + 1)[:-1] + (r - l) / max(3, int((r - l) * 300)) / 2 for l, r in t.iv])
    dg = np.concatenate([np.full(max(3, int((r - l) * 300)), (r - l) / max(3, int((r - l) * 300))) for l, r in t.iv])
    P = dg * t.w / np.pi / (g ** 2 + t.w ** 2)
    v1, v2 = np.meshgrid(g, g, indexing='ij')
    W = np.outer(P, P)
    det = (v1 - Sig[0, 0]) * (v2 - Sig[1, 1]) - Sig[0, 1] ** 2
    R = np.array([[(v2 - Sig[1, 1]) / det, Sig[0, 1] / det], [Sig[0, 1] / det, (v1 - Sig[0, 0]) / det]])
    Xi = np.einsum('ia,abxy,jb->ijxy', tau, R, tau)
    A = np.zeros((2, 2), complex); AS = np.zeros((len(t.ES), 3, 2, 2), complex)
    ev = [[abs(np.einsum('i,ijxy,j->xy', e, Xi, e)) >= S for S in Ss] for e in t.ES]
    for ph, M in zip(t.PH, t.Mphi):
        X = M[:, :, None, None] - Xi; X = X.copy(); X[0, 0] -= 1j * sg
        Xinv = np.linalg.inv(np.moveaxis(X, (0, 1), (2, 3)))[..., :, 0]
        u = -np.sqrt(sg) * np.einsum('abxy,ib,xyi->axy', R, tau, Xinv)
        UU = np.einsum('axy,bxy->abxy', u.conj(), u) * W / len(t.PH)
        A += UU.sum((2, 3))
        for i in range(len(t.ES)):
            for k in range(3):
                AS[i, k] += (UU * ev[i][k]).sum((2, 3))
    import scipy.linalg as sl
    bf = [max(sl.eigh((AS[i, k] + AS[i, k].conj().T) / 2, (A + A.conj().T) / 2, eigvals_only=True)[-1] for i in range(len(t.ES))) for k in range(3)]
    print("exact:", np.round(out, 5), " brute force:", np.round(bf, 5), " trace: %.5g %.5g" % (tr, np.trace(A).real))
