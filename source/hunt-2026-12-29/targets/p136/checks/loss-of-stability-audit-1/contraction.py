"""Test of the second derivation of Step 3: the map Psi(x') = (orbit in which pulse i is centred on the running orbit,
all other pulses i' != i are taken from the family A(x')) should be a strong contraction.
We perturb all centres and phases of the converged family by relative size delta and look at the change of Psi."""
import sys, ctypes, numpy as np
from scipy.integrate import solve_ivp
lib = ctypes.CDLL('./block.so'); dp = ctypes.POINTER(ctypes.c_double); P_ = lambda x: x.ctypes.data_as(dp)
s, lam1, Lam, m, D, M, seed = 0.05, 0.3, 1000.0, 80, 20, 120, 5
R = 1.0; r = R/4; d = D//2; mu = 0.5; tau = 8/(mu*Lam); rng = np.random.default_rng(seed)
G = np.arange(m, 2*m); w = G**s; a = np.ones(m+1); nu = rng.uniform(Lam, 2*Lam, m); sig0 = r/np.sqrt(m)
lam = np.concatenate([[lam1], nu - a[1:]*G**(-2*s)*sig0**2])
K = lambda t: np.exp(-1j*np.outer(np.atleast_1d(t), nu)).mean(axis=1)
x = np.linspace(-tau/2, tau/2, 8001); I = np.trapezoid(np.abs(K(x))**D, x); gamma = R/(2*(M-.5)); epsP = 2*gamma/I
F_ = ctypes.c_double(0)
def rhs(t, zz, cr, ci, ct, st):
    out = np.empty(2*m+2)
    lib.rhs(m, len(ct), d, P_(zz), P_(lam), P_(a), P_(w), P_(cr), P_(ci), P_(ct), P_(st), ctypes.c_double(epsP), ctypes.c_double(r*r), P_(out), ctypes.byref(F_)); return out
def seg(zz, f, i): return solve_ivp(rhs, (i*tau, (i+1)*tau), zz, args=f, rtol=1e-12, atol=1e-14, method='DOP853', first_step=.02*tau).y[:, -1].copy()
def centre(zz):
    y = zz[0]+1j*zz[1]; u = w*(zz[2::2]+1j*zz[3::2]); om = lam1 + abs(y)**2
    return u*np.exp(-1j*(lam[1:] + G**(-2*s)*np.abs(u)**2)*tau/2), -np.angle(y) + om*tau/2
z0 = np.zeros(2*m+2); z0[0] = R/4; z0[2::2] = sig0/w
def Psi(CR, CI, TH, causal=False):
    CR, CI, TH = CR.copy(), CI.copy(), TH.copy(); C2, T2 = np.zeros((M, m), complex), np.zeros(M); zz = z0.copy(); X = [zz]
    CR0, CI0, TH0 = CR.copy(), CI.copy(), TH.copy()
    for i in range(M):
        c, th = centre(zz); C2[i], T2[i] = c, th
        A, B, T = CR0.copy(), CI0.copy(), TH0.copy(); A[i], B[i], T[i] = c.real, c.imag, th
        k = i+1 if causal else M
        zz = seg(zz, (np.ascontiguousarray(A[:k]), np.ascontiguousarray(B[:k]), np.cos(T[:k]), np.sin(T[:k])), i); X.append(zz)
    return np.array(X), C2, T2
E = np.zeros((M, m))
X0, C0, T0 = Psi(E, E, np.zeros(M))                       # far pulses = 0: pure 'own pulse' orbit, no fixed point problem at all
X1, C1, T1 = Psi(C0.real.copy(), C0.imag.copy(), T0)
X2, C2, T2 = Psi(C1.real.copy(), C1.imag.copy(), T1)
print(f"far pulses absent -> all present: max change of the orbit {np.abs(X1-X0).max():.2e}; next iteration {np.abs(X2-X1).max():.2e}; |z_1(T)| = {np.hypot(*X2[-1][:2]):.10f}, R/4+M gamma = {R/4+M*gamma:.10f}")
for delta in (1e-1, 1e-2, 1e-3):
    e = rng.normal(size=(M, m)) + 1j*rng.normal(size=(M, m)); e *= delta*r/np.linalg.norm(e, axis=1, keepdims=True)
    Xp, Cp, Tp = Psi((C2+e).real.copy(), (C2+e).imag.copy(), T2 + delta*rng.normal(size=M))
    print(f"family perturbed by {delta:.0e}: change of Psi (max over orbit points) {np.abs(Xp-X2).max():.2e}, ratio {np.abs(Xp-X2).max()/delta:.1e}")
