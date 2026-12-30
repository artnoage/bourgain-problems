"""Test 1: NLS with a random real analytic potential, N modes, gauge invariant monomials up to degree rmax.
   (4), (7) checked on a sample set S of parameters; (8), (14), monotonicity of Y(t), (13), (9), conjugacy."""
import numpy as np, sys, time
from flow import *
from nls import *
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 3
rmax = int(sys.argv[3]) if len(sys.argv) > 3 else 8
eps_target = float(sys.argv[4]) if len(sys.argv) > 4 else 0.125
size = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
M = 40; nS = 3
a = 1.0
# random analytic potential: kappa_i = kappa_i' = size*exp(-a i), i <= N; V_1 = random trigonometric polynomial (deterministic part)
W1 = np.zeros((M, M))
for k in range(1, 9): W1 += size*rng.uniform(-1, 1)*np.exp(-0.3*k)*W_cos(M, k)
W1 += size*rng.uniform(-1, 1)*np.eye(M)
dWs = [W_cos(M, 2*i) for i in range(1, N+1)] + [W_cos(M, 2*i-1) for i in range(1, N+1)]
kap = np.array([size*np.exp(-a*i) for i in range(1, N+1)]*2)
npar = 2*N
lam = np.zeros((nS, N)); dlam = np.zeros((nS, N, npar)); Us = []; dUs = []
for s in range(nS):
    v = kap*rng.uniform(-1, 1, npar)
    lam[s], dlam[s], U, dU = data(M, N, W1, dWs, v); Us.append(U); dUs.append(dU)
j = np.arange(1, N+1)
C0 = max(1.0, np.abs(lam-j**2).max(), np.abs(dlam).max(axis=0).sum(axis=1).max())
gauge = lambda e: sum(e[:N]) == sum(e[N:])
fl = Flow(N, lam, dlam, C0, rmax, gauge)
# finite difference check of dlam, dU
h = 1e-5; v0 = v.copy(); v1 = v.copy(); v2 = v.copy(); v1[0] += h; v2[0] -= h
l1, _, U1, _ = data(M, N, W1, dWs, v1); l2, _, U2, _ = data(M, N, W1, dWs, v2)
assert np.abs((l1-l2)/(2*h)-dlam[-1][:, 0]).max() < 1e-6 and np.abs((U1-U2)/(2*h)-dUs[-1][:, :, 0]).max() < 1e-6
P0 = np.zeros((len(fl.G), nS, 1+npar), complex)
gp = {2: 1.0, 3: rng.uniform(-1, 1)}
for s in range(nS): P0[:, s, :] = P_coeffs(fl, M, N, Us[s], dUs[s], gp, 1.0)
rho = np.exp(fl.A_)*float(1.0)
Y0 = fl.Y(P0, fl.w(0, rho)).max()
mu = eps_target/Y0; P0 *= mu
Yk0 = fl.Y(P0, fl.w(0, rho)); eps = Yk0.max()
print(f"N={N} rmax={rmax} C0={C0:.3f} A={fl.A_:.3f} monomials={len(fl.G)} triples={len(fl.alg.i1)} fast={fl.fast.sum()} mu={mu:.3e} eps={eps:.4f} max|e|={np.abs(fl.e).max()}")
T = 1.0; nt = max(60, int(np.abs(fl.D).max()*1.0)); dt = T/nt
P = P0.copy(); Pt = fl.w(0, rho)*star(P)
Ys = [Yk0]
# xi_k : f' = {f, F(t)}, f(0) = q_k ;  degrees 1..rmax-1
filt1 = lambda e: sum(e[:N]) == sum(e[N:])+1
A1 = Alg(N, range(1, rmax), range(4, rmax+1), rmax-1, filt1, gauge)
assert (A1.B == fl.G).all()
fk = np.zeros((A1.nA, N, nS), complex)
for k in range(N):
    e = np.zeros(2*N, int); e[k] = 1
    fk[np.where((A1.A == e).all(1))[0][0], k, :] = 1
def rhs1(f, P):
    F = fl.F(P)[:, :, 0]          # (nB,nS)
    return A1.br0(f, np.repeat(F[:, None, :], N, axis=1))
t0 = time.time()
for it in range(nt):
    t = it*dt
    k1 = fl.rhs(P); g1 = rhs1(fk, P)
    P2 = P+dt/2*k1; k2 = fl.rhs(P2); g2 = rhs1(fk+dt/2*g1, P2)
    P3 = P+dt/2*k2; k3 = fl.rhs(P3); g3 = rhs1(fk+dt/2*g2, P3)
    P4 = P+dt*k3; k4 = fl.rhs(P4); g4 = rhs1(fk+dt*g3, P4)
    P = P+dt/6*(k1+2*k2+2*k3+k4); fk = fk+dt/6*(g1+2*g2+2*g3+g4)
    w = fl.w(t+dt, rho)
    Ys.append(fl.Y(P, w)); Pt = np.maximum(Pt, w*star(P))
Ys = np.array(Ys)
print(f"time {time.time()-t0:.1f}s; sup_k Y_k(t): t=0 {Ys[0].max():.5f}  t=.25 {Ys[nt//4].max():.5f}  t=.5 {Ys[nt//2].max():.5f} t=1 {Ys[-1].max():.3e};  every Y_k(t) nonincreasing: {bool((np.diff(Ys, axis=0) <= 1e-12*eps).all())}")
print("(8) lhs/(2 eps) =", Ys[-1].max()/(2*eps), "   (14): sup_t, r0=e^-A rho; with P-tilde sup inside:", (fl.j**3.0*((Pt*fl.Pi**-1.5) @ fl.d)).max()/(2*eps))
# (9)
R = np.exp(-1)*np.exp(-fl.A_)*rho
Pi1 = np.prod(np.tile(j.astype(float), 2)[None, :]**A1.A, axis=1); dg1 = A1.A.sum(1)
xi = fk.copy()
for k in range(N):
    e = np.zeros(2*N, int); e[k] = 1
    xi[np.where((A1.A == e).all(1))[0][0], k, :] -= 1
nrm = (np.abs(xi).max(axis=2)*(R**dg1*Pi1**-1.5)[:, None]).sum(0)
print("(9) lhs/rhs for k=1..N:", nrm/(2*rho*eps*j**-1.5), " with the sharper right side 2 eps r0 k^-3/2:", nrm/(2*eps*np.exp(-fl.A_)*rho*j**-1.5))

# conjugacy: separate run with a coupling constant of order 0.1 (the identity has nothing to do with the norms)
muc = 0.1
Pc0 = P0[:, :1, :1]/mu*muc
fl1 = Flow(N, lam[:1], dlam[:1, :, :0], C0, rmax, gauge)
def rhs1c(f, P):
    F = fl1.F(P)[:, :, 0]
    return A1.br0(f, np.repeat(F[:, None, :], N, axis=1))
P = Pc0.copy(); f = np.zeros((A1.nA, N, 1), complex)
for k in range(N):
    e = np.zeros(2*N, int); e[k] = 1
    f[np.where((A1.A == e).all(1))[0][0], k, :] = 1
nt = 4*nt; dt = 1.0/nt
for it in range(nt):
    k1 = fl1.rhs(P); g1 = rhs1c(f, P)
    P2 = P+dt/2*k1; k2 = fl1.rhs(P2); g2 = rhs1c(f+dt/2*g1, P2)
    P3 = P+dt/2*k2; k3 = fl1.rhs(P3); g3 = rhs1c(f+dt/2*g2, P3)
    P4 = P+dt*k3; k4 = fl1.rhs(P4); g4 = rhs1c(f+dt*g3, P4)
    P = P+dt/6*(k1+2*k2+2*k3+k4); f = f+dt/6*(g1+2*g2+2*g3+g4)
def ev(Mon, c, q):
    x = np.concatenate([q, q.conj()])
    return (c*np.prod(x[None, :]**Mon, axis=1)).sum()
print("reality of P(t):", max(abs(ev(fl.G, P[:, 0, 0], z).imag) for z in (rng.normal(size=(5, N))+1j*rng.normal(size=(5, N)))*0.3))
print(f"conjugacy (mu={muc}):  E1=|(N+P)(Xi q) - (N+P(1))(q)|,  E0=|(N+P)(q)-(N+P(1))(q)|")
q0 = (rng.normal(size=N)+1j*rng.normal(size=N)); q0 *= 1/np.abs(q0)
prev = None
for amp in [0.8, 0.4, 0.2]:
    qq = amp*q0
    Xq = np.array([ev(A1.A, f[:, k, 0], qq) for k in range(N)])
    lhs = (lam[0]*np.abs(Xq)**2).sum()+ev(fl.G, Pc0[:, 0, 0], Xq)
    rhs = (lam[0]*np.abs(qq)**2).sum()+ev(fl.G, P[:, 0, 0], qq)
    tr = (lam[0]*np.abs(qq)**2).sum()+ev(fl.G, Pc0[:, 0, 0], qq)
    err = abs(lhs-rhs)
    print(f"   amp {amp}: E1={err:.3e}  E0={abs(tr-rhs):.3e}", "" if prev is None else f" order of E1 ~ {np.log2(prev/err):.2f} (expected {rmax+2})")
    prev = err
# symplecticity: Jacobian of the truncated Xi at a small point
qq = 0.2*q0
def Xi(z): return np.array([ev(A1.A, f[:, k, 0], z) for k in range(N)])
h = 1e-5; J = np.zeros((2*N, 2*N))
for m in range(2*N):
    dz = np.zeros(N, complex); dz[m % N] = h*(1 if m < N else 1j)
    dX = (Xi(qq+dz)-Xi(qq-dz))/(2*h)
    J[:N, m] = dX.real; J[N:, m] = dX.imag
Om = np.block([[np.zeros((N, N)), np.eye(N)], [-np.eye(N), np.zeros((N, N))]])
print("symplectic defect |J^T Om J - Om| =", np.abs(J.T@Om@J-Om).max(), "  |J-1| =", np.abs(J-np.eye(2*N)).max())
idx = (fl.deg == 4) & fl.fast & (np.abs(Pc0[:, 0, 0]) > 1e-12)
if idx.any(): print("fast quartic coefficients: |P(1)|/|P(0)|", (np.abs(P[idx, 0, 0])/np.abs(Pc0[idx, 0, 0])).max(), " e^{-|D|}:", np.exp(-np.abs(fl.D[idx, 0])).max())
