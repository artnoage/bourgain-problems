"""Lemma 4.1 in a discretised model (independent phases, exact resonance h -> 0).
Quadratic form  A(b) = sum_sigma  int delta(kappa_sigma) W_sigma [ (1/K) sum_j E_{sigma,j} b_j(w_j) / S ]^2 dP,
S = 1 (raw) or S = (1/K) sum_j E_{sigma,j} (normalised), b_j in span(hat functions on D quantile nodes, sin 2w).
Generalised eigenvalues w.r.t. (1/K) sum_j E|b_j|^2.  Expected: one zero eigenvalue with eigenvector sin 2w, then a gap."""
import numpy as np, scipy.linalg as sl, scipy.sparse as sp, sys
rng = np.random.default_rng(11)
TP = 2*np.pi

class Dens:
    """piecewise constant density on R/2piZ given on a fine grid, with sampling"""
    def __init__(self, f, n=7200):
        self.n = n; x = (np.arange(n)+.5)*TP/n
        v = np.maximum(f(x), 0); self.v = v/(v.sum()*TP/n); self.cdf = np.concatenate([[0], np.cumsum(self.v)*TP/n]); self.cdf /= self.cdf[-1]
        self.edges = np.arange(n+1)*TP/n
    def pdf(self, w): return self.v[(np.floor((w % TP)/TP*self.n).astype(int)) % self.n]
    def sample(self, N): return np.interp(rng.random(N), self.cdf, self.edges)
    def quant(self, D): return np.interp((np.arange(D)+.5)/D, self.cdf, self.edges)

def bump(c, w): return lambda x: np.maximum(0, 1-np.abs((x-c+np.pi) % TP-np.pi)/w)
def mix(*parts):
    return lambda x: sum(a*f(x) for a, f in parts)
def flat(x): return np.ones_like(x)

def run(K, dens, Xi, D, Ns, label, use=('cot1', 'tan1', 'q+', 'q-'), normalise=True, verbose=True, scaled=False, prop=None, vecs=False):
    nodes = []
    for d in (prop or dens):
        q = np.sort(np.concatenate([d.quant(D)])); nodes.append(q)
    dim = D+1
    def basis(j, w):
        q = nodes[j]; w = w % TP
        i = np.searchsorted(q, w) % D; i0 = (i-1) % D
        a = q[i0]; b = q[i]
        L = (b-a) % TP; t = ((w-a) % TP)/L
        return i0, 1-t, i, t
    # Gram matrix
    G = np.zeros((K*dim, K*dim))
    for j in range(K):
        w = dens[j].edges[:-1]+TP/dens[j].n/2; p = dens[j].v*TP/dens[j].n
        i0, c0, i1, c1 = basis(j, w)
        V = np.zeros((len(w), dim)); V[np.arange(len(w)), i0] += c0; V[np.arange(len(w)), i1] += c1; V[:, D] = np.sin(2*w)
        G[j*dim:(j+1)*dim, j*dim:(j+1)*dim] = (V*p[:, None]).T@V/K
    A = np.zeros_like(G)
    jj = np.arange(K)
    def add(W, wt, E):
        # W: n x K phases, wt weights, E: n x K energies
        n = len(W)
        S = E.mean(1) if normalise else np.ones(n)
        r = np.arange(n); R = []; C = []; Q = []
        for j in range(K):
            i0, c0, i1, c1 = basis(j, W[:, j]); f = E[:, j]/K/S
            R += [r, r, r]; C += [j*dim+i0, j*dim+i1, np.full(n, j*dim+D)]; Q += [c0*f, c1*f, np.sin(2*W[:, j])*f]
        V = sp.csr_matrix((np.concatenate(Q), (np.concatenate(R), np.concatenate(C))), shape=(n, K*dim))
        return (V.multiply(wt[:, None]).tocsr().T@V).toarray()
    chunk = 100000
    types = []
    if 'cot1' in use: types.append(('cot1', 0))
    if 'tan1' in use: types.append(('tan1', 0))
    if 'q+' in use or 'q-' in use: types += [('q', q) for q in range(1, (K-1)//2+1)]
    stats = {}
    for (t, q) in types:
        done = 0
        while done < Ns:
            done += chunk
            W = np.stack([d.sample(chunk) for d in (prop or dens)], 1)
            ratio = np.ones((chunk, K)) if prop is None else np.stack([dens[a].pdf(W[:, a])/np.maximum(prop[a].pdf(W[:, a]), 1e-300) for a in range(K)], 1)
            l = rng.integers(0, K, chunk); r = np.arange(chunk)
            X = np.tan(W) if t == 'tan1' else 1/np.tan(W)
            X0 = X.copy(); X0[r, l] = 0
            if t in ('cot1', 'tan1'):
                x = -X0.sum(1); sg = np.ones(chunk)
            else:
                ph = np.exp(-1j*TP*q*jj/K)
                Vv = X0@ph; A0 = X0.sum(1); th = ph[l]
                x = (np.abs(Vv)**2-A0**2)/(2*(A0-np.real(Vv*np.conj(th))))
                sg = np.sign(A0+x)
            X[r, l] = x
            om = np.arctan(x) if t == 'tan1' else np.arctan2(1, x)   # in (0,pi) for cot
            om = om+np.pi*rng.integers(0, 2, chunk)
            W[r, l] = om % TP
            if t in ('cot1', 'tan1'):
                E = 1+X**2; ok = np.abs(X).max(1) <= Xi
            else:
                Cq = X@ph/K; gam = Cq/np.abs(Cq)
                E = (1+X**2)*(1-sg[:, None]*np.real(gam[:, None]*np.conj(ph)[None, :]))
                ok = (np.abs(X).max(1) <= Xi) & (np.abs(Cq) >= .2)
                kap = X.mean(1)-sg*np.abs(Cq)
                assert np.abs(kap[ok]).max() < 1e-6
                if 'q+' not in use: ok &= sg < 0
                if 'q-' not in use: ok &= sg > 0
            dk = E/K
            pdfl = np.array([dens[a].pdf(W[i, a:a+1])[0] for i, a in enumerate(l)]) if False else np.choose(l, [dens[a].pdf(W[r, l]) for a in range(K)])
            wt = 2*K*pdfl*dk[r, l]/(dk**2).sum(1)     # factor 2 for the branch omega / omega+pi
            ratio[r, l] = 1; wt = wt*ratio.prod(1); ok &= wt > 0
            A += add(W[ok], wt[ok]/Ns/1.0, E[ok])
            stats[(t, q)] = stats.get((t, q), 0)+wt[ok].sum()/Ns
    if scaled:   # normalise by the part of the form without cross terms between different sites
        G = np.zeros_like(A)
        for j in range(K): sl_ = slice(j*dim, (j+1)*dim); G[sl_, sl_] = A[sl_, sl_]
        dg = np.sqrt(np.maximum(np.diag(G), 1e-300)); dg[np.diag(G) <= 0] = 1
        A = A/np.outer(dg, dg); G = G/np.outer(dg, dg); bvec = dg
    else: bvec = np.ones(K*dim)
    # generalised eigenproblem on the range of G
    ev, U = np.linalg.eigh(G); keep = ev > 1e-9*ev.max()
    T = U[:, keep]/np.sqrt(ev[keep])
    mu, Y = np.linalg.eigh(T.T@A@T)
    b0 = T@Y[:, 0]
    s = np.zeros(K*dim); s[D::dim] = bvec[D::dim]
    corr = abs(b0@G@s)/np.sqrt((b0@G@b0)*(s@G@s))
    if verbose: print('%-34s K=%2d D=%3d Xi=%g: eig %s  corr(1st,sin2w)=%.10f' % (label, K, D, Xi, ' '.join('%.3g' % x for x in mu[:5]), corr))
    if vecs: return mu, corr, nodes, [(T@Y[:, i])/bvec for i in range(6)], G, A, bvec
    return mu, corr

if __name__ == '__main__':
    for K in (5, 7):
        fl = [Dens(flat) for _ in range(K)]
        for D in (8, 16, 32):
            run(K, fl, 20., D, 200000, 'uniform')
    # only four anchors/co-anchors, fifth site concentrated near pi/4+..; anchors with little mass near 0 and pi/2
    lam = 10.
    anch = mix((0.05, bump(0, .1)), (0.05, bump(np.pi/2, .1)), (0.5, bump(1.0, .3)))
    anch2 = mix((0.05, bump(np.pi, .1)), (0.05, bump(1.5*np.pi, .1)), (0.5, bump(4.0, .3)))
    rest = bump(.8, .15)
    d = [Dens(anch), Dens(anch2), Dens(anch), Dens(anch2), Dens(rest)]
    for D in (8, 16, 32): run(5, d, 40., D, 400000, 'few anchors, site 4 near .8')
    d = [Dens(anch), Dens(anch2), Dens(rest), Dens(anch2), Dens(anch), Dens(bump(2.2, .1)), Dens(bump(3.9, .2))]
    for D in (8, 16): run(7, d, 40., D, 400000, 'few anchors, 3 others')
    # which types are needed?
    fl = [Dens(flat) for _ in range(5)]
    run(5, fl, 20., 16, 200000, 'uniform, cot1 only', use=('cot1',))
    run(5, fl, 20., 16, 200000, 'uniform, tan1 only', use=('tan1',))
    run(5, fl, 20., 16, 200000, 'uniform, cot1+tan1', use=('cot1', 'tan1'))
    run(5, fl, 20., 16, 200000, 'uniform, cot1+tan1+(q,+)', use=('cot1', 'tan1', 'q+'))
