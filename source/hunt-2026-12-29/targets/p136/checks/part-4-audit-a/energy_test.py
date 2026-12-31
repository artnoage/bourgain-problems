"""
Independent test of (20.7), of the formula for d/dt (W + eta E4 + eta^2 E6) and of (20.8).
A Galerkin system on a finite set of modes of Z^2 (a finite dimensional Hamiltonian system of the
form (20.1), in which all identities of 20.2 hold exactly).
 - G with (DC): omega = n1^2 + th n1 n2 + th^2 n2^2, th = 2^(1/3)
 - cluster-constant weights for an ARTIFICIAL partition into clusters (pairs/triples), g != 0 etc.
 - H4 with lambda; F6: random complex coefficients (dense), F8: random sparse
Everything in double precision; brackets are computed from gradients, not from formulas.
"""
import numpy as np, numba as nb, itertools, sys, time

th = 2.0 ** (1 / 3)
def om(n):
    return n[0] ** 2 + th * n[0] * n[1] + th ** 2 * n[1] ** 2

@nb.njit(cache=True)
def value_grad(N, M, c, v, gv, gb):
    """returns P(v)=sum c prod v_N prod conj v_M; adds dP/dv to gv, dP/dvbar to gb"""
    K, j = N.shape
    tot = 0j
    vb = np.conj(v)
    for k in range(K):
        ck = c[k]
        if ck == 0: continue
        # prefix/suffix products over 2j factors
        pre = np.ones(2 * j + 1, dtype=np.complex128)
        for a in range(j): pre[a + 1] = pre[a] * v[N[k, a]]
        for a in range(j): pre[j + a + 1] = pre[j + a] * vb[M[k, a]]
        suf = 1.0 + 0j
        for a in range(2 * j - 1, -1, -1):
            d = ck * pre[a] * suf
            if a < j:
                gv[N[k, a]] += d; suf = suf * v[N[k, a]]
            else:
                gb[M[k, a - j]] += d; suf = suf * vb[M[k, a - j]]
        tot += ck * pre[2 * j]
    return tot

class Poly:
    def __init__(self, N, M, c):
        self.N = np.asarray(N, dtype=np.int64); self.M = np.asarray(M, dtype=np.int64)
        self.c = np.asarray(c, dtype=np.complex128)
    def vg(self, v):
        gv = np.zeros(len(v), complex); gb = np.zeros(len(v), complex)
        val = value_grad(self.N, self.M, self.c, v, gv, gb)
        return val, gv, gb

def bracket(A, B, v):
    _, av, ab = A.vg(v); _, bv, bb = B.vg(v)
    return -1j * np.sum(av * bb - ab * bv)

def tuples(modes, j, rng=None, sparse=None):
    idx = {m: i for i, m in enumerate(modes)}
    L = len(modes)
    out = []
    A = np.array(modes)
    if sparse is None:
        for pre in itertools.product(range(L), repeat=2 * j - 1):
            s = A[list(pre[:j])].sum(0) - (A[list(pre[j:])].sum(0) if j > 1 else 0)
            k = idx.get((int(s[0]), int(s[1])))
            if k is not None: out.append(pre + (k,))
    else:
        while len(out) < sparse:
            pre = tuple(rng.integers(0, L, 2 * j - 1))
            s = A[list(pre[:j])].sum(0) - A[list(pre[j:])].sum(0)
            k = idx.get((int(s[0]), int(s[1])))
            if k is not None: out.append(tuple(int(q) for q in pre) + (k,))
    out = np.array(out, dtype=np.int64)
    return out[:, :j], out[:, j:]

def symmetrized_random(N, M, rng):
    """random coefficients |f|<=1, symmetric in n's and in m's, f_{m,n} = conj f_{n,m}"""
    c = np.zeros(len(N), complex)
    store = {}
    for k in range(len(N)):
        a = tuple(sorted(N[k])); b = tuple(sorted(M[k]))
        if (a, b) in store: c[k] = store[(a, b)]; continue
        if a == b: z = complex(rng.uniform(-1, 1))
        else:
            z = np.sqrt(rng.uniform()) * np.exp(2j * np.pi * rng.uniform())
        store[(a, b)] = z; store[(b, a)] = np.conj(z)
        c[k] = z
    return c

def make(modes, clusters, lam, rho, s, Theta, seed=1, f6=True, f8=0):
    rng = np.random.default_rng(seed)
    w0 = np.array([om(n) for n in modes])
    A = np.array(modes)
    mod = np.sqrt((A ** 2).sum(1))
    omstar = w0.copy()
    for cl in clusters:
        omstar[cl] = w0[cl].max()
    w = np.maximum(omstar, Theta) ** s - Theta ** s
    L = len(modes)
    diag = np.arange(L).reshape(-1, 1)
    Lam = Poly(diag, diag, w0)
    W = Poly(diag, diag, w)
    N4, M4 = tuples(modes, 2)
    H4 = Poly(N4, M4, np.full(len(N4), lam / 2))
    def og(N, M):
        O = w0[N].sum(1) - w0[M].sum(1); g = w[N].sum(1) - w[M].sum(1)
        x = np.maximum(mod[N].max(1), mod[M].max(1))
        return O, g, x
    O4, g4, x4 = og(N4, M4)
    nontriv = np.array([sorted(a) != sorted(b) for a, b in zip(N4.tolist(), M4.tolist())])
    assert np.abs(O4[nontriv]).min() > 1e-6, "quartic resonance"
    assert np.all(np.abs(g4[~nontriv]) < 1e-9)
    c4 = np.where(nontriv, lam / 2 * g4 / np.where(nontriv, O4, 1), 0)
    E4 = Poly(N4, M4, c4)
    res = dict(Lam=Lam, W=W, H4=H4, E4=E4, w=w, w0=w0)
    if f6:
        N6, M6 = tuples(modes, 3)
        f = symmetrized_random(N6, M6, rng)
        O6, g6, x6 = og(N6, M6)
        inN = (np.abs(g6) > 1e-9) & (np.abs(O6) >= 0.5 * x6 ** rho)
        F6 = Poly(N6, M6, f)
        E6 = Poly(N6, M6, np.where(inN, f * g6 / np.where(inN, O6, 1), 0))
        rest = Poly(N6, M6, np.where(~inN, 1j * f * g6, 0))
        res.update(F6=F6, E6=E6, rest=rest, inN=inN, g6=g6, O6=O6)
    if f8:
        N8, M8 = tuples(modes, 4, rng, f8)
        c = np.exp(2j * np.pi * rng.uniform(size=len(N8)))
        N8b = np.vstack([N8, M8]); M8b = np.vstack([M8, N8]); cb = np.concatenate([c, np.conj(c)]) / 2
        res['F8'] = Poly(N8b, M8b, cb)
    return res

if __name__ == '__main__':
    t0 = time.time()
    modes = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if a * a + b * b <= 4]
    L = len(modes)
    idx = {m: i for i, m in enumerate(modes)}
    # artificial clusters: the four modes (+-1,+-1) in two pairs, and (2,0),(1,1)...
    clusters = [[idx[(1, 1)], idx[(2, 0)]], [idx[(-1, 1)], idx[(0, 2)], idx[(-1, 0)]], [idx[(0, -2)], idx[(-1, -1)]]]
    rng = np.random.default_rng(5)
    for lam, seed in ((1.0, 1), (-0.8, 2)):
        P = make(modes, clusters, lam, rho=0.5, s=1.7, Theta=1.1, seed=seed, f8=4000)
        print("lambda", lam, "modes", L, "#quartic", len(P['H4'].c), "#sextic", len(P['F6'].c), "in N", int(P['inN'].sum()),
              "g!=0 not in N", int(((~P['inN']) & (np.abs(P['g6']) > 1e-9)).sum()), "time %.1f" % (time.time() - t0))
        for trial in range(3):
            v = (rng.normal(size=L) + 1j * rng.normal(size=L)) * 0.5
            B = lambda a, b: bracket(P[a], P[b], v)
            # reality
            vals = {k: P[k].vg(v)[0] for k in ('H4', 'F6', 'F8', 'E4', 'E6')}
            print("  reality (Im/|.|):", {k: float(abs(z.imag) / abs(z)) for k, z in vals.items()})
            print("  {W,Lam} = %.1e" % abs(B('W', 'Lam')))
            a, b = B('E4', 'Lam'), B('W', 'H4')
            print("  {E4,Lam}+{W,H4}: rel. %.2e   ({W,H4}=%.4g)" % (abs(a + b) / abs(b), b.real))
            r = P['rest'].vg(v)[0]
            a, b = B('E6', 'Lam'), B('W', 'F6')
            print("  {E6,Lam}+{W,F6}-i sum_{not N} f g v: rel. %.2e  ({W,F6}=%.4g, rest=%.4g)" % (abs(a + b - r) / abs(b), b.real, r.real))
            for eta in (0.3, 0.01):
                # total derivative along the field of H_eps from gradients
                def tot(p, q):
                    return bracket(P[p], P[q], v)
                lhs = 0
                Hs = [('Lam', 1), ('H4', eta), ('F6', eta ** 2), ('F8', eta ** 3)]
                for p, cp in (('W', 1), ('E4', eta), ('E6', eta ** 2)):
                    for q, cq in Hs: lhs += cp * cq * tot(p, q)
                rhs = eta ** 2 * (r + tot('E4', 'H4')) + eta ** 3 * tot('W', 'F8') \
                    + eta ** 3 * tot('E4', 'F6') + eta ** 4 * tot('E4', 'F8') \
                    + eta ** 3 * tot('E6', 'H4') + eta ** 4 * tot('E6', 'F6') + eta ** 5 * tot('E6', 'F8')
                print("  eta %.2f: d/dt(W+eta E4+eta^2 E6): from the field %.12g, formula of the text %.12g, diff %.1e" % (eta, lhs.real, rhs.real, abs(lhs - rhs)))
    print("total time %.1f" % (time.time() - t0))
