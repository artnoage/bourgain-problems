"""Supplement to break_lemma41.py: LHS(r_+) and beta'(r_+) for all dyadic r_+, i.e. the size of the gain for light waves.
Same model and same normalisation (m=1, E=1).  Columns: r_+/s, beta', LHS, LHS/beta'^{(q-1)/2} (Lemma 4.1), LHS/beta'^{q-1} (its proof loses log^2 here)."""
import numpy as np, sys
from multiprocessing import Pool
import break_lemma41 as T


def table(arg):
    name, c, a, q, nx = arg
    rng = np.random.default_rng(1); j = T.j
    a = a / np.linalg.norm(a); mass = np.abs(a) ** 2
    z = T.zpoints(c); g = T.gam + c @ T.Lm.T
    zeta = z[:, None] - z[None]; n = np.sqrt((zeta ** 2).sum(-1))
    s = n[n > 0].min(); diam = n.max()
    Rs = s * 2. ** np.arange(0, int(np.ceil(np.log2(diam / s))) + 1)
    x = rng.uniform(0, 1e4 / s ** 2, size=(nx, 3))
    ph = np.exp(2j * np.pi * np.mod(z @ x.T, 1.0)) * a[:, None]
    w = .15; ej = np.eye(3)[j]; V = []
    for R in Rs:
        M = sum(np.exp(-((zeta / R - e * ej) ** 2).sum(-1) / (2 * w * w)) for e in (1, -1))
        MR = np.einsum('ix,ix->x', ph.conj(), M @ ph).real
        SR = np.maximum(np.einsum('ix,ix->x', ph.conj(), np.exp(-(n / R) ** 2 / (2 * w * w)) @ ph).real, 1e-12)
        V.append(np.mean(SR ** (q - 2) * MR ** 2))
    V = np.array(V); out = [f'--- q={q} {name}, caps={len(c)}, scales={len(Rs)}']
    for k in range(-1, 40):
        rp = s * 2. ** k
        if rp > diam: break
        beta = 0
        for th in np.linspace(-.1, .1, 9):
            for th2 in np.linspace(-.1, .1, 9):
                p = g @ np.array([th, 1, th2]); o = np.argsort(p); ps = p[o]; cm = np.concatenate([[0], np.cumsum(mass[o])])
                hi = np.searchsorted(ps, ps + 2 * rp, side='right'); beta = max(beta, (cm[hi] - cm[np.arange(len(ps))]).max())
        beta = min(beta, 1.); L = float((np.exp(-(Rs / rp) ** 2) * V).sum())
        out.append(f'   r_+/s=2^{k:<3d} beta={beta:.4f}  LHS={L:.5f}  LHS/b^((q-1)/2)={L / beta ** ((q - 1) / 2):.4f}  LHS/b^(q-1)={L / beta ** (q - 1):.4f}')
    return '\n'.join(out)


def cases():
    out = []
    for q in (1.5, 1.9):
        for N in (16, 32, 48):
            c = T.lattice(N) * (.4 / N); out.append((f'lattice {N}x{N}, constant', c, np.ones(len(c)), q, 4000))
        N = 1024; t = (np.arange(N) / N - .5) * .4
        out.append((f'line along e_j, {N}', np.column_stack([0 * t, t]), np.ones(N), q, 4000))
        P = np.zeros((1, 2))
        for k in range(5): P = np.concatenate([P + np.array([u, v]) * 4. ** -k for u in (0, .75) for v in (0, .75)])
        out.append(('Cantor set, 5 generations', (P - .5) * .4, np.ones(len(P)), q, 4000))
        base = T.lattice(3) * 1e-5
        for m, Js in ((4, (4, 10)), (16, (4, 8)), (64, (3, 6))):
            for J in Js:
                C, A = [], []
                for l in range(m):
                    o = np.array([0, (l + .5) / m - .5]) * .4
                    C.append(base + o); A.append(np.full(9, np.sqrt(.5 / 9)))
                    for k in range(J):
                        d = 4e-5 * 2. ** (k + 1) ; C.append(np.array([[0, d], [d / 3, d]]) + o); A.append(np.full(2, np.sqrt(.25 / J)))
                out.append((f'{m} light clusters, satellites at {J} scales', np.concatenate(C), np.concatenate(A), q, 4000))
    return out


if __name__ == '__main__':
    with Pool(4) as p:
        for r in p.imap(table, cases()): print(r, flush=True)
