"""Diagnosis of the failed run chain_test_v2_failed.py: are the hypotheses of 10.9 satisfied there?
Measures the true directions of X°_{l+1}-X°_l against e_l, and the size of the length force against
the largest force the coupling can give."""
import numpy as np
R, mu, vs, c6 = 1/16., 1e-3, 2e-3, 0.05
for N in (3, 5, 8, 12):
    for k1, k2, ell in ((0.01, 0.1, 80), (0.02, 0.2, 40)):
        a0 = 0.05; astar = min(1.0, 2*np.sin(a0)**2)
        de = c6*k1*astar*vs*np.sqrt(mu)
        al = a0+de*np.arange(N+1)
        X = np.zeros((N+1, 2))
        for l in range(N):
            a = 0.5*(al[l]+al[l+1]); X[l+1] = X[l]+ell*np.array([np.cos(a), np.sin(a)])
        lat = lambda x, k: (np.round((k*x-np.pi)/(2*np.pi))*2*np.pi+np.pi)/k
        D = np.column_stack([lat(X[:, 0], k1), lat(X[:, 1], k2)]); D[0], D[N] = X[0], X[N]
        v = np.diff(D, axis=0); L = np.linalg.norm(v, axis=1)
        same = int(np.sum(L == 0))
        u = v[L > 0]/L[L > 0][:, None]
        ang = np.arctan2(u[:, 1], u[:, 0])
        kink = np.max(np.linalg.norm(np.diff(u, axis=0), axis=1)) if len(u) > 1 else 0.0
        maxforce = 0.316*vs*np.sqrt(mu)*np.array([k1, astar*k2])
        print(f"N={N} k1={k1} ell*k1={ell*k1:.2f} coincident pairs={same} angles of X° steps min/max="
              f"{ang.min():+.3f}/{ang.max():+.3f} (wanted {a0}) length force R*kink={R*kink:.2e} "
              f"allowed R*de={R*de:.1e} max coupling force={maxforce}")
