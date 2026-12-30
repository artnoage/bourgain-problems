"""Lattice test of Sections 5-7 (identities 6.1-6.3, vanishing row e, Lemma 6.2 for hostile exteriors, (7.5)-type arc lengths)
on a true cell in a strip: C = box |y|_inf<=3 without corners, I = box ell, ring Z = Y1 u Y2, strip width 2*ell+9.
E=0 and background potential 5 (formulas do not care about the design set)."""
import numpy as np, sys
rng = np.random.default_rng(7)
E = 0.0
R0 = 3
def inC(a, b): return max(abs(a), abs(b)) <= R0 and not (abs(a) == R0 and abs(b) == R0)

def lattice(cols, rows, periodic_rows):
    idx = {}
    for a in cols:
        for b in rows: idx[(a, b)] = len(idx)
    n = len(idx); A = np.zeros((n, n))
    B = len(rows)
    for (a, b), i in idx.items():
        for da, db in ((1, 0), (0, 1)):
            c = (a+da, b+db)
            if periodic_rows and c not in idx and db == 1: c = (a, rows[0])
            if c in idx: j = idx[c]; A[i, j] = A[j, i] = 1
    return idx, A

def build(ell, seed=0):
    r = np.random.default_rng(seed)
    C = [(a, b) for a in range(-R0, R0+1) for b in range(-R0, R0+1) if inC(a, b)]
    C.sort(key=lambda s: (s != (0, 0), s != (1, 0), abs(s[0])+abs(s[1]), s))   # root first, e second
    phi0 = np.array([r.choice([-1, 1])*np.exp(-0.5*(abs(a)+abs(b)))*r.uniform(0.7, 1.3) for a, b in C]); phi0 /= phi0[0]
    Vb = {}
    def V0(s): return 5.0 if (s[0]+s[1]) % 2 == 0 else 5.5
    I = [(a, b) for a in range(-ell, ell+1) for b in range(-ell, ell+1)]
    Vflat = {s: V0(s)+r.uniform(-0.05, 0.05) for s in I if not inC(*s)}
    # Z^sharp from a large box
    L = ell+12
    idx, A = lattice(list(range(-L, L+1)), list(range(-L, L+1)), False)
    out = [s for s in idx if not inC(*s)]
    io = [idx[s] for s in out]; ic = [idx[s] for s in C]
    Vsh = np.array([Vflat.get(s, V0(s)) for s in out])
    Hs = A[np.ix_(io, io)]+np.diag(Vsh-E)
    X = np.linalg.solve(Hs, A[np.ix_(io, ic)])
    Zsh = E*np.eye(len(C))-A[np.ix_(ic, ic)]+A[np.ix_(ic, io)]@X
    psi = {s: -X[k] for k, s in enumerate(out)}
    return C, phi0, Vflat, Zsh, V0, psi

def exterior_entries(sites, r, mode):
    """returns complex entries (V-E-i sigma) for exterior sites"""
    n = len(sites)
    if mode == 'real': return r.standard_cauchy(n)*3+0j
    if mode == 'ports': return r.standard_cauchy(n)*3-1j*np.where(r.random(n) < 0.3, 10**r.uniform(-6, 1, n), 0)
    if mode == 'band': return r.uniform(-1, 1, n)+0j
    if mode == 'huge': return r.normal(size=n)*1e6-1j*np.where(r.random(n) < 0.2, 1e3, 0)
    if mode == 'zero': return np.zeros(n)-1j*np.where(r.random(n) < 0.05, 1e-6, 0)

if __name__ == '__main__':
    w = 0.02; v2 = 5.1; z = v2-1j*w
    for ell in (5, 6, 7, 8, 9):
        C, phi0, Vflat, Zsh, V0, psi = build(ell)
        W = 2*ell+9
        lo = -(ell+4); rows = list(range(lo, lo+W)); cols = list(range(lo-2, lo+W+2))
        idx, A = lattice(cols, rows, True)
        n = len(idx)
        def ring(s):
            a, b = abs(s[0]), abs(s[1])
            if max(a, b) <= ell: return False
            d1 = (max(a, b) == ell+1 and min(a, b) <= ell)
            d2 = (max(a, b) == ell+2 and min(a, b) <= ell) or (a == ell+1 and b == ell+1)
            return d1 or d2
        Zs = [s for s in idx if ring(s)]
        assert len(Zs) == 16*ell+12
        cell = set(Zs) | set((a, b) for a in range(-ell, ell+1) for b in range(-ell, ell+1))
        ext = [s for s in idx if s not in cell]
        ic = [idx[s] for s in C]; iZ = [idx[s] for s in Zs]; ie = [idx[s] for s in ext]
        ifl = [idx[s] for s in Vflat]
        # base diagonal
        worst = 0; errs = dict(rowe=0, im=0, q=0, xinv=0, X=0, u=0)
        bound = None
        # r^b of Lemma 6.2 (independent of exterior)
        ps = np.zeros((n, len(C)))
        for s, vec in psi.items():
            if s in cell and (max(abs(s[0]), abs(s[1])) <= ell or (max(abs(s[0]), abs(s[1])) == ell+1 and min(abs(s[0]), abs(s[1])) <= ell)):
                ps[idx[s]] = vec
        out = np.array([i for i in range(n) if i not in set(ic)])
        for trial in range(60):
            mode = ['real', 'ports', 'band', 'huge', 'zero'][trial % 5]
            d = np.zeros(n, complex)
            d[ifl] = np.array(list(Vflat.values()))-E
            d[iZ] = z-E
            d[ie] = exterior_entries(ext, rng, mode)
            Lm = A+np.diag(d)
            Go = np.linalg.inv(Lm[np.ix_(out, out)])
            AoC = A[np.ix_(out, ic)]
            GA = Go@AoC
            ZC = E*np.eye(len(C))-A[np.ix_(ic, ic)]+AoC.T@GA
            Xi = ZC-Zsh
            kap = -GA            # rows: kappa_j^T
            worst = max(worst, np.linalg.norm(Xi, 2))
            errs['rowe'] = max(errs['rowe'], np.abs(Xi[1]).max(), np.abs(kap[:, 1]).max())
            sg = -d[out].imag
            errs['im'] = max(errs['im'], np.abs(Xi.imag-(kap.conj().T*sg@kap).real).max()/np.linalg.norm(Xi))
            if bound is None:
                rb = Lm[np.ix_(out, out)]@ps[out]+AoC
                pos = {i: k for k, i in enumerate(out)}
                off = [k for k, i in enumerate(out) if i not in set(iZ)]
                supp = np.abs(rb[off]).max()
                nr = np.linalg.norm(rb, axis=0).max()
                bound = nr**2/w*1.0+np.abs(rb.T@ps[out]).max(); suppo = supp
        print('ell', ell, 'sup|Xi_base| = %.3e' % worst, ' entrywise bound of Lemma 6.2 = %.3e' % bound, ' supp r^b in Z:', suppo < 1e-12,
              ' row e:', '%.1e' % errs['rowe'], ' ImXi:', '%.1e' % errs['im'])
