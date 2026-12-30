"""Cheap tests of the smaller lemmas of Sections 3 and 4.

 A. Lemma 3.1: Hessian of Psi_gamma(X,Z)=X^{a}Z^{q-a}-type function (concavity constant) -> tested through
    the pointwise inequality used in the proof of (4.4): for phi=S^{q}(f/S)^gamma, |grad| terms.
 B. Lemma 3.6: maximise Psi(A)=log det A - sum p_j' log det(iota_j^T A iota_j), 0<A<=1, and check
    sum p_j' Q_j <= A^{-1}, and positive definiteness of (ii) on Pi E_j.
 C. Lemma 4.6 (b): share of B_V(R) with P>=2R for random non-negative polynomials P(0)=1, |grad P(0)|>=a.
 D. Two-point inequality in Lemma 4.2(a).
"""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(1)

# ---- D
wm = 1e9; wm2 = 1e9
for _ in range(200000):
    p1, p2 = np.exp(rng.normal(size=2)*3); X = rng.normal()*10**rng.uniform(-3, 2)
    val = p1+p2-2*np.sqrt(p1*p2)*np.sin(X)/X
    if abs(X) >= 2: wm = min(wm, val/(.5*(p1+p2)))
    # including the first component |sqrt p1 - sqrt p2|^2
    wm2 = min(wm2, val/(p1*min(1, X*X)))
print("D: min ratio (|X|>=2) to (P1+P2)/2:", round(wm, 4), "(>=1);  min ratio to P1 min(1,X^2):", round(wm2, 4), "(>0)")

# ---- B
def orth(M):
    q, _ = np.linalg.qr(M); return q

def check36(n, Es, p, eta=.02):
    pp = [(1+eta)*x for x in p]
    iot = [orth(E) for E in Es]
    iu = np.tril_indices(n)
    def A_of(v):
        L = np.zeros((n, n)); L[iu] = v
        S = L@L.T
        return S/np.linalg.eigvalsh(S)[-1]          # Psi is increasing along rays (n>sum p dim), so lambda_max=1
    def f(v):
        A = A_of(v); s, ld = np.linalg.slogdet(A)
        return -(ld-sum(q*np.linalg.slogdet(i.T@A@i)[1] for q, i in zip(pp, iot)))
    best = None
    for t in range(4):
        v0 = (np.eye(n)+.3*rng.normal(size=(n, n))*(t > 0))[iu]
        r = minimize(f, v0, method='Nelder-Mead', options=dict(maxiter=40000, maxfev=40000, xatol=1e-9, fatol=1e-13))
        r = minimize(f, r.x, method='BFGS', options=dict(gtol=1e-10))
        if best is None or r.fun < best.fun: best = r
    A = A_of(best.x)
    Qs = [i@np.linalg.inv(i.T@A@i)@i.T for i in iot]
    m1 = np.linalg.eigvalsh(np.linalg.inv(A)-sum(q*Q for q, Q in zip(pp, Qs)))[0]*np.linalg.eigvalsh(A)[0]
    # quadratic form sum p_j xi_j.A xi_j - |sum p_j xi_j|_A^2 on prod E_j
    dims = [i.shape[1] for i in iot]; N = sum(dims); M = np.zeros((N, N)); o = np.cumsum([0]+dims)
    for a in range(len(p)):
        for b in range(len(p)):
            M[o[a]:o[a+1], o[b]:o[b+1]] = (p[a]*(a == b)-p[a]*p[b])*iot[a].T@A@iot[b]
    return A, m1, np.linalg.eigvalsh(M)[0]

print("B: Loomis-Whitney type data (E_j=e_j^perp, p_j=w), plus spanning vectors in general position")
for n, w in [(3, .45), (3, .49), (4, .30), (4, .33)]:
    for t in range(2):
        N = np.eye(n)+(.5*rng.normal(size=(n, n)) if t else 0)
        Es = [np.linalg.svd(N[j:j+1])[2][1:].T for j in range(n)]
        A, m1, m2 = check36(n, Es, [w]*n, eta=.5*(1/(n-1)/w-1))
        print(f"   n={n} w={w}: lambda_min(A)={np.linalg.eigvalsh(A)[0]:.3f}, lowest eigenvalue of A^-1-sum p'Q (scaled) {m1:.1e} (>=0 up to rounding), form (ii) >= {m2:.4f} (>0)")

# ---- C
print("C: Lemma 4.6(b), random non-negative polynomials on R^d, P(0)=1, |grad P(0)|>=a")
for d in (1, 2):
    for a in (.5, .1):
        for R in (10/a**2, 100/a**2, 1000/a**2):
            worst = 1
            for _ in range(4000):
                k = rng.integers(1, 3); deg = rng.integers(1, 4)
                # sum of squares of polynomials
                ex = [(i, j) for i in range(deg+1) for j in range(deg+1-i) if d == 2 or j == 0]
                C = rng.normal(size=(k, len(ex)))*10**(-rng.uniform(0, 6, size=(k, len(ex))))
                zero = ex.index((0, 0)); C /= np.sqrt((C[:, zero]**2).sum())
                g = np.array([2*(C[:, zero]*C[:, ex.index(e)]).sum() for e in ((1, 0), (0, 1)) if e in ex])
                ng = np.linalg.norm(g)
                if ng == 0: continue
                # rescale the variable so that |grad P(0)|=a
                lam = a/ng; C = C*np.array([lam**(i+j) for i, j in ex])
                y = rng.normal(size=(400, d)); y = y/np.linalg.norm(y, axis=1)[:, None]*R*rng.random(400)[:, None]**(1/d)
                V = np.stack([y[:, 0]**i*(y[:, 1]**j if d == 2 else 1) for i, j in ex], 1)
                worst = min(worst, ((V@C.T)**2).sum(1).__ge__(2*R).mean())
            print(f"   d={d} a={a} R={R:.0f}: smallest observed share {worst:.2f} (must be >=3/4 for R>=R(d_0,a))")
