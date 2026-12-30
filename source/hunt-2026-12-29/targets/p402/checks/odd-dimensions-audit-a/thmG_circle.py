# Theorem G on the true sphere, p=1, d=2, Lambda = S^1 (positive measure in S) : rotation invariant cut-off chi(|x-y|),
# so everything is a Fourier multiplier in the angle.  N_2(h;r) = max_m || k_m ||_{L^2(-r,r)},  N_1(h) = max_m |mult_m|.
# Prediction (both inequalities of Theorem G at one scale): N_2 ~ (2 pi h)^{-1/2} * 2r * N_1 when r^2/h is small,
# and N_1 ~ const (beta_1^*(S^1)=0), hence N_2 ~ h^{1/2-(1-rho)} : beta_2^*(S^1)=1/2.
import numpy as np
def smooth(t):            # C^infty step: 0 for t<=0, 1 for t>=1
    f = lambda u: np.where(u > 0, np.exp(-1.0 / np.maximum(u, 1e-300)), 0.0)
    return f(t) / (f(t) + f(1 - t))
def chi(D2):              # D2=|x-y|^2 ; zero for |x-y|<0.6, one for |x-y|>1.0
    return smooth((np.sqrt(np.maximum(D2, 0)) - 0.6) / 0.4)
def N1(h):
    M = int(40 / h) + 512
    th = 2 * np.pi * np.arange(M) / M
    D2 = 2 - 2 * np.cos(th)
    k = (2 * np.pi * h) ** -0.5 * np.exp(1j / h * np.log(np.maximum(D2, 1e-300))) * chi(D2)
    return np.abs(np.fft.fft(k) * 2 * np.pi / M).max()
def N2(h, r, nz=None):
    nz = nz or int(16 + 12 * r / h * r)          # the kernel is smooth in z (phase O(r^2/h))
    nz = max(nz, 16)
    z, w = np.polynomial.legendre.leggauss(nz); z = z * r; w = w * r
    M = int(40 / h) + 512
    th = 2 * np.pi * np.arange(M) / M; ct = np.cos(th)
    K = np.zeros((nz, nz, M), complex); b = np.sqrt(1 - z**2)
    for i in range(nz):
        for j in range(nz):
            D2 = 2 - 2 * (b[i] * b[j] * ct + z[i] * z[j])
            K[i, j] = np.fft.fft((2 * np.pi * h) ** -1.0 * np.exp(1j / h * np.log(np.maximum(D2, 1e-300))) * chi(D2)) * 2 * np.pi / M
    S = np.sqrt(w)[:, None, None] * K * np.sqrt(w)[None, :, None]
    return max(np.linalg.norm(S[:, :, m], 2) for m in range(M) if np.abs(S[0, 0, m]) > 1e-9 or m < 4)
if __name__ == "__main__":
    for rho in (1.0, 0.8, 0.6):
        for h in (1/50, 1/100, 1/200, 1/400, 1/800):
            r = h ** rho
            n1 = N1(h); n2 = N2(h, r)
            print(f"rho={rho} h=1/{round(1/h)}: N1={n1:.4f}  N2={n2:.5f}  N2/((2 pi h)^-1/2 2r N1)={n2/((2*np.pi*h)**-0.5*2*r*n1):.4f}   N2/h^(1/2-(1-rho))={n2/h**(0.5-(1-rho)):.4f}")
