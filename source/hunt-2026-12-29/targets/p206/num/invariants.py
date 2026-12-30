"""Search for holomorphic polynomials Q(u,w) that are REAL on the constraint set K of a pattern (eps+ | eps-) of period q
(analogue of (4.3) in Theorem B). K = {(F,G) in (S^1)^{2q} : g_b = eps+_b f_b for classes b with eps+_b = eps-_b}.
For classes b in B: f_b = u_b+conj(w_b), g_b = eps+_b u_b + eps-_b conj(w_b).  By rotation invariance only bidegree (m,m) matters."""
import numpy as np, itertools, sys
def classes(F):                       # F: (samples,q) -> f_b
    q = F.shape[1]; j = np.arange(q); M = np.exp(-2j*np.pi*np.outer(j, j)/q)/q
    return F @ M.T
def sample(q, ep, em, n, rng):
    Bc = [b for b in range(q) if abs(ep[b]-em[b]) < 1e-12]
    th = rng.uniform(0, 2*np.pi, (n, 2*q)); w = np.exp(-2j*np.pi*np.outer(np.arange(q), np.arange(q))/q)/q
    if Bc:
        for it in range(200):
            E = np.exp(1j*th); F, G = E[:, :q], E[:, q:]
            R = np.stack([G @ w[b] - ep[b]*(F @ w[b]) for b in Bc], 1)
            r = np.concatenate([R.real, R.imag], 1)
            if np.abs(r).max() < 1e-15: break
            J = np.stack([np.concatenate([-ep[b]*1j*F*w[b], 1j*G*w[b]], 1) for b in Bc], 1)
            J = np.concatenate([J.real, J.imag], 1)
            st = np.einsum('nij,nj->ni', np.linalg.pinv(J, rcond=1e-9), r)
            m = np.abs(st).max(1, keepdims=True); th = th - st*np.minimum(1, 0.5/np.maximum(m, 1e-300))
        E = np.exp(1j*th); F, G = E[:, :q], E[:, q:]
        R = np.stack([G @ w[b] - ep[b]*(F @ w[b]) for b in Bc], 1); ok = np.abs(R).max(1) < 1e-13; th = th[ok]
    E = np.exp(1j*th); F, G = E[:, :q], E[:, q:]; f, g = classes(F), classes(G)
    B = [b for b in range(q) if b not in Bc]
    U = np.stack([(g[:, b]-em[b]*f[:, b])/(ep[b]-em[b]) for b in B], 1)
    V = np.stack([(g[:, b]-ep[b]*f[:, b])/(em[b]-ep[b]) for b in B], 1)
    return U, V.conj()
def monos(k, m): return [a for a in itertools.product(range(m+1), repeat=k) if sum(a) == m]
def search(q, ep, em, M, rng):
    U, W = sample(q, ep, em, 10, rng); k = U.shape[1]
    exps = [(a, b) for m in range(M+1) for a in monos(k, m) for b in monos(k, m)]
    n = 2*len(exps)*2+60; U, W = sample(q, ep, em, n, rng)
    s = 1.5; U = U*s; W = W*s
    C = np.stack([np.prod(U**np.array(a), 1)*np.prod(W**np.array(b), 1) for a, b in exps], 1)
    A = np.concatenate([C.imag, C.real], 1)          # Im(sum (x+iy) C) = x Im C + y Re C
    nr = np.linalg.norm(C, axis=0); A = A/np.concatenate([nr, nr])      # scale by |monomial|, not by its real or imaginary part
    sv = np.linalg.svd(A, compute_uv=False); return k, len(exps), len(U), sv
if __name__ == "__main__":
    rng = np.random.default_rng(0)
    q = int(sys.argv[1]); M = int(sys.argv[2])
    seen = set()
    for pat in itertools.product([1, -1], repeat=2*q):
        ep, em = pat[:q], pat[q:]
        if sum(a != b for a, b in zip(ep, em)) < 2: continue
        orb = []
        for sg in (1, -1):
            for sh in range(q):
                a = tuple(sg*x for x in ep[sh:]+ep[:sh]); b = tuple(sg*x for x in em[sh:]+em[:sh])
                ra = tuple(a[(-i) % q] for i in range(q)); rb = tuple(b[(-i) % q] for i in range(q))
                orb += [(a, b), (b, a), (ra, rb), (rb, ra)]
        c = min(orb)
        if c in seen: continue
        seen.add(c)
        out = []
        for m in range(1, M+1):
            k, ne, ns, sv = search(q, np.array(ep, float), np.array(em, float), m, rng)
            tol = 1e-9*sv[0]; out.append("m<=%d: nullity %d (next %.0e)" % (m, (sv < tol).sum(), sv[sv >= tol].min()/sv[0]))
        name = "".join("+-"[x < 0] for x in ep)+"|"+"".join("+-"[x < 0] for x in em)
        print(name, "|B|=%d" % k, " ; ".join(out), flush=True)
