# Check of my second proof of (P3) in Lemma 7.1 (Sylvester's law of inertia instead of Rellich's theorem):
# with N_l(u) = number of eigenvalues < l of A0_{nu,u}:   N_delta(u) <= N_{-delta}(u+tau)   for tau >= 4 delta L^3/c_5, delta <= c_5 L^-3/(2q),
# and hence |{u in [-1,1] : dist(0, spec A0) < delta}| <= 5 L^2 tau.  Includes E = 0, nu = 0 and a profile with a flat band exactly at E.
# Also: an explicit case where (7.2) is false for a wrong eigenvector of a multiple eigenvalue (finding F1).
import numpy as np, itertools
from geom import Shape, nb, CORN
def setup(L, K, C, ks=None):
    sh = Shape(L, ks or {c: K for c in CORN})
    q = len(C)
    s = [np.sign(C[j]*C[(j+1) % q]) for j in range(q)]
    f = np.array([0.5*sum((-1)**i*s[(j+i) % q] for i in range(q)) for j in range(q)])
    V = [x for x in sh.Vo if x != (0, 0)]; ix = {x: i for i, x in enumerate(V)}
    def psi(x, nu, u):
        j = (x[0]+x[1]+1) % q
        return np.exp(-nu*max(abs(x[0]), abs(x[1])))*C[j]*np.exp(u*f[j])
    A = np.zeros((len(V),)*2)
    for x in V:
        for y in nb(x):
            if y in ix: A[ix[x], ix[y]] = 1
    def A0(nu, u):
        return A+np.diag([-sum(psi(y, nu, u) for y in nb(x))/psi(x, nu, u) for x in V])
    F = np.array([f[(x[0]+x[1]+1) % q] for x in V])
    return sh, V, A0, F, q
np.set_printoptions(precision=3)
worst = 0; big = 0
for (L, K), C in itertools.product([(7, 3), (9, 4)], [(1.0, 1.3, -1.0), (1.0, 2.0, 1.0), (0.7, -1.1, 0.9, 1.4, -0.6), (1.0, 1.0, 1.0)]):
    sh, V, A0, F, q = setup(L, K, C)
    k1, k2 = min(map(abs, C))*np.exp(-q/2), max(map(abs, C))*np.exp(q/2)
    c5 = (k1/k2)**2/10
    for nu in (0.0, 0.5, 1.0):
        us = np.linspace(-1, 1, 201)
        ev = np.array([np.linalg.eigvalsh(A0(nu, u)) for u in us])
        d0 = c5*L**-3/(2*q)
        # the rigorous delta is tiny; the same inequality is tested with the actual constant: E(h) >= e_min |h|^2 computed numerically
        emin = 1e9
        for u in us[::20]:
            h = 1e-6; M = A0(nu, u); dM = (A0(nu, u+h)-A0(nu, u-h))/(2*h)
            Q = -(dM+np.diag(F)@M+M@np.diag(F))          # the form E(h) = -(d/du <psi g, A0 psi g>)
            emin = min(emin, np.linalg.eigvalsh((Q+Q.T)/2)[0])
        assert emin >= c5*L**-3
        for delta in (emin/(2*q), emin/(8*q), d0):
            tau = 4*delta/emin
            for i, u in enumerate(us):
                N1 = (np.linalg.eigvalsh(A0(nu, u)) < delta).sum() if i % 10 == 0 else None
                if N1 is None or u+tau > 1: continue
                N2 = (np.linalg.eigvalsh(A0(nu, u+tau)) < -delta).sum()
                worst = max(worst, N1-N2)
                big += 1
        print('L %d K %d C %s nu %.1f: E_min %.2e (bound c_5 L^-3 = %.1e), #cases %d, max(N_delta(u)-N_-delta(u+tau)) = %d' % (L, K, C, nu, emin, c5*L**-3, big, worst), flush=True)
# F1: a multiple eigenvalue whose branches have different slopes
print('F1 demonstration: C = (1,1,1), nu = 0 has b_j = E-4 for all j; look for crossings of two branches')
sh, V, A0, F, q = setup(5, 2, (1.0, 1.3, -1.0))
def branch_gap(u, k): e = np.linalg.eigvalsh(A0(0.0, u)); return e[k+1]-e[k]
best = None
for k in range(len(V)-1):
    us = np.linspace(-0.9, 0.9, 181); g = np.array([branch_gap(u, k) for u in us])
    for i in range(1, 180):
        if g[i] < g[i-1] and g[i] < g[i+1] and g[i] < 0.02:
            a, b = us[i-1], us[i+1]
            for _ in range(80):
                m1, m2 = a+(b-a)*0.382, a+(b-a)*0.618
                if branch_gap(m1, k) < branch_gap(m2, k): b = m2
                else: a = m1
            u = (a+b)/2; gg = branch_gap(u, k)
            if gg < 1e-9:
                h = 1e-6; w, U = np.linalg.eigh(A0(0.0, u)); P = U[:, k:k+2]
                dM = (A0(0.0, u+h)-A0(0.0, u-h))/(2*h)
                sl = np.linalg.eigvalsh(P.T@dM@P)
                if sl[1]-sl[0] > 0.05 and (best is None or sl[1]-sl[0] > best[0]): best = (sl[1]-sl[0], u, w[k], sl)
print('  double eigenvalue at u = %.6f, lambda = %.6f; slopes of the two branches %.4f and %.4f; <h, dA h> for h = the normalized sum of the two branch vectors = %.4f' % (best[1], best[2], best[3][0], best[3][1], best[3].mean()) if best else '  none found')
