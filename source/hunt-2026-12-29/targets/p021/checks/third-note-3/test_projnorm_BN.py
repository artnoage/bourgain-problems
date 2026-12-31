"""Minimal norm of a projection of H^infty (discretised) and of C(T) (discretised) onto K_theta^infty, theta = z*B_N.
Convex programme, using equivariance under rotation by N-th roots of unity.
"""
import numpy as np, cvxpy as cp, time, sys

def sol(pr):
    try:
        pr.solve(solver=cp.CLARABEL)
    except Exception as e:
        try:
            pr.solve(solver=cp.CLARABEL, tol_gap_abs=1e-6, tol_gap_rel=1e-6, tol_feas=1e-6, max_iter=400, static_regularization_constant=1e-7)
        except Exception as e2:
            pr.solve(solver=cp.SCS, eps=1e-5, max_iters=20000)
def run(N, p, solver=cp.CLARABEL, pz=None):
    ng = N*p
    u = np.exp(2j*np.pi*np.arange(ng)/ng)
    if pz is None: pz = p
    zeta = np.exp(2j*np.pi*(np.arange(pz)/pz)/N)     # one period
    f = lambda m, z: (z**m/(1-0.5*z**N)) if m < N else (z**N-0.5)/(1-0.5*z**N)
    idx = np.arange(ng) % p             # class of u_b under rotation: u^N depends on b mod p
    F = np.array([[f(m, z) for m in range(N+1)] for z in zeta])        # pz x (N+1)
    Fu = np.array([f(m, u) for m in range(N+1)])                       # (N+1) x ng
    mj = np.array([m % N for m in range(N+1)])
    # G_j(u_b) = u_b^{-m_j} g_j[b mod p]
    g = cp.Variable((N+1, p), complex=True)
    cons = []
    for i in range(N+1):
        for j in range(N+1):
            if mj[i] == mj[j]:
                # mean_b f_i(u_b) u_b^{-m_j} g_j[b mod p] = delta
                w = Fu[i]*u**(-mj[j])/ng
                ww = np.array([w[idx == c].sum() for c in range(p)])
                cons.append(ww@g[j, :] == (1.0 if i == j else 0.0))
    D1 = ng//2-1
    V = np.array([u**m for m in range(1, D1+1)])   # D1 x ng
    t = cp.Variable()
    res = {}
    # kernel rows as affine functions
    rows = []
    for a in range(pz):
        # sum_j f_j(zeta_a) u^{-m_j} g_j[idx]
        expr = 0
        A = np.zeros((ng, (N+1)*p), dtype=complex)
        for j in range(N+1):
            A[np.arange(ng), j*p+idx] += F[a, j]*u**(-mj[j])
        rows.append(A)
    gv = cp.reshape(g, ((N+1)*p,), order='C')
    # C(T): norm = max_a mean |row|
    c1 = cons + [cp.sum(cp.abs(rows[a]@gv))/ng <= t for a in range(pz)]
    pr = cp.Problem(cp.Minimize(t), c1); sol(pr)
    res['C(T)'] = t.value
    s = cp.Variable((pz, D1), complex=True)
    # the H^1_0-part must annihilate K_theta exactly (otherwise aliasing is exploited)
    FV = Fu@V.T/ng                       # (N+1) x D1
    c2 = cons + [cp.sum(cp.abs(rows[a]@gv + V.T@s[a, :]))/ng <= t for a in range(pz)] + [FV@s[a, :] == 0 for a in range(pz)]
    pr = cp.Problem(cp.Minimize(t), c2); sol(pr)
    res['H^inf'] = t.value
    # natural projection
    th = lambda z: z*(z**N-0.5)/(1-0.5*z**N)
    best = 0; best2 = 0
    for a in range(pz):
        z = zeta[a]*np.exp(1j*1e-9)
        k = np.conj((1-np.conj(th(z))*th(u))/(1-np.conj(z)*u))
        best2 = max(best2, np.abs(k).mean())
        sv = cp.Variable(D1, complex=True)
        q = cp.Problem(cp.Minimize(cp.sum(cp.abs(k+V.T@sv))/ng), [FV@sv == 0]); sol(q)
        best = max(best, q.value)
    res['nat H'] = best; res['nat C'] = best2
    return res

if __name__ == "__main__":
    for N, p in [(1, 24), (2, 16), (4, 16), (8, 12), (16, 12), (32, 8)]:
        t0 = time.time()
        r = run(N, p)
        lnum = N*(1-0.5**(2/N))*np.log(np.e/(1-0.5**(2/N))) + 1
        print(f"N={N:3d} p={p}: min norm from C(T) {r['C(T)']:.4f}, from H^inf {r['H^inf']:.4f}; natural projection on H^inf {r['nat H']:.4f}, on C(T) {r['nat C']:.4f}; (L)-sum at w=0: {lnum:.3f}; time {time.time()-t0:.1f}", flush=True)
