"""Larger orbits: N=5, M=5 (one prime) and N=35, M=3 (two primes), independent uniform phases on the orbit; matrix-free Lanczos."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, itertools, time
TP = 2*np.pi
def build(N, M, Psi, K, h, Xi, p, seed=0, frac=1.0):
    rng = np.random.default_rng(seed)
    n = N**(1+M); st = N//K; nb = n//K
    radix = np.array([N**(M-i) for i in range(1+M)], dtype=np.int64)
    base = np.arange(st*N**M, dtype=np.int64)           # t < st
    dig = np.array(np.unravel_index(base, (N,)*(1+M))).T.astype(np.int64)
    J = np.arange(K); Is, Vs = [], []
    nl = nb*K**M; used = 0
    xiall = (1/np.tan(Psi)).astype(np.float32); zeall = np.tan(Psi).astype(np.float32)
    for v in itertools.product(range(K), repeat=M):
        if frac < 1 and rng.random() > frac: continue
        used += nb
        step = np.array((1,)+v)*st
        idx = np.zeros((nb, K), np.int64)
        for c in range(1+M):
            idx += ((dig[:, c][:, None]+J[None, :]*step[c]) % N)*radix[c]
        xi = xiall[idx]; ze = zeall[idx]
        okx = np.abs(xi).max(1) <= Xi; okz = np.abs(ze).max(1) <= Xi
        def put(kap, E, ok):
            w = np.where(ok, np.maximum(0, 1-np.abs(kap)/h)/h, 0)
            s = np.where(w > 0)[0]
            if len(s):
                EE = E(s); Is.append(idx[s].astype(np.int32)); Vs.append((EE/EE.sum(1, keepdims=True)*np.sqrt(w[s])[:, None]).astype(np.float32))
        put(xi.mean(1), lambda s: 1+xi[s]**2, okx)
        put(ze.mean(1), lambda s: 1+ze[s]**2, okz)
        C0 = xi.mean(1)
        for q in range(1, (K-1)//2+1):
            cr = np.cos(TP*q*J/K).astype(np.float32); ci = np.sin(TP*q*J/K).astype(np.float32)
            a = xi@cr/K; b = -(xi@ci)/K; r = np.hypot(a, b); ca = a/r; sa = b/r
            for sg in (1, -1):
                put(C0-sg*r, lambda s, sg=sg: (1+xi[s]**2)*(1-sg*(cr[None, :]*ca[s][:, None]-ci[None, :]*sa[s][:, None])), okx & (r >= .5))
    I = np.concatenate(Is); V = np.concatenate(Vs); del Is, Vs
    V *= np.float32(np.sqrt(p/used))
    m = len(I); ptr = np.arange(m+1, dtype=np.int64)*K
    return sp.csr_matrix((V.ravel(), I.ravel(), ptr), shape=(m, n))
def smallest(Bs, n, k, tol=1e-6):
    BT = [B.T.tocsr() for B in Bs]
    def A(x):
        x = np.asarray(x, np.float32).ravel(); y = np.zeros(n)
        for B, C in zip(Bs, BT): y += C@(B@x)
        return y*n
    A0 = sla.LinearOperator((n, n), matvec=A, dtype=np.float64)
    lmax = sla.eigsh(A0, k=1, which='LA', tol=1e-3, return_eigenvectors=False)[0]*1.01
    Op = sla.LinearOperator((n, n), matvec=lambda x: lmax*np.asarray(x).ravel()-A(x), dtype=np.float64)
    ev, U = sla.eigsh(Op, k=k, which='LA', tol=tol, ncv=max(40, 4*k), maxiter=300)
    o = np.argsort(-ev); return lmax-ev[o], U[:, o], lmax
def report(label, Bs, n, Psi, k=4):
    t = time.time(); ev, U, lm = smallest(Bs, n, k); s = np.sin(2*Psi)
    c = [abs(U[:, i]@s)/np.linalg.norm(s)/np.linalg.norm(U[:, i]) for i in range(k)]
    print('%s: rows %s, eig %s (max %.3g), corr with sin 2Psi: %s [%.0fs]' % (label, [B.shape[0] for B in Bs], ' '.join('%.4g' % x for x in ev), lm, ' '.join('%.4f' % x for x in c), time.time()-t), flush=True)
if __name__ == '__main__':
    rng = np.random.default_rng(8)
    n = 5**6; Psi = rng.random(n)*TP
    for h in (.1, .03):
        t = time.time(); B = build(5, 5, Psi, 5, h, 30., 1/6); print('build', time.time()-t, flush=True)
        report('N=5 M=5 h=%.2f' % h, [B], n, Psi)
    n = 35**4; Psi = rng.random(n)*TP
    h = .1
    t = time.time(); B5 = build(35, 3, Psi, 5, h, 30., 1/12); print('build 5', time.time()-t, flush=True)
    t = time.time(); B7 = build(35, 3, Psi, 7, h, 30., 1/16); print('build 7', time.time()-t, flush=True)
    report('N=35 M=3 h=.1, primes 5 and 7', [B5, B7], n, Psi)
    report('N=35 M=3 h=.1, prime 7 only   ', [B7], n, Psi)
