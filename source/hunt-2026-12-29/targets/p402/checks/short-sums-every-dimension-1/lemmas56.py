"""Finite models of Lemma 5 (stopping time, dyadic cubes) and Lemma 6 (product trick, positivity) with random data: every inequality of the two proofs is tested in the form with explicit constants."""
import numpy as np, itertools
rng = np.random.default_rng(4); bad = 0; tight = [np.inf, np.inf]
for trial in range(400):
    # Lambda = 64 points with weights mu, nested partitions into blocks of size 2^{i+1}, i=0..n0; h_i^delta is replaced by the block length H_i=2^{i+1}/64
    n0 = 2; n = 64; mu = rng.random(n)**rng.integers(1, 6); mu /= mu.sum(); W = 12; nu = rng.random(W); nu /= nu.sum()*rng.uniform(1, 1.5)
    ph = np.exp(1j*rng.normal(size=(n, W))*rng.uniform(0.2, 3)*np.cumsum(np.ones((n, 1)), 0)**rng.uniform(0, .5)); a = rng.random(n)*np.exp(2j*np.pi*rng.random(n)*(trial % 2)); xi = a[:, None]*ph
    A = mu@xi; S = (nu*abs(A)).sum(); e = S*0.999                       # e plays the role of T^{-eps}
    if e > 0.25: e = 0.25
    blocks = [np.arange(n)//2**(i+1) for i in range(n0+1)]
    Ai = [np.array([(mu[b == q]@xi[b == q])/mu[b == q].sum() for q in range(b.max()+1)])[b] for b in blocks]     # A_i(y) for each w
    iw = np.full((n, W), -1)
    for i in range(n0+1): iw = np.where(abs(Ai[i]) < e**2, i, iw)       # the largest i with |A_i|<e^2
    for i in range(n0+1):                                                # {i_w=i} is a union of blocks of P_i ; the integral over it is <= e^2 mu
        for w in range(W):
            s = iw[:, w] == i; q = blocks[i]; bad += any(0 < s[q == j].sum() < (q == j).sum() for j in range(q.max()+1)); bad += abs(mu[s]@xi[s, w]) > e**2*mu[s].sum()+1e-12
    W0 = abs(A) >= e/2; bad += nu[W0].sum() < e/2-1e-12; bad += any((mu@(iw[:, w] == -1)) < e/2-e**2-1e-12 for w in range(W) if W0[w])
    M = (nu*W0)@(iw == -1).T@mu; ystar = np.argmax((iw == -1)@(nu*W0)); mass = ((iw[ystar] == -1)*nu*W0).sum(); bad += mass < M-1e-12
    # Lemma 6 for the chain of blocks containing ystar, 2k=2 and 2k=4
    ws = np.where((iw[ystar] == -1) & W0)[0]
    if len(ws) == 0: continue
    ws = ws[:6]; l0 = nu[ws]/nu[ws].sum(); Q = [np.where(b == b[ystar])[0] for b in blocks]
    for k in (1, 2):
        D = list(itertools.product(range(len(ws)), repeat=2*k)); lam = np.array([np.prod(l0[list(t)]) for t in D])
        F = np.array([np.prod(ph[:, ws[list(t[:k])]], 1)*np.conj(np.prod(ph[:, ws[list(t[k:])]], 1)) for t in D])         # e^{iTg_D(y)}
        Phi = np.array([abs(F[:, q]@mu[q])/mu[q].sum() for q in Q]); amin = np.array([abs(Ai[i][ystar][ws]).min() for i in range(n0+1)]); c = 0.5*np.prod(amin)**(2*k)
        G = (Phi >= c).all(0); bad += lam[G].sum() < c-1e-12; tight[0] = min(tight[0], lam[G].sum()/c)
        for i in range(n0+1):                                            # second claim for a random probability measure on G and for all y in Q_{i+1} (or Lambda) as the larger set supp chi_i
            l = lam[G]*rng.random(G.sum())**3; l /= l.sum(); q2 = Q[i+1] if i < n0 else np.arange(n); chi = np.where(np.isin(np.arange(n), Q[i]), 1.0, rng.random(n))*np.isin(np.arange(n), q2)
            Psi = abs((F[G]*(chi*mu))@np.conj(F[G]).T); lhs = l@Psi@l/mu[Q[i]].sum(); bad += lhs < c**2-1e-12; tight[1] = min(tight[1], lhs/c**2)
print('violations: %d ; smallest quotient lambda(G)/c = %.3g, smallest quotient (int int Psi)/(c^2 mu(Q_i)) = %.3g' % (bad, *tight))
