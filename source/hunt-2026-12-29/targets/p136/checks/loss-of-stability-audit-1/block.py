"""Own integration of one autonomous system (1) with one block of the text.
Usage: python3 block.py s lam1 Lam m D M seed [an_exponent] [picard]
Step A: centres along the orbit (sequential), then `picard` sweeps of the map Psi (all other pulses present).
Step B: one run of the autonomous system with the fixed family, from time 0, in the original variables z_n.
Step C: control: same family but theta_i replaced by random numbers."""
import sys, ctypes, numpy as np, time
from scipy.integrate import solve_ivp
lib = ctypes.CDLL('./block.so'); dp = ctypes.POINTER(ctypes.c_double)
P_ = lambda x: x.ctypes.data_as(dp)

s, lam1, Lam, m, D, M, seed = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), *map(int, sys.argv[4:8])
aexp = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0
sweeps = int(sys.argv[9]) if len(sys.argv) > 9 else 1
R = 1.0; r = R/4; d = D//2; mu = 0.5; tau = 8/(mu*Lam)
rng = np.random.default_rng(seed)
G = np.arange(m, 2*m); w = G**s
a = np.concatenate([[1.0], G**aexp]); assert np.all(a <= np.concatenate([[1.0], G**(2*s)]) + 1e-12)
nu = rng.uniform(Lam, 2*Lam, m); sig0 = r/np.sqrt(m)
lam = np.concatenate([[lam1], nu - a[1:]*G**(-2*s)*sig0**2])         # (3.5)
K = lambda t: np.exp(-1j*np.outer(np.atleast_1d(t), nu)).mean(axis=1)
grid = np.arange(tau/2, M*tau, 0.15/Lam); off = max(np.abs(K(g)).max() for g in np.array_split(grid, 1 + len(grid)//20000))
x = np.linspace(-tau/2, tau/2, 8001); I = np.trapezoid(np.abs(K(x))**D, x)
gamma = R/(2*(M - 0.5)); epsP = 2*gamma/I                            # so that M = ceil(R/(2 gamma))
assert int(np.ceil(R/(2*gamma))) == M
print(f"s={s} lam1={lam1} Lam={Lam} m={m} D={D} M={M} seed={seed} a_n=n^{aexp} tau={tau:.3e} T={M*tau:.4f}")
print(f"  max |K| on [tau/2,M tau] = {off:.3f}; sum of far pulses <= M*off^(D-1) = {M*off**(D-1):.2e}; gamma={gamma:.4e}; eps P={epsP:.4e}; "
      f"eps_eff = epsP*D*(2m)^2s = {epsP*D*(2*m)**(2*s):.3e}")
F_ = ctypes.c_double(0.0); nev = [0]
def rhs(t, zz, cr, ci, ct, st):
    out = np.empty(2*m+2); nev[0] += 1
    lib.rhs(m, len(ct), d, P_(zz), P_(lam), P_(a), P_(w), P_(cr), P_(ci), P_(ct), P_(st), ctypes.c_double(epsP), ctypes.c_double(r*r), P_(out), ctypes.byref(F_))
    return out
def seg(zz, fam, i):
    sol = solve_ivp(rhs, (i*tau, (i+1)*tau), zz, args=fam, rtol=1e-11, atol=1e-13, method='DOP853', first_step=0.02*tau)
    return sol.y[:, -1].copy()
def centre(zz):
    y = zz[0]+1j*zz[1]; u = w*(zz[2::2]+1j*zz[3::2]); om = lam1 + a[0]*abs(y)**2
    # position at time t_i of the unperturbed orbit through the state; theta_i = alpha_i + om tau/2, y = rho e^{-i alpha}
    c = u*np.exp(-1j*(lam[1:] + a[1:]*G**(-2*s)*np.abs(u)**2)*tau/2); th = -np.angle(y) + om*tau/2
    return c, th
def H(zz, fam):
    z = zz[0::2]+1j*zz[1::2]; J = np.abs(z)**2; rhs(0, zz, *fam)
    return (lam*J).sum() + 0.5*(a*J**2).sum() + F_.value
z0 = np.zeros(2*m+2); z0[0] = R/4; z0[2::2] = sig0/w
CR = np.zeros((M, m)); CI = np.zeros((M, m)); TH = np.zeros(M)
def fam(k=None):
    k = M if k is None else k
    return (np.ascontiguousarray(CR[:k]), np.ascontiguousarray(CI[:k]), np.cos(TH[:k]), np.sin(TH[:k]))
t0 = time.time(); zz = z0.copy(); X = [z0.copy()]
for i in range(M):                                   # sweep 0: only pulses 0..i present
    c, th = centre(zz); CR[i], CI[i], TH[i] = c.real, c.imag, th
    zz = seg(zz, fam(i+1), i); X.append(zz.copy())
print(f"  sweep 0 (causal): |z_1(T)| = {np.hypot(*zz[:2]):.8f}   [{time.time()-t0:.0f}s]", flush=True)
for k in range(sweeps):                              # sweeps of Psi: all pulses present
    zz = z0.copy(); diff = 0
    for i in range(M):
        diff = max(diff, np.abs(zz - X[i]).max()); X[i] = zz.copy()
        c, th = centre(zz); CR[i], CI[i], TH[i] = c.real, c.imag, th
        zz = seg(zz, fam(), i)
    X[M] = zz.copy()
    print(f"  sweep {k+1}: max change of the x_i = {diff:.2e}, |z_1(T)| = {np.hypot(*zz[:2]):.8f}   [{time.time()-t0:.0f}s]", flush=True)
# Step B
f = fam(); zz = z0.copy(); h0 = H(zz, f); worst = dev = 0; Jm = Jp = 0; amp = [R/4]
for i in range(M):
    zz = seg(zz, f, i); amp.append(np.hypot(*zz[:2])); worst = max(worst, np.abs(zz - X[i+1]).max())
    J = (w*np.hypot(zz[2::2], zz[3::2]))**2/sig0**2 - 1; Jm = min(Jm, J.min()); Jp = max(Jp, J.max())
amp = np.array(amp); pred = R/4 + gamma*np.arange(M+1)
ns = np.sqrt(amp[-1]**2 + (w**2*(zz[2::2]**2 + zz[3::2]**2)).sum())
print(f"  autonomous system: |z_1| {amp[0]:.6f} -> {amp[-1]:.8f}; R/4+M gamma = {pred[-1]:.8f}; growth/(M gamma) = {(amp[-1]-R/4)/(M*gamma):.6f}")
print(f"  max_i |rho(i tau)-R/4-i gamma|/(i gamma) = {np.max(np.abs(amp-pred)[1:]/(gamma*np.arange(1,M+1))):.2e} (text: <= 0.01); "
      f"increments/gamma in [{np.diff(amp).min()/gamma:.5f},{np.diff(amp).max()/gamma:.5f}]")
print(f"  distance to the x_i: {worst:.2e}; clock actions J_n/sigma_0^2-1 in [{Jm:.4f},{Jp:.4f}]; |z(T)|_s = {ns:.5f}; "
      f"energy drift {abs(H(zz, f)-h0):.2e} of {h0:.3e}; total phase of z_1 ~ {(lam1+a[0]*np.mean(amp**2))*M*tau:.2f} rad; evals {nev[0]} [{time.time()-t0:.0f}s]", flush=True)
# Step C: control
g = (f[0], f[1], *(lambda t: (np.cos(t), np.sin(t)))(rng.uniform(0, 2*np.pi, M))); zz = z0.copy(); mx = 0
for i in range(M):
    zz = seg(zz, g, i); mx = max(mx, np.hypot(*zz[:2]))
print(f"  control with random theta_i: |z_1(T)| = {np.hypot(*zz[:2]):.5f}, max = {mx:.5f} (random walk size gamma*sqrt(M/2) = {gamma*np.sqrt(M/2):.4f})   [{time.time()-t0:.0f}s]")
