"""T5: the number q_0 = || M pi(J) M || of (1.4) for some laws and for their restrictions to [-B,B]
(compression to trigonometric polynomials; numbers are approximations from the discretised operators, only a sanity check)."""
import numpy as np

GR = 8192
th = 2 * np.pi * np.arange(GR) / GR


def pi_matrix(s, Nout, Nin):
    """matrix of pi(U_{-s}) from span{e^{ik th},|k|<=Nin} to |l|<=Nout;  U_{-s}^{-1}=U_s"""
    x, y = np.cos(th), np.sin(th)
    X, Y = x + s * y, y           # G^{-1} v with G=U_{-s}, G^{-1}=U_s
    r = np.hypot(X, Y); ang = np.arctan2(Y, X)
    k = np.arange(-Nin, Nin + 1)
    F = np.exp(1j * np.outer(ang, k)) / r[:, None]
    FF = np.fft.fft(F, axis=0) / GR
    l = np.arange(-Nout, Nout + 1) % GR
    return FF[l, :]


def q0(vals, probs, N=60, Np=400):
    # q_0 depends only on differences of the values: M(rho shifted)=pi(U_c)M
    A = sum(p * pi_matrix(v, Np, N) for v, p in zip(vals, probs))          # M restricted to |k|<=N, output |l|<=Np
    k = np.arange(-Np, Np + 1)
    JJ = np.exp(-1j * k * np.pi / 2)                                         # rotation by 90 degrees (either sign gives the same norm)
    Mt = sum(p * pi_matrix(v, N, Np) for v, p in zip(vals, probs))
    return np.linalg.norm(Mt @ (JJ[:, None] * A), 2)


if __name__ == '__main__':
    for s in (0.25, 0.5, 1, 2, 4):
        print(f'Bernoulli(1/2) on {{0,{s}}}: q_0 ~ ' + ', '.join(f'{q0([0, s], [.5, .5], N):.4f} (N={N})' for N in (20, 40, 80)))
    for pr in (0.01, 0.1):
        print(f'P(V=1)={pr}: q_0 ~ {q0([0, 1], [1 - pr, pr], 80):.4f}')
    # heavy tail: P(V=±2^k) = c 4^{-k}, k=0..7  (no first moment needed for the statement)
    ks = np.arange(0, 8); w = 2.0 ** (-ks); w = w / w.sum() / 2
    vals = np.concatenate([2.0 ** ks, -2.0 ** ks]); pr = np.concatenate([w, w])
    qfull = q0(vals, pr, 60)
    print(f'heavy tail P(|V|=2^k)~2^-k, k<=7: q_0 ~ {qfull:.4f}')
    for kB in range(0, 7):
        mask = np.abs(vals) <= 2.0 ** kB
        tau = 1 - pr[mask].sum(); qB = q0(vals[mask], pr[mask] / pr[mask].sum(), 60)
        print(f'   B=2^{kB}: tau_B={tau:.4f}, q_0(rho_B) ~ {qB:.4f}, |difference| {abs(qB - qfull):.4f} <= 4 tau_B = {4 * tau:.4f}: {abs(qB - qfull) <= 4 * tau}')
