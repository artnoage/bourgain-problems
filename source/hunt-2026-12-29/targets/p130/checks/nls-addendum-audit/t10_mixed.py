"""(ND) with V_1=0 (symmetric!), only finitely many kappa_i'>0:
at V=(n pi^2/8) cos x, n odd with r factorisations n=ab (a<b), the kernel of 1+E(V)^T has dimension >= r (Remark 2),
so with m<r random odd coefficients (ND) must fail."""
import numpy as np, common as cm
print([f for f in dir(cm) if not f.startswith('_')])
A_ = 900; N = 420
for n in (3, 15, 45, 105):
    pairs = [(a, n // a) for a in range(1, n + 1, 2) if n % a == 0 and a < n // a]
    t = n * np.pi ** 2 / 8
    l, U = cm.eig(cm.cos_integrals_numeric(lambda x: t * np.cos(x), 2 * A_, breaks=(np.pi / 2,)), A_)
    B, Bp = cm.split(cm.Bmat(U, N, 2 * N + 1), N)
    s = np.linalg.svd(B, compute_uv=False)[::-1]
    print('n=%d t=%.4f pairs %s  smallest s.v. of 1+E: %s' % (n, t, pairs, ' '.join('%.1e' % x for x in s[:6])))
    for m in range(1, len(pairs) + 2):
        s = np.linalg.svd(np.hstack([B, Bp[:, :m]]).T, compute_uv=False)[::-1]
        print('    with the first %d odd coefficients: smallest s.v. of c->((1+E^T)c,(B\'^T c)_{i<=%d}): %s' % (m, m, ' '.join('%.1e' % x for x in s[:6])))
