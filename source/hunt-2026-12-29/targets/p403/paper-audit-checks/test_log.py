"""Lemma 9.2(b), d=2: numerical slope of e^T(Ghat-tau)e/|p|^{2d} against log(1/|p|) compared with (-1)^d c_d^3 kappa_d/(2d)!,
and (Kasym)."""
import numpy as np
from math import factorial, pi
d = 2; N = 4096
k = 2*pi*np.fft.fftfreq(N); P1, P2 = np.meshgrid(k, k, indexing="ij")
x1 = np.exp(1j*P1)-1; x2 = np.exp(1j*P2)-1; h = np.abs(x1)**2+np.abs(x2)**2; h[0, 0] = 1
def ker(a, b):
    s = a*np.conj(b)/h; s[0, 0] = 0.5 if a is b else 0
    return np.fft.ifft2(s).real
K = np.empty((N, N, 2, 2)); xs = [x1, x2]
for i in range(2):
    for j in range(2): K[..., i, j] = ker(xs[i], xs[j])
R = 600
r = np.arange(-R, R+1); X, Y = np.meshgrid(r, r, indexing="ij")
Kx = K[X % N, Y % N]; Kmx = K[(-X) % N, (-Y) % N]
rad = np.hypot(X, Y); mask = (rad > 0) & (rad <= R)
cd = 1/(2*pi)
with np.errstate(all="ignore"):
    th = np.stack([X/rad, Y/rad], -1); K0 = cd*rad[..., None, None]**-2.*(np.eye(2)-2*th[..., :, None]*th[..., None, :])
for rr in (5, 10, 20, 40, 80):
    sel = (rad > rr-0.5) & (rad < rr+0.5); print("r=%3d  max |K-K0| |x|^{3} = %.3f" % (rr, (np.abs(Kx-K0)[sel].max(axis=(1, 2))*rad[sel]**3).max()))
G = Kx@Kmx@Kx
c = 1+(d-1)**3
th_ = np.linspace(0, 2*pi, 20001)[:-1]
I2d = np.mean(np.cos(th_)**(2*d))*2*pi; kd = (1-c*(2*d+1)/(3*d))*I2d
pred = (-1)**d*cd**3*kd/factorial(2*d)
print("kappa_2 =", kd, " predicted slope =", pred)
for ang in (0.0, 0.4, pi/4):
    e = np.array([np.cos(ang), np.sin(ang)]); g = np.einsum("i,...ij,j", e, G, e)[mask]; ex = (e[0]*X+e[1]*Y)[mask]
    vals = []
    for j in range(2, 8):
        p = 2.0**-j; t = p*ex
        rem = np.exp(-1j*t)-sum((-1j*t)**kk/factorial(kk) for kk in range(2*d))
        vals.append(((g*rem).sum()/p**(2*d)).real)
    print("angle %.2f slopes per log2:" % ang, np.round(np.diff(vals)/np.log(2)*1e6, 3), "(x1e-6), predicted", round(pred*1e6, 3))
