"""Test of Lemma 2.2 and Proposition 3.2 (complex scalars) in finite abelian groups that are not cyclic.

G = Z_{n1} x ... x Z_{nr}; the dual group is identified with G by (a,x) -> exp(2 pi i sum a_i x_i / n_i).
The removed cosets are x_i + K_i, where K_i is the annihilator of a random subgroup H_i of G; the index of K_i is |H_i|.
As in t1 the induction of the paper is carried out literally, with explicit matrices
   V : l_infty^n -> E_A,   U : l_infty(G) -> l_infty^n,   U V = 1,   range V = E_A,
so d(E_A, l_infty^n) <= ||U|| ||V||.  All numbers are floating point: this is evidence, not proof.
"""
import itertools
import numpy as np
from t1_induction_cyclic import cancel, opnorm

rng = np.random.default_rng(7)


class Group:
    def __init__(self, ns):
        self.ns = np.array(ns)
        self.el = np.array(list(itertools.product(*[range(n) for n in ns])))
        self.N = len(self.el)
        self.w = np.cumprod(np.concatenate([[1], self.ns[::-1][:-1]]))[::-1]
        # char[a, x]
        self.char = np.exp(2j * np.pi * ((self.el / self.ns) @ self.el.T))

    def idx(self, e):
        return int(((np.asarray(e) % self.ns) * self.w).sum())

    def add(self, i, j):
        return self.idx(self.el[i] + self.el[j])

    def generated(self, gens):
        H = {self.idx(0 * self.ns)}
        for g in gens:
            cyc, e = [], 0 * self.ns
            while True:
                cyc.append(self.idx(e))
                e = (e + self.el[g]) % self.ns
                if not e.any():
                    break
            H = {self.add(h, c) for h in H for c in cyc}
        return sorted(H)

    def annihilator(self, H):
        ok = np.all(np.abs(self.char[:, H] - 1) < 1e-9, axis=1)
        return sorted(np.where(ok)[0].tolist())

    def shift(self, S, x):
        return sorted(((self.el[S] + self.el[x]) % self.ns) @ self.w)


def P_of(G, A):
    """matrix of f -> f * sum_{chi in A} chi in l_infty(G)"""
    C = G.char[sorted(A), :]
    return C.T @ np.conj(C) / G.N


def frame(G, x, K):
    """isometry l_infty^{|K|} -> E_{x+K} and its inverse"""
    Kp = G.annihilator(K)
    lab = -np.ones(G.N, int)
    c = 0
    for g in range(G.N):
        if lab[g] < 0:
            lab[G.shift(Kp, g)] = c
            c += 1
    assert c == len(K)
    ph = G.char[x]
    V = np.zeros((G.N, c), complex)
    V[np.arange(G.N), lab] = ph
    U = np.zeros((c, G.N), complex)
    U[lab, np.arange(G.N)] = np.conj(ph) / len(Kp)
    return V, U


def build(G, x, K, cosets, log):
    """A = (x+K) minus the cosets (x_i, K_i); all of them have a large index or do not meet x+K"""
    D = set(G.shift(K, x))
    A = set(D)
    parts = []
    for xi, Ki in cosets:
        Di = D & set(G.shift(Ki, xi))
        if Di:
            parts.append((Di, xi, Ki))
            A -= Di
    if not A:
        return None
    VD, UD = frame(G, x, K)
    if not parts:
        return VD, UD, A
    Vs, Us, done = [], [], []
    for Di, xi, Ki in parts:
        y = min(Di)
        L = sorted(set(K) & set(Ki))
        res = build(G, y, L, done, log)
        done.append((xi, Ki))
        if res is None:
            continue
        Vs.append(res[0])
        Us.append(res[1] @ P_of(G, res[2]))
    VB, UB = np.hstack(Vs), np.vstack(Us)
    P = UD @ P_of(G, D - A) @ VD
    V, U = cancel(P, UD @ VB, UB @ VD, log)
    V, U = VD @ V, U @ UD @ P_of(G, A)
    assert V.shape[1] == len(A) and np.abs(U @ V - np.eye(len(A))).max() < 1e-7
    assert np.abs(P_of(G, A) @ V - V).max() < 1e-7
    return V, U, A


def run(ns, orders, tries=1):
    G = Group(ns)
    for _ in range(tries):
        cosets = []
        for o in orders:
            while True:
                H = G.generated(rng.integers(0, G.N, size=int(rng.integers(2, 8))).tolist())
                if o[0] <= len(H) <= o[1]:
                    break
            cosets.append((int(rng.integers(G.N)), G.annihilator(H)))
        log = []
        res = build(G, 0, list(range(G.N)), cosets, log)
        V, U, A = res
        M = opnorm(P_of(G, A))
        print(f"G={'x'.join(map(str, ns)):>22} |G|={G.N:5d} n={len(A):5d} indices={[G.N // len(K) for _, K in cosets]}"
              f" M={M:6.3f}  distortion bound={opnorm(U) * opnorm(V):8.2f}  cancellations={len(log)}"
              f" (in the range m<=N/(6mu^2): {sum(e['regime'] for e in log)})", flush=True)


if __name__ == '__main__':
    for n in (7, 8, 9, 10):
        run((2,) * n, [(8, 16)])
    for n in (8, 9, 10):
        run((2,) * n, [(32, 32), (32, 32)], 2)
    for n in (8, 9, 10):
        run((2,) * n, [(32, 64), (32, 64), (32, 64)], 2)
    run((3,) * 5, [(9, 27)])
    run((3,) * 6, [(9, 27)])
    run((3,) * 6, [(27, 81), (27, 81)], 2)
    run((4, 4, 4, 2, 2, 2), [(16, 32)], 1)
    run((4, 4, 4, 2, 2, 2), [(32, 64), (32, 64)], 2)
    run((9, 3, 3, 4, 2), [(18, 40)], 1)
    run((9, 3, 3, 4, 2), [(24, 80), (24, 80)], 2)
    run((9, 3, 3, 4, 2), [(24, 80), (24, 80), (24, 80)], 2)
