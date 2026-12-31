"""Numerical check of the consequence of Lemma 4.2 (via [N, Lemma 3.6]): for p = (1-eta)/(n-2) there is a matrix A with
   sum_j p |xi_j|_A^2 - |sum_j p xi_j|_A^2 >= c_0 sum |xi_j|^2   for xi_j in E_j,
E_j = e_j^perp (j != l,m), E_m = span(e_m, B e_l)^perp.  A is found by maximising
Psi(A) = log det A - p' sum_j log det(iota_j^T A iota_j) (p' = (1+eta/2)p < 1/(n-2)), by the fixed point / gradient method.
Reports the smallest c_0 (A normalised to max eigenvalue 1) over many random and extreme (v,B); control with E_m = e_m^perp.
"""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(5)

def orthcomp(vs, n):
    U, S, Vt = np.linalg.svd(np.atleast_2d(np.array(vs, float)), full_matrices=True)
    r = int((S > 1e-9).sum()); return Vt[r:].T

def randB(n, b, extreme):
    v = np.where(rng.random(n) < 0.4, 0.0, rng.random(n))
    i, j = rng.choice(n, 2, replace=False); v[i] = v[j] = 1
    if extreme: v = np.where(v < 1, rng.choice([0, 1e-3, 1.0], n), 1.0)
    P = orthcomp([v], n)                       # basis of v^perp
    Q, _ = np.linalg.qr(rng.normal(size=(n-1, n-1)))
    lam = np.exp(rng.uniform(np.log(b), -np.log(b), n-1)) if not extreme else rng.choice([b, 1/b], n-1)
    return v, P @ Q @ np.diag(lam) @ Q.T @ P.T

def bestA(Es, pp, n, its=4000):
    # parametrise A = L L^T, maximise Psi with BFGS (geodesically concave problem)
    idx = np.tril_indices(n)
    def f(x):
        L = np.zeros((n, n)); L[idx] = x; A = L @ L.T
        s, ld = np.linalg.slogdet(A)
        if s <= 0: return 1e6, np.zeros_like(x)
        val = ld; G = np.linalg.inv(A)
        for E in Es:
            K = E.T @ A @ E; val -= pp*np.linalg.slogdet(K)[1]; G -= pp*E @ np.linalg.inv(K) @ E.T
        # homogeneity: Psi(cA) = Psi(A) + (n - p' sum dim E_j) log c ; normalise by trace penalty
        t = np.trace(A); val -= (t - n)**2; G -= 2*(t-n)*np.eye(n)
        return -val, -(2*G @ L)[idx]
    r = minimize(f, np.eye(n)[idx], jac=True, method='BFGS', options=dict(maxiter=its, gtol=1e-9))
    L = np.zeros((n, n)); L[idx] = r.x; A = L @ L.T
    return A/np.linalg.eigvalsh(A)[-1], r.fun

def c0(A, Es, p):
    k = len(Es); M = np.zeros((sum(E.shape[1] for E in Es),)*2); off = np.cumsum([0]+[E.shape[1] for E in Es])
    for a in range(k):
        for b in range(k):
            bl = -p*p*Es[a].T @ A @ Es[b]
            if a == b: bl = bl + p*Es[a].T @ A @ Es[a]
            M[off[a]:off[a+1], off[b]:off[b+1]] = bl
    return np.linalg.eigvalsh((M+M.T)/2)[0]

for n in (4, 5, 6):
    for eta in (0.1, 0.02):
        p = (1-eta)/(n-2); pp = (1+eta/2)*p; worst = 9; wa = 9; ctrl = 0; T = 150
        for t in range(T):
            v, B = randB(n, 0.2, t % 2 == 1); m, l = rng.choice(n, 2, replace=False)
            assert B[l, l] >= 0.2/4
            Es = [orthcomp([np.eye(n)[j]], n) for j in range(n) if j not in (l, m)] + [orthcomp([np.eye(n)[m], B[:, l]], n)]
            assert Es[-1].shape[1] == n-2
            A, _ = bestA(Es, pp, n); worst = min(worst, c0(A, Es, p)); wa = min(wa, np.linalg.eigvalsh(A)[0])
            Ec = Es[:-1] + [orthcomp([np.eye(n)[m]], n)]
            Ac, _ = bestA(Ec, pp, n, 300)
            if c0(Ac, Ec, p) <= 1e-9: ctrl += 1
        print(f"n={n} eta={eta}: {T} systems; min c_0 = {worst:.3e} (>0), min eigenvalue of A = {wa:.3e}; control E_m=e_m^perp: form not positive in {ctrl}/{T}")
