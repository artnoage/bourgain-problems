"""Audit 2 of Part 10B: (57.2)-(57.4) and the tail bound of 57.2 for BO, floating point.
g_n(u) = d gamma_n(u)[d_x f(x,u)] is computed in three ways:
 (a) difference quotient of the gaps of L_u, (b) -int f(x,u) V_n dx with V_n = d_x grad gamma_n,
     grad lambda_n = -|f_n|^2 ([GK], Cor. 5.1), i.e. (57.4);
and sum_{n>m} n |g_n| is compared with (sum_{n>m} n^5 gamma_n)^(1/2)."""
import numpy as np
n = 1024; x = 2*np.pi*np.arange(n)/n; k = np.fft.fftfreq(n, 1.0/n)
K = 300
def lax(u):
    uh = np.fft.fft(u)/n
    A = np.array([[-uh[(a-b) % n] if a != b else a - uh[0] for b in range(K)] for a in range(K)])
    return np.linalg.eigh((A + A.conj().T)/2)
def f(s): return np.sin(3*s)*(1+np.cos(x)) + s**4*np.sin(2*x) + np.exp(s)
rng = np.random.default_rng(3)
u = sum((rng.normal()*np.cos(j*x) + rng.normal()*np.sin(j*x))/j**2.2 for j in range(1, 40))
phi = f(u); psi = np.real(np.fft.ifft(1j*k*np.fft.fft(phi)))
lam, V = lax(u)
h = 1e-5
lp, _ = lax(u + h*psi); lm, _ = lax(u - h*psi)
gam = lam[1:] - lam[:-1] - 1
ga = ((lp[1:]-lp[:-1]) - (lm[1:]-lm[:-1]))/(2*h)
E = np.exp(1j*np.outer(np.arange(K), x))
mod2 = np.abs(V.T @ E)**2
grad = mod2[:-1] - mod2[1:]
Vn = np.real(np.fft.ifft(1j*k*np.fft.fft(grad, axis=1), axis=1))
gb = -(Vn @ phi)/n
print("max |(a) - (b)| for n <= 100: %.1e, max |g_n| = %.3f" % (np.abs(ga[:100]-gb[:100]).max(), np.abs(gb).max()))
nn = np.arange(1, K)
for m in (0, 5, 10, 20, 40, 60):
    s = nn > m
    t = nn <= 120
    print("m = %3d  sum n|g_n| = %.4g   (sum n^5 gamma_n)^(1/2) = %.4g   quotient %.3f" % (m, np.sum((nn*np.abs(gb))[s & t]), np.sqrt(np.sum((nn**5.0*np.abs(gam))[s & t])), np.sum((nn*np.abs(gb))[s & t])/np.sqrt(np.sum((nn**5.0*np.abs(gam))[s & t]))))
