"""Section 5: the form belonging to N(eta) on an orbit of H(N,M), all r-lines, independent uniform phases Psi on the orbit
(model of ideal gadgets).  L2 version: sum_{r,sigma} p_r avg_l w_sigma(l) [ sum_j E_j eta_j / sum_j E_j ]^2."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, itertools, time
rng = np.random.default_rng(3)
TP = 2*np.pi

def build(N, M, Psi, primes, h, Xi):
    """returns list of (r, typ, rows sparse, weights, |lines|). Points indexed by (t,y) in (Z/N)^{1+M}, index = mixed radix."""
    dims = (N,)*(1+M); n = N**(1+M)
    pts = np.array(np.unravel_index(np.arange(n), dims)).T.astype(np.int32)
    out = []
    for K in primes:
        st = N//K
        # base points of the lines: t in {0..st-1} representatives mod st  -> every line has exactly one point with t0 < st ... (t mod st fixed)
        base = np.where(pts[:, 0] < st)[0]
        J = np.arange(K)
        rows = {}
        for v in itertools.product(range(K), repeat=M):
            step = np.array((1,)+v)*st
            P = (pts[base][:, None, :]+J[None, :, None]*step[None, None, :]) % N
            idx = np.ravel_multi_index(np.moveaxis(P, 2, 0), dims)     # nb x K
            om = Psi[idx]
            xi = 1/np.tan(om); ze = np.tan(om)
            def put(name, kap, E, ok):
                w = np.where(ok, np.maximum(0, 1-np.abs(kap)/h)/h, 0)
                s = np.where(w > 0)[0]
                if len(s): rows.setdefault(name, []).append((idx[s], E[s], w[s]))
            put('cot1', xi.mean(1), 1+xi**2, np.abs(xi).max(1) <= Xi)
            put('tan1', ze.mean(1), 1+ze**2, np.abs(ze).max(1) <= Xi)
            C0 = xi.mean(1); okx = np.abs(xi).max(1) <= Xi
            for q in range(1, (K-1)//2+1):
                ph = np.exp(-1j*TP*q*J/K); Cq = xi@ph/K; a = np.abs(Cq); g = Cq/a
                c = np.real(g[:, None]*np.conj(ph)[None, :])
                for s in (1, -1): put((q, s), C0-s*a, (1+xi**2)*(1-s*c), okx & (a >= .5))
        nl = len(base)*K**M
        for name, L in rows.items():
            I = np.concatenate([x[0] for x in L]); E = np.concatenate([x[1] for x in L]); w = np.concatenate([x[2] for x in L])
            out.append((K, name, I, E, w, nl))
    return n, out

def form(n, out, R, use=None, normalise=True):
    blocks = []
    for (K, name, I, E, w, nl) in out:
        if use is not None and name not in use: continue
        p = 1/(R*(K+1))
        V = E/E.sum(1, keepdims=True) if normalise else E/K
        r = np.repeat(np.arange(len(I)), K)
        blocks.append(sp.csr_matrix(((V*np.sqrt(p*w/nl)[:, None]).ravel(), (r, I.ravel())), shape=(len(I), n)))
    B = sp.vstack(blocks).tocsr()
    return B  # quadratic form |B eta|^2, to be compared with avg eta^2 = |eta|^2/n

def smallest(B, n, k=4):
    A = (B.T@B).tocsr()*n
    lmax = sla.eigsh(A, k=1, which='LA', return_eigenvectors=False)[0]
    if n <= 4000:
        ev, U = np.linalg.eigh(A.toarray()); return ev[:k], U[:, :k], lmax
    Op = sla.LinearOperator((n, n), matvec=lambda x: lmax*x-A@x)
    ev, U = sla.eigsh(Op, k=k, which='LA', tol=1e-7, ncv=60, maxiter=5000)
    o = np.argsort(-ev); return lmax-ev[o], U[:, o], lmax

if __name__ == '__main__':
    cases = [(5, 3, (5,)), (5, 4, (5,)), (7, 3, (7,)), (35, 1, (5, 7)), (35, 2, (5, 7))]
    for (N, M, pr) in cases:
        for h in (.1, .03):
            if (N, M, h) == (35, 1, .03): continue
            t = time.time()
            n = N**(1+M); Psi = rng.random(n)*TP
            n, out = build(N, M, Psi, pr, h, 30.)
            B = form(n, out, len(pr))
            ev, U, lmax = smallest(B, n)
            s = np.sin(2*Psi)
            c = abs(U[:, 0]@s)/np.linalg.norm(s)/np.linalg.norm(U[:, 0])
            print('N=%d M=%d |O|=%d h=%.2f lines used %d: eig %s (max %.3g) corr(1st, sin 2Psi) = %.6f  [%.0fs]' % (N, M, n, h, B.shape[0], ' '.join('%.4g' % x for x in ev), lmax, c, time.time()-t), flush=True)
            if (N, M) == (35, 2):  # one prime only: the kernel must be all functions lambda_r(x) sin 2Psi with lambda_r invariant under H_r
                B5 = form(n, [o for o in out if o[0] == 5], 1); ev5, U5, _ = smallest(B5, n, 6)
                print('    only K=5 lines: smallest eig', ' '.join('%.3g' % x for x in ev5), flush=True)
