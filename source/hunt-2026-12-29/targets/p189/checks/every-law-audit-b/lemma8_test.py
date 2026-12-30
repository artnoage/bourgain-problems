# Lemma 8: high precision test of the identities (5.11), (5.12), of the approximate product formula (5.14), (5.15)
# with their stated error bounds, and of the lower bound of |b_i| in Step 6; Bernoulli law.
import mpmath as mp, random, itertools, math
mp.mp.dps = 1200
rnd = random.Random(11)

def A(e, v):
    return mp.matrix([[e-v, -1], [1, 0]])

def prodA(e, w):
    M = mp.eye(2)
    for v in w:
        M = A(e, v)*M
    return M

def norm(v):
    return mp.sqrt(sum(x*x for x in v))

def unit(v):
    return v/norm(v)

def dot(a, b):
    return sum(a[i]*b[i] for i in range(len(a)))

def opnorm(M):
    return mp.svd_r(M, compute_uv=False)[0]

def run(q, r, d, letters, extra=60, lam_close=None):
    B = max(1, max(abs(x) for x in letters)); M0 = mp.mpf(2*B+4)
    lam = [mp.mpf(rnd.uniform(-B-2, B+2)) for _ in range(q)]
    if lam_close is not None:                       # nearly equal energies
        lam = [lam[0]+i*mp.mpf(lam_close) for i in range(q)]
    gg = [mp.mpf(rnd.uniform(-50, 50)) for _ in range(q)]
    beta = [mp.mpf(rnd.choice([-3, -2, -1, 1, 2, 3]))*mp.exp(-rnd.uniform(0, 30)) for _ in range(q)]
    Lc = mp.mpf(rnd.uniform(-1, 1))
    x = [k*(d+1) for k in range(r+2)]; y = x[r+1]; G = y+extra
    w = [None]+[rnd.choice(letters) for _ in range(G)]
    wp = {x[k]: rnd.choice(letters) for k in range(1, r+2)}
    # (G5): force w_y != w'_y
    wp[y] = [v for v in letters if v != w[y]][0]
    def wS(S):
        u = list(w)
        for k in S: u[x[k]] = wp[x[k]]
        return u
    e1 = mp.matrix([1, 0]); e2 = mp.matrix([0, 1])
    def Xval(u):
        tot = Lc; dens = []
        for i in range(q):
            D = prodA(lam[i], u[1:])
            # inverse of an SL2 matrix applied to (0,1)
            up, u0 = -D[0, 1], D[0, 0]
            up, u0 = mp.mpf(up), mp.mpf(u0)
            den = u0+gg[i]*up
            tot += beta[i]*up/den; dens.append(den)
        return tot, dens
    # solution phi_i for z >= y
    phi = []
    for i in range(q):
        D = prodA(lam[i], w[y+1:])
        v = mp.matrix([-D[0, 1], D[0, 0]])           # (phi(y+1), phi(y))
        phi.append(v)
    # quantities a, a*, tau, theta
    a = {}; ast = {}; g1d = {}
    rho = {}; Z = []
    for i in range(q):
        for k in range(1, r+2):
            D = prodA(lam[i], w[x[k-1]+1:x[k]])
            c = mp.matrix([1, -gg[i]]) if k == 1 else e1
            a[i, k] = unit(D*c)
            ast[i, k] = unit(D.T*e1)
            g1d[i, k] = (norm(D*c), norm(D.T*e1), D)
    tau = lambda i, k, v: dot(ast[i, k+1], A(lam[i], v)*a[i, k])
    eta = lambda i, v: mp.matrix([(lam[i]-v)*phi[i][1]-phi[i][0], -phi[i][1]])
    # effective constants of this sample: delta0 and the exponential rate
    ds = []
    for i in range(q):
        ds += [abs(a[i, k][0]) for k in range(1, r+2)]
        ds += [abs(tau(i, k, v)) for k in range(1, r+1) for v in (w[x[k]], wp[x[k]])]
        ds += [abs(phi[i][1])/norm(phi[i])]
        ds += [abs(dot(a[i, r+1], eta(i, v)))/norm(eta(i, v)) for v in (w[y], wp[y])]
    delta0 = min(ds)
    eg = min(min(g1d[i, k][0], g1d[i, k][1]) for i in range(q) for k in range(2, r+2))   # plays the role of e^{g1 d}
    eps1 = (2*M0/delta0)**r*eg**(-2)
    # Z_i
    for i in range(q):
        z = norm(g1d[i, 1][2]*mp.matrix([1, -gg[i]]))
        for k in range(2, r+2):
            D = g1d[i, k][2]
            z *= norm(D*e1)*norm(D.T*e1)/D[0, 0]
        Z.append(z)
    th = [[(tau(i, k, w[x[k]])/tau(i, k, wp[x[k]]))**2 for k in range(1, r+1)] for i in range(q)]
    bcoef = []
    for i in range(q):
        den = Z[i]**2*dot(a[i, r+1], eta(i, w[y]))*dot(a[i, r+1], eta(i, wp[y]))
        for k in range(1, r+1): den *= tau(i, k, w[x[k]])**2
        bcoef.append(beta[i]*phi[i][1]**2/den)
    res = dict(id511=0, id512=0, e514=0, e515=0)
    for S in itertools.chain.from_iterable(itertools.combinations(range(1, r+1), j) for j in range(r+1)):
        u, up = wS(S), wS(S+(r+1,))
        X, dn = Xval(u); Xp, dnp = Xval(up)
        s = mp.mpf(0); model = mp.mpf(0); err = mp.mpf(0)
        for i in range(q):
            U = dot(prodA(lam[i], u[1:y])*mp.matrix([1, -gg[i]]), eta(i, u[y]))
            Up = dot(prodA(lam[i], up[1:y])*mp.matrix([1, -gg[i]]), eta(i, up[y]))
            res['id511'] = max(res['id511'], abs(U-dn[i])/abs(U), abs(Up-dnp[i])/abs(Up))
            s += beta[i]*phi[i][1]**2/(U*Up)
            t = Z[i]*dot(a[i, r+1], eta(i, u[y]))
            for k in range(1, r+1): t *= tau(i, k, u[x[k]])
            res['e514'] = max(res['e514'], abs(U/t-1)/(eps1/delta0))
            pr = mp.mpf(1)
            for k in S: pr *= th[i][k-1]
            model += bcoef[i]*pr; err += abs(bcoef[i])*pr*3*eps1/delta0
        res['id512'] = max(res['id512'], abs((Xp-X)-(wp[y]-w[y])*s)/abs(s))
        res['e515'] = max(res['e515'], abs((Xp-X)-(wp[y]-w[y])*model)/abs(wp[y]-w[y])/err)
    # Step 6 lower bound of |b_i|
    lowb = []
    for i in range(q):
        cn = norm(mp.matrix([1, -gg[i]]))
        lb = abs(beta[i])*phi[i][1]**2/(2*(cn*M0**y*norm(phi[i]))**2)
        lowb.append(abs(bcoef[i]) >= lb)
    return delta0, eps1/delta0, res, all(lowb)

for (q, r, d, letters, close) in [(1, 3, 60, [1, -1], None), (2, 4, 60, [1, -1], None), (3, 4, 80, [1, -1], None), (3, 4, 60, [0, 1], None),
                                  (3, 5, 80, [2, -2], None), (3, 4, 100, [1, -1], '1e-6'), (4, 4, 80, [0, 3], None), (2, 4, 120, [1, -1], '1e-10')]:
    for rep in range(3):
        d0, e, res, lb = run(q, r, d, letters, lam_close=close)
        print('q', q, 'r', r, 'd', d, letters, 'close' if close else '', 'delta0 %.1e' % float(d0), 'eps1/delta0 %.1e' % float(e),
              ' (5.11) rel.err %.0e' % float(res['id511']), ' (5.12) rel.err %.0e' % float(res['id512']),
              ' (5.14) err/bound %.1e' % float(res['e514']), ' (5.15) err/bound %.1e' % float(res['e515']), ' Step 6 bound', lb,
              '' if e <= mp.mpf(1)/12 else '  [eps1/delta0 > 1/12: hypothesis (5.9) not satisfied in this sample]')
