"""Test 5': (5) of ADDENDUM-NLS-RAPID-DECAY.md with truncation parameters which are large enough.
   kappa_i = kappa_i' = K0*exp(-a i), V_1 a fixed trigonometric polynomial; N = 260 modes, basis of size M = 420; only the first
   I = 40 parameters v_i, v_i' are moved (the others have kappa_i < 1e-17), but the derivatives with respect to ALL v_i, v_i', i <= N, are used.
   For J_* = 2,...,128:  e, e' chosen as in Lemma 3 of [B'] (minimal l2-solution of the J_* equations, e_i = eps_i for i > J_*, e_i' = 0 for i > J_*).
   Reported: worst residual at the centre and worst residual at another point of the box of half-side 2^-m0' around the centre."""
import numpy as np
from nls import W_cos, eig
rng = np.random.default_rng(17)
N = 260; M = 420
j = np.arange(1, N+1)
aa = np.arange(1, M+1)

def pairs(U):
    """B[j,i] = <psi_j, -2cos(2ix) psi_j>, Bp[j,i] = <psi_j,-2cos((2i-1)x) psi_j>, all i <= N, via autocorrelation of the coefficient vectors"""
    n = 4*M+4
    B = np.zeros((N, N)); Bp = np.zeros((N, N))
    for jj in range(N):
        u = U[:, jj]
        conv = np.convolve(u, u)                      # index a+b-2 -> sum u_a u_b
        corr = np.correlate(u, u, mode='full')        # index M-1+k -> sum_a u_a u_{a+k}
        k2 = 2*j; k1 = 2*j-1
        def val(k):
            s = np.zeros(len(k))
            ok = (k-2 >= 0) & (k-2 < len(conv)); s[ok] += conv[k[ok]-2]
            ok = k < M; s[ok] -= 2*corr[M-1+k[ok]]
            return s
        B[jj] = val(k2); Bp[jj] = val(k1)
    return B, Bp

def choose(B, Bp, eps, Js):
    Em = B-np.eye(N)
    epp = np.where(j > Js, eps, 0.0)
    r = (eps-Em@epp)[:Js]
    X = np.hstack([np.eye(N)+Em, Bp])[:Js]
    X = np.hstack([X[:, :Js], X[:, N:N+Js]])          # only the parameters with i <= J_*
    sol = np.linalg.lstsq(X, r, rcond=None)[0]
    e = epp.copy(); ep = np.zeros(N)
    e[:Js] = sol[:Js]; ep[:Js] = sol[Js:]
    return e, ep

for name, K0, a, V1 in [("moderate", 1.0, 1.0, {1: 1.0, 2: -1.5, 3: 1.0}), ("large", 3.0, 0.7, {1: 4.0, 2: -5.0, 3: 3.0, 5: 2.0})]:
    kap = K0*np.exp(-a*j.astype(float))
    I = 40
    W1 = np.zeros((M, M))
    for k, c in V1.items(): W1 += c*W_cos(M, k)
    def lamB(v, vp):
        W = W1.copy()
        for i in range(1, I+1): W += v[i-1]*W_cos(M, 2*i)+vp[i-1]*W_cos(M, 2*i-1)
        lam, U = eig(M, W)
        return (lam[:N],)+pairs(U)
    centre = [(kap[:I]*rng.uniform(-1, 1, I), kap[:I]*rng.uniform(-1, 1, I)) for _ in range(3)]
    centre.append((kap[:I]*rng.choice([-1, 1], I), kap[:I]*rng.choice([-1, 1], I)))
    data = []
    for v, vp in centre:
        side = 2.0**-6
        v2 = np.clip(v+side*rng.choice([-1, 1], I), -kap[:I], kap[:I]); vp2 = np.clip(vp+side*rng.choice([-1, 1], I), -kap[:I], kap[:I])
        data.append((lamB(v, vp), lamB(v2, vp2)))
    C1 = max(np.abs(d[0][0]-j**2).max() for d in data)
    nE = max((np.abs(d[0][1]-np.eye(N)).sum(1)+np.abs(d[0][2]).sum(1)).max() for d in data)
    tail = [max((np.abs(d[0][1]-np.eye(N)).sum(1)+np.abs(d[0][2]).sum(1))[J:].max() for d in data) for J in (8, 32, 128)]
    print(f"{name}: sup|lambda_j-j^2| = {C1:.2f}, max row sum of (E,E') = {nE:.2f}, the same for j>8, 32, 128: {np.round(tail,3)}")
    for Js in [2, 4, 8, 16, 32, 64, 128]:
        w0 = w1 = big = 0.0
        for (d0, d1) in data:
            for t in range(120):
                eps = rng.choice([-1, 0, 1], N).astype(float)
                if t < 40: eps[Js:] = rng.choice([-1, 1], N-Js)
                e, ep = choose(d0[1], d0[2], eps, Js)
                w0 = max(w0, np.abs(d0[1]@e+d0[2]@ep-eps).max())
                w1 = max(w1, np.abs(d1[1]@e+d1[2]@ep-eps).max())
                big = max(big, np.abs(e).max(), np.abs(ep).max())
        print(f"   J_*={Js:4d}: residual at the centre {w0:.4f}, in the box {w1:.4f}, max(|e_i|,|e_i'|) = {big:.2f}")
