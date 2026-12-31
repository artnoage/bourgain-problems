"""Numerical test of the quoted facts for Benjamin-Ono:
zeta_n of Gerard-Kappeler from a truncated Lax operator L_u = D - T_u, then
 (T1) |zeta_n|^2 = gamma_n;
 (T2) d zeta_k(u)[ d_x grad gamma_n ] = + i delta_kn zeta_n   (this is (Phi2) before conjugation);
 (T3) d zeta_n(u)[ H u_xx - (u^2)_x ] = + i omega_n zeta_n, omega_n = n^2 - 2 sum_k min(k,n) gamma_k;
 (T4) trace formula ||u||^2 = 2 sum n gamma_n.
Floating point; not a proof."""
import numpy as np
N = 70                      # Hardy space modes 0..N
M = 256                     # grid
x = 2 * np.pi * np.arange(M) / M
fr = np.fft.fftfreq(M, 1.0 / M)

def coeffs(u):              # Fourier coefficients on the grid
    return np.fft.fft(u) / M

def data(u):
    c = coeffs(u)
    T = np.array([[c[(j - k) % M] if abs(j - k) < M // 2 else 0 for k in range(N + 1)] for j in range(N + 1)])
    L = np.diag(np.arange(N + 1)).astype(complex) - T
    lam, V = np.linalg.eigh(L)
    # normalisation: <1|f_0> > 0, <e^{ix} f_{n-1}|f_n> > 0,  <a|b> = sum a_j conj(b_j)
    F = V.copy()
    F[:, 0] *= np.conj(F[0, 0]) / abs(F[0, 0])
    for n in range(1, N + 1):
        s = np.concatenate([[0], F[:-1, n - 1]])
        ip = np.vdot(F[:, n], s)            # sum s_j conj(f_j) = <s|f_n>
        F[:, n] *= ip / abs(ip)             # then <s|f_n> becomes positive
    gam = np.zeros(N + 1)
    gam[1:] = lam[1:] - lam[:-1] - 1
    return lam, F, gam

def zeta(u, nmax=8):
    lam, F, gam = data(u)
    P = N - 15              # truncate the products away from the edge
    z = np.zeros(nmax + 1, complex)
    for n in range(1, nmax + 1):
        kap = 1.0 / (lam[n] - lam[0])
        for p in range(1, P):
            if p != n:
                kap *= 1 - gam[p] / (lam[p] - lam[n])
        z[n] = np.conj(F[0, n]) / np.sqrt(kap)   # <1|f_n> = conj of the zeroth coefficient
    return z, gam

def dx(a):
    return np.real(np.fft.ifft(1j * fr * np.fft.fft(a)))

def grad_lambda(F, n):      # - |f_n|^2
    c = np.zeros(M, complex); c[:N + 1] = F[:, n]
    return -abs(np.fft.ifft(c) * M) ** 2

u = 0.9 * np.cos(x) + 0.5 * np.sin(2 * x) - 0.35 * np.cos(3 * x + 0.4) + 0.2 * np.sin(x + 1)
u = u - u.mean()
z, gam = zeta(u)
print('gamma_1..6      ', gam[1:7])
print('T1 max| |zeta|^2-gamma |', abs(abs(z[1:9]) ** 2 - gam[1:9]).max())
print('T4 ||u||^2 - 2 sum n gamma_n', (u ** 2).mean() - 2 * sum(n * gam[n] for n in range(1, N - 15)))
lam, F, _ = data(u)
h = 1e-5
def dzeta(v):
    return (zeta(u + h * v)[0] - zeta(u - h * v)[0]) / (2 * h)
A = np.zeros((6, 6), complex)
for n in range(1, 7):
    g = grad_lambda(F, n) - grad_lambda(F, n - 1)
    d = dzeta(dx(g))
    for k in range(1, 7):
        A[k - 1, n - 1] = d[k] / z[k]
print('T2 matrix d zeta_k[dx grad gamma_n]/zeta_k, should be i*identity; max deviation', abs(A - 1j * np.eye(6)).max())
Hmul = -1j * np.sign(fr)
Huxx = np.real(np.fft.ifft(Hmul * (-(fr ** 2)) * np.fft.fft(u)))
vf = Huxx - dx(u ** 2)
d = dzeta(vf)
om = np.array([n ** 2 - 2 * sum(min(k, n) * gam[k] for k in range(1, N - 15)) for n in range(1, 9)])
print('T3 d zeta_n[BO]/zeta_n   ', np.round(d[1:7] / z[1:7], 7))
print('   i*omega_n             ', np.round(1j * om[:6], 7))
print('T3 max deviation', abs(d[1:7] / z[1:7] - 1j * om[:6]).max())
