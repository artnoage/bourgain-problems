"""Numerical check of the algebra of Appendix A in the almost periodic model (integral -> mean value, spectra = finite sets of
integer points zeta=(xi,eta) with |xi-b|<=A/2, |eta-|xi|^2|<=A/2).  All identities (A.1)-(A.4), Lemma A.2 are tested."""
import numpy as np, itertools
from collections import defaultdict
rng = np.random.default_rng(1)


def cap(b, A):
    pts = []
    r = int(np.ceil(A/2)) + 1
    for dx in range(-r, r+1):
        for dy in range(-r, r+1):
            xi = (int(round(b[0])) + dx, int(round(b[1])) + dy)
            if (xi[0]-b[0])**2 + (xi[1]-b[1])**2 <= (A/2)**2 + 1e-12:
                m = xi[0]**2 + xi[1]**2
                for e in range(-int(A//2), int(A//2)+1):
                    pts.append((xi[0], xi[1], m+e))
    return pts


def corr(g1, g2):
    """Fourier coefficients of g1*conj(g2)"""
    u = defaultdict(complex)
    for z1, c1 in g1.items():
        for z2, c2 in g2.items():
            u[(z1[0]-z2[0], z1[1]-z2[1], z1[2]-z2[2])] += c1*np.conj(c2)
    return u


def run(B, A, seed):
    rng = np.random.default_rng(seed)
    N = len(B)
    g = []
    for b in B:
        pts = cap(b, A)
        k = min(len(pts), rng.integers(1, 6))
        sel = [pts[i] for i in rng.choice(len(pts), k, replace=False)]
        d = {z: rng.normal()+1j*rng.normal() for z in sel}
        u = corr(d, d)
        n4 = sum(abs(v)**2 for v in u.values())**0.25
        g.append({z: c/n4 for z, c in d.items()})
    u = [[corr(g[i], g[j]) for j in range(N)] for i in range(N)]
    q = rng.random(N); q /= q.sum()
    B = np.array(B, float)

    def ip(a, b_):
        return sum(v*np.conj(b_[z]) for z, v in a.items() if z in b_)

    G = np.zeros((N,)*4)
    for i, j, k, l in itertools.product(range(N), repeat=4):
        G[i, j, k, l] = ip(u[i][j], u[k][l]).real

    def F(qq):
        s = np.sqrt(qq)
        return np.einsum('i,j,k,l,ijkl->', s, s, s, s, G)

    xs = B - q@B
    V = (q*(xs**2).sum(1)).sum()
    # second derivative numerically
    h = 1e-3
    DF = 0
    for nu in range(2):
        f = lambda s: F(q*(1+s*xs[:, nu]))
        hh = h/max(1, np.abs(xs).max())
        DF += (-f(2*hh)+16*f(hh)-30*f(0)+16*f(-hh)-f(-2*hh))/(12*hh**2)

    def Sh(z):
        hh = np.array(z[:2], float)
        n = np.array([0., 1.]) if np.allclose(hh, 0) else np.array([-hh[1], hh[0]])/np.linalg.norm(hh)
        return np.eye(2) - 2*np.outer(n, n), n

    sq = np.sqrt(q)
    T1 = np.zeros((N,)*4)
    for i, j, k, l in itertools.product(range(N), repeat=4):
        t = 0
        for z, v in u[i][j].items():
            if z in u[k][l]:
                S, _ = Sh(z)
                t += (v*np.conj(u[k][l][z])).real*(xs[i]@S@xs[l])
        T1[i, j, k, l] = t
    U = defaultdict(complex); W = defaultdict(complex)
    for i in range(N):
        for j in range(N):
            for z, v in u[i][j].items():
                _, n = Sh(z)
                U[z] += sq[i]*sq[j]*(n@xs[i])*v
                W[z] += sq[i]*sq[j]*(n@xs[j])*v
    UW = sum(U[z]*np.conj(W[z]) for z in U).real
    UmW = sum(abs(U[z]-W[z])**2 for z in U)
    UpW = sum(abs(U[z]+W[z])**2 for z in U)
    w = np.einsum('i,j,k,l->ijkl', sq, sq, sq, sq)
    dd = B[:, None, None, None, :] - B[None, :, None, None, :] - B[None, None, :, None, :] + B[None, None, None, :, :]
    last = 0.25*(w*G*(dd**2).sum(-1)).sum()
    Tsym = T1 + T1.transpose(0, 2, 1, 3)
    rhs = (w*Tsym).sum() + 4*UW - last
    lhs2 = 2*np.einsum('ijkl,ijkl,ia,la->', w, G, xs, xs) - last
    # geometry set
    supp = [set(gi) for gi in g]
    Gset = np.zeros((N,)*4, bool)
    for i, j, k, l in itertools.product(range(N), repeat=4):
        Gset[i, j, k, l] = len(set(u[i][j]) & set(u[k][l])) > 0 or len(set(u[i][k]) & set(u[j][l])) > 0
    lower = -(w*np.abs(Tsym))[Gset].sum() - 2*A*A*w[Gset].sum()
    # Lemma A.2 constant
    cst = 0
    for i, j, k, l in zip(*np.nonzero(Gset)):
        d, dp, e, ep = (np.linalg.norm(B[a]-B[b]) for a, b in ((i, j), (k, l), (i, k), (j, l)))
        if max(d, dp) >= max(e, ep):
            r = max(e, ep)
            bound = A*((r <= 4*A) + 1/(1+d))*np.linalg.norm(xs[i])*np.linalg.norm(xs[l])
            if bound > 1e-12:
                cst = max(cst, abs(Tsym[i, j, k, l])/bound)
    return dict(DF=DF, rhs=rhs, lhs2=lhs2, UW=4*UW, UW2=UpW-UmW, UmW=UmW, A2w=A*A*w[Gset].sum(), lower=lower,
                F=F(q), sumw=w[Gset].sum(), V=V, cstA2=cst, absGmax=np.abs(G).max(), sym=np.abs(G-G.transpose(1, 0, 3, 2)).max(),
                sym2=np.abs(G-G.transpose(0, 2, 1, 3)).max())


A = 2.0
confs = {
    'grid3x3 step1': [(i, j) for i in range(3) for j in range(3)],
    'grid3x3 step3': [(3*i, 3*j) for i in range(3) for j in range(3)],
    'rectangle long': [(0, 0), (12, 0), (0, 5), (12, 5), (12, 6), (0, 6), (6, 0), (6, 5)],
    'tilted': [(0, 0), (6, 8), (-4, 3), (2, 11), (10, 5), (3, 4), (-1, 7)],
    'line': [(k, 0) for k in range(8)],
}
bad = 0
for name, B in confs.items():
    for seed in range(4):
        r = run(B, A, seed)
        e1 = abs(r['DF']-r['rhs'])/(1+abs(r['DF']))
        e2 = abs(r['DF']-r['lhs2'])/(1+abs(r['DF']))
        e3 = abs(r['UW']-r['UW2'])/(1+abs(r['UW']))
        c1 = r['UmW'] <= r['A2w']+1e-9
        c2 = r['DF'] >= r['lower']-1e-6
        good = e1 < 1e-5 and e2 < 1e-5 and e3 < 1e-9 and c1 and c2 and r['absGmax'] <= 1+1e-9 and r['sym'] < 1e-9 and r['sym2'] < 1e-9
        bad += (not good)
        print(f"{name:16s} seed {seed}: DF={r['DF']:9.4f} formula={r['rhs']:9.4f} |U-W|^2={r['UmW']:7.3f}<= {r['A2w']:8.3f} lower={r['lower']:9.2f} "
              f"F={r['F']:6.3f}<= {r['sumw']:6.2f} V={r['V']:7.2f} const(A.2)={r['cstA2']:.3f} ok={good}")
print('number of failures', bad)
