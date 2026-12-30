# Test F: Section 7, exact sign pattern of F_0 on a finite grid (grid function = trigonometric interpolation on a finite group).
# X = T x T (m_0 = 1), grid nt x ny with 5 | nt, 10 | ny, so that all translations of H(5,1) and e_1/2 act on the grid.
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
rng = np.random.default_rng(11)
nt, ny = 5*801, 90
t = np.arange(nt)/nt; y = np.arange(ny)/ny
eta = 0.03
def cdf(psi): return (psi + np.sin(3*psi)/6 + eta*np.sin(psi))/(2*np.pi)
gridpsi = np.linspace(-4*np.pi, 4*np.pi, 400001)
def omega(u): return np.interp(u, cdf(gridpsi), gridpsi)
d0 = 0.05
Gt = lambda psi: 1.0 + 0.4*np.cos(2*psi) + 0.2*np.cos(4*psi)          # even, period pi (stand-in for the mollified profile)
g = lambda psi: 1-np.sqrt(1-d0*Gt(psi))
# eta fixed by (7.2): recompute it for this stand-in
ps = np.linspace(0, 2*np.pi, 200001)[:-1]
eta = 0.5*np.mean(g(ps)*np.cos(ps)*np.cos(3*ps))/np.mean((1-g(ps))*np.cos(ps)**2)
wt = lambda u: np.sqrt(1-d0*Gt(omega(u)))*np.exp(1j*omega(u))
U = (np.arange(200000)+0.5)/200000
print("eta = %.5f, |int w~| = %.2e  (7.2)" % (eta, abs(np.mean(wt(U)))))
a = rng.normal(size=4)
G0 = a[0]*np.cos(2*np.pi*y)+a[1]*np.sin(2*np.pi*y)+a[2]*np.cos(6*np.pi*y)+a[3]*np.sin(6*np.pi*y)   # odd under y -> y+1/2
u = norm.cdf(G0)
eps1 = 0.1
s = np.clip(t/eps1, 0, 1); l = s**3*(10-15*s+6*s**2)                   # degree one map T -> R/Z, constant outside (0,eps1)
W0 = wt((u[None, :]+l[:, None]))                                       # wt has period 1
H = W0 - wt(u)[None, :]
H1 = H - H.mean(0, keepdims=True)
n = np.fft.fftfreq(nt, 1/nt).astype(int); nu = np.fft.fftfreq(ny, 1/ny).astype(int)
S = np.ones(nt); sg = rng.choice([-1, 1], size=nt//2+1)
S = sg[np.abs(n)]; S[0] = 1
mult = lambda F: np.fft.ifft(S[:, None]*np.fft.fft(F, axis=0), axis=0)
br = wt(u)[None, :] + H1 + mult(np.conj(H1))
Fh = np.fft.fft2(br)/(nt*ny)
slow = (n[:, None] % 5 == 0) & (nu[None, :] % 5 == 0)
Fh[slow] = 0
F0 = np.fft.ifft2(Fh)*(nt*ny)
Ch = np.fft.fft2(np.conj(F0))/(nt*ny)
Sg = np.where(n[:, None] == 0, np.where(nu[None, :] % 2 == 0, 1, -1), S[:, None])
print("max |(conj F_0)^ - S~ F_0^| = %.2e , largest coefficient %.2f" % (np.abs(Ch-Sg*Fh).max(), np.abs(Fh).max()))
print("sup|S conj H'| = %.3f, sup |F_0 - W_0| = %.3f (eps1 = %.2f is not small here)" % (np.abs(mult(np.conj(H1))).max(), np.abs(F0-W0).max(), eps1))
# wind of t -> F_0(t,y) where |F_0| stays away from 0
ok = np.abs(F0).min(0) > 0.05
w = np.round(np.sum(np.angle(np.roll(F0, -1, 0)/F0), 0)/(2*np.pi)).astype(int)
print("min|F_0| = %.3f ; winding numbers in t of W_0: %s ; of F_0 for the y with min|F_0|>0.05: %s (%d of %d)" % (np.abs(F0).min(),
      set(np.round(np.sum(np.angle(np.roll(W0, -1, 0)/W0), 0)/(2*np.pi)).astype(int)), set(w[ok]), ok.sum(), ny))
