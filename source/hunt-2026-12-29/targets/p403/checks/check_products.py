"""Section 11, (11.13): the product J_i^* ... J_1^* is bounded uniformly in the number of factors (sanity check, not part of the proof).

Symbols on R^2 at complex frequencies zeta = p + i eta, |eta| = theta/L_l (weights e^{theta|x|/L_l}):
  J_i^* = I + N_i (J_i M_i),  N_i = (e^{-L_{l_i}^2 mu} - e^{-L_{l_{i-1}}^2 mu}) zeta zeta^t / mu,  mu = zeta.zeta,
and sum_i N_i = T_l - T_0 telescopes, so prod |J_i^*| <= exp(C sum_i |N_i|) <= C.
M_i: independent random symmetric matrices with eigenvalues in [0, 0.9] (they do not commute).
Printed: sup over p of |J_n^*...J_1^*|, of sum_i |N_i|, and for comparison the product of the sup norms (which grows with the number of factors).
"""
import numpy as np

rng = np.random.default_rng(3)
theta = 0.1
I = np.eye(2)


def nrm(A):
    return np.linalg.norm(A, 2, axis=(-2, -1))


for l in (5, 10, 20, 40, 80, 160, 320):
    chain = [l]
    while chain[-1] > 0:
        chain.append(3 * chain[-1] // 4)
    best = [0.0, 0.0, 0.0]
    for rep in range(6):
        logp = np.concatenate([np.linspace(-6, 8, 200) - l * np.log(2.0), np.linspace(-l * np.log(2.0), 2, 1200)])
        ang = rng.uniform(0, 2 * np.pi, logp.size)
        p = np.exp(logp)[:, None] * np.stack([np.cos(ang), np.sin(ang)], 1)
        be = rng.uniform(0, 2 * np.pi)
        z = p + 1j * theta * 2.0 ** (-l) * np.array([np.cos(be), np.sin(be)])
        mu = (z * z).sum(1)
        zz = np.einsum('ai,aj->aij', z, z)
        prod = np.broadcast_to(I, zz.shape).astype(complex)
        sumN, sup = np.zeros(p.shape[0]), 1.0
        for j, m in zip(chain[:-1], chain[1:]):
            O, _ = np.linalg.qr(rng.normal(size=(2, 2)))
            M = O @ np.diag(rng.choice([0.9, 0.9 * rng.uniform()], size=2)) @ O.T
            f = -np.exp(-4.0 ** m * mu) * np.expm1(-(4.0 ** j - 4.0 ** m) * mu) / mu
            N = f[:, None, None] * zz
            Js = np.linalg.inv(I - N @ M)               # J^* = (I - N M)^{-1}
            prod = Js @ prod
            sumN += nrm(N)
            sup *= nrm(Js).max()
        best = [max(a, b) for a, b in zip(best, (nrm(prod).max(), sumN.max(), sup))]
    print(f'l={l:3d} n={len(chain)-1:2d}: sup_p |J_n^*..J_1^*| = {best[0]:6.2f}   sup_p sum|N_i| = {best[1]:.3f}   '
          f'product of sup norms = {best[2]:.2e}')
