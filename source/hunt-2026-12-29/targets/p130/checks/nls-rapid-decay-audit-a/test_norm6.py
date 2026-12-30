"""Test 8: (6), the norm (3.1) of [B] in the class M=3 for the cubic term P = (1/2) int |u|^4 dx (degree 4), with the derivatives with respect
   to ALL parameters v_i, v_i', i <= N, for N = 8,...,40.   kappa_i = K0 exp(-a i).
   Norm of degree 4 with r=1:   sup_k k^3 sum_gamma d_k(gamma) ||P_gamma||_* Pi(gamma)^(-3/2).
   (upper bound: sum over ordered quadruples, as in the majorant)"""
import numpy as np
from nls import W_cos, data
rng = np.random.default_rng(3)
for name, K0, a, V1 in [("V_1 = 0, small", 0.3, 1.0, {}), ("moderate", 1.0, 1.0, {1: 1.0, 2: -1.5, 3: 1.0}), ("large", 3.0, 0.7, {1: 4.0, 2: -5.0, 3: 3.0, 5: 2.0})]:
    out = []
    for N in [8, 12, 20, 30, 40]:
        M = 3*N+20
        W1 = np.zeros((M, M))
        for k, c in V1.items(): W1 += c*W_cos(M, k)
        dWs = [W_cos(M, 2*i) for i in range(1, N+1)]+[W_cos(M, 2*i-1) for i in range(1, N+1)]
        kap = K0*np.exp(-a*np.arange(1, N+1)); kap = np.concatenate([kap, kap])
        rng2 = np.random.default_rng(5); xi = rng2.uniform(-1, 1, 80)
        v = kap*np.concatenate([xi[:N], xi[40:40+N]])
        lam, dlam, U, dU = data(M, N, W1, dWs, v)
        n = 4*M+8; x = np.pi*np.arange(n+1)/n; w = np.full(n+1, np.pi/n); w[0] /= 2; w[-1] /= 2
        S = np.sqrt(2/np.pi)*np.sin(np.outer(x, np.arange(1, M+1)))
        psi = S@U; j = np.arange(1, N+1.)
        pr = (psi[:, :, None]*psi[:, None, :]).reshape(n+1, N*N)
        G = np.abs((pr*w[:, None]).T@pr).reshape(N, N, N, N)
        val = G.copy(); D = np.zeros_like(G)
        for i in range(2*N):
            dpsi = S@dU[:, :, i]
            dp = (dpsi[:, :, None]*psi[:, None, :]+psi[:, :, None]*dpsi[:, None, :]).reshape(n+1, N*N)
            X = ((dp*w[:, None]).T@pr).reshape(N, N, N, N)
            D += np.abs(X+X.transpose(2, 3, 0, 1))
        wt = j**-1.5
        f = lambda A: (np.einsum('kabc,a,b,c->k', A, wt, wt, wt)*j**1.5)
        out.append((N, f(val).max(), f(D).max(), f(val+D).argmax()+1))
    print(name)
    for (N, x1, x2, k) in out: print(f"   N={N:3d}: sup over k: value part {x1:.3f}, derivative part {x2:.3f}   (maximum of the sum at k={k})")
# V = 0, value part, exact coefficients: int psi_a psi_b psi_c psi_d = (1/2pi) sum_{s} s2 s3 s4 1[a+s2 b+s3 c+s4 d=0]; N up to 3200
print("V=0, exact coefficients, value part:")
for N in [40, 100, 400, 1600, 3200]:
    j = np.arange(1, N+1.); wt = np.concatenate([[0], j**-1.5])
    a = np.arange(1, N+1)[:, None]; b = np.arange(1, N+1)[None, :]
    best = 0; kb = 0
    ks = sorted(set([1, 2, 3, 5, 8, 12, 20]+[int(N*t) for t in np.linspace(.02, 1, 40)]))
    for k in ks:
        if k < 1: continue
        tot = 0.0
        # |G| <= number of sign patterns; patterns c = +-k+-a+-b
        cnt = {}
        for s1 in (1, -1):
            for s2 in (1, -1):
                for s3 in (1, -1):
                    c = s1*k+s2*a+s3*b
                    ok = (c >= 1) & (c <= N)
                    tot += (np.where(ok, wt[np.clip(c, 0, N)], 0)*wt[a]*wt[b]).sum()
        val = k**1.5*tot/(2*np.pi)
        if val > best: best, kb = val, k
    print(f"   N={N}: sup_k (upper bound) {best:.3f} at k={kb}")
