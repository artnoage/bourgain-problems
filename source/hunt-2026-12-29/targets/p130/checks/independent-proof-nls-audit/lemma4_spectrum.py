"""Lemma 4: Dirichlet spectrum of -d^2/dx^2 + V_v, V_v = -2 sum v_i cos 2ix, in the sine basis.
Checks (2.1), lambda_j = j^2+v_j+g_j with Lip(g_j) in the sup norm (= l^1 norm of the gradient),
column and row sums of |T-1|^{2/5} and of Lip(T_ab)^{3/5} (gradient l^1 norms), at random points of the cube.
Also: how small must kappa_* be for the row sums of 4(tau+tau^t) to be <= 1/2 (Section 3.1)?  (first order lower bound for tau)"""
import numpy as np
rng = np.random.default_rng(0)
n = 70                 # truncation
a = np.arange(1, n+1)
def Vmat(v):           # v[1..], v[0]=0
    m = len(v)
    A, B = np.meshgrid(a, a, indexing="ij")
    def g(x2):
        out = np.zeros_like(x2, float); ev = (x2 % 2 == 0); idx = x2//2
        ok = ev & (idx >= 1) & (idx < m); out[ok] = v[idx[ok]]; return out
    return g(A+B) - g(np.abs(A-B))
# check (2.1) by quadrature
v = np.zeros(8); v[1:] = rng.uniform(-1, 1, 7)
x = (np.arange(4000)+.5)*np.pi/4000
Vx = -2*sum(v[i]*np.cos(2*i*x) for i in range(1, 8))
err = max(abs((2/np.pi)*np.sum(np.sin(p*x)*np.sin(q*x)*Vx)*np.pi/4000 - Vmat(v)[p-1, q-1]) for p in range(1, 9) for q in range(1, 9))
print("(2.1) max error by quadrature:", err)

def kap(kind, ks, m):
    i = np.arange(m, dtype=float); i[0] = np.inf
    if kind == "power1.2": k = i**-1.2
    elif kind == "power2": k = i**-2.0
    elif kind == "one": k = np.where(i == 1, 1.0, 1e-9)
    elif kind == "lac": k = np.where(np.isin(i, [1, 2, 4, 8, 16, 32]), 1.0, 1e-9)
    elif kind == "flat": k = np.where(i <= 20, 1.0, 1e-9)
    k[0] = 0
    return ks*k/k.sum()

def analyse(kappa, trials=2):
    m = len(kappa); res = []
    for _ in range(trials):
        v = kappa*rng.choice([-1, 1], m) if rng.random() < .5 else kappa*rng.uniform(-1, 1, m)
        H = np.diag(a.astype(float)**2) + Vmat(v)
        lam, T = np.linalg.eigh(H); T = T*np.sign(np.diag(T))
        jj = np.arange(25)                               # modes far from the truncation
        # gradient of lambda_j w.r.t. v_i : psi_j^t dV/dv_i psi_j
        G = np.zeros((25, m));
        dT = np.zeros((n, 25))                           # l^1 norms of gradient of T_ab
        for i in range(1, m):
            e = np.zeros(m); e[i] = 1; dV = Vmat(e)
            W = T.T @ dV @ T[:, jj]
            G[:, i] = W[jj, jj]
            den = lam[jj][None, :] - lam[:, None]; den[jj, jj] = np.inf
            dT += np.abs(T @ (W/den))
        for j in jj:
            if j+1 < m: G[j, j+1] -= 1
        lip_g = np.abs(G).sum(1).max()
        tau = np.abs(T - np.eye(n))**0.4
        res.append((np.abs(lam[jj]-(jj+1.)**2).max(), lip_g, tau[:, :25].sum(0).max(), tau[:25, :].sum(1).max(),
                    (dT**0.6).sum(0).max(), (dT**0.6)[:25].sum(1).max()))
    return np.array(res).max(0)
for ks in (1/60, 1e-3):
    for kind in ("power1.2", "power2", "one", "lac", "flat"):
        r = analyse(kap(kind, ks, 60))
        print(f"kappa_*={ks:.4g} {kind:9s} |lam-j^2|={r[0]:.4f} (2k={2*ks:.4f})  Lip g={r[1]:.4f} (<=.0625)  col/row sums |T-1|^.4: {r[2]:.3f} {r[3]:.3f}   col/row Lip(T)^.6: {r[4]:.3f} {r[5]:.3f}")
# first-order lower estimate of the row+column sums of 4(tau+tau^t)
def sup_tau_first_order(kappa, N=400):
    A, B = np.meshgrid(np.arange(1, N+1), np.arange(1, N+1), indexing="ij")
    Vh = np.zeros((N, N)); m = len(kappa)
    for X in (A+B, np.abs(A-B)):
        ok = (X % 2 == 0) & (X//2 >= 1) & (X//2 < m); Vh[ok] += kappa[(X//2)[ok]]
    D = np.abs(A**2-B**2).astype(float); np.fill_diagonal(D, np.inf)
    return (Vh/D)**0.4
for ks in (1/60, 1e-3, 1e-4):
    print("kappa_* =", ks, " max row sum of 4(tau+tau^t), first order:",
          {k: round(float((4*(sup_tau_first_order(kap(k, ks, 200))+sup_tau_first_order(kap(k, ks, 200)).T)).sum(1).max()), 3) for k in ("power1.2", "power2", "one", "flat")})
