"""Section 11, Steps 3 and 5 (sanity check, not part of the proof): (11.5), (11.12) and the frozen formulas.

Law: uniform over all translates of two random patterns on Z_6^2, so expectations are exact.
Part A: (11.12) as an identity between full matrices; q_i = <Z_m u_i, B_i Z_m v_i> with u_i = J_i^* ... J_1^* P_{(L_l^2-L_{l_i}^2)/8} u,
        that is, (11.5) with the operators H'' and B of Step 3.
Part B: for fields beta outside the ensemble (and beta = 1_V b), with M_m, N, J_i, H_i frozen:
        cW[beta] := (I-M_m N)(I+D_j[beta]N)(D_m[beta]-M_m) equals (I-W[beta]H)^{-1}W[beta] and D_j[beta] = J M_m + J cW[beta] J^*.
Part C: localisation error || 1_Q (B_i Z_m [b] - B_i Z_m [1_V b]) || against dist(Q, V^c), Z_24^2, scales (0,1).
"""
import itertools
import numpy as np

rng = np.random.default_rng(11)
d = 2
inv = np.linalg.inv


class Torus:
    def __init__(self, N):
        self.N, self.V = N, N ** d
        X = np.array(list(itertools.product(range(N), repeat=d)))
        P = 2 * np.pi * X / N
        P = np.where(P > np.pi + 1e-12, P - 2 * np.pi, P)
        self.X = X
        self.F = np.exp(-1j * (P @ X.T))
        self.Fi = self.F.conj().T / self.V
        xi = np.exp(1j * P) - 1
        self.mu = (np.abs(xi) ** 2).sum(1)
        n = np.zeros_like(xi)
        ok = self.mu > 1e-12
        n[ok] = xi[ok] / np.sqrt(self.mu[ok])[:, None]
        self.nn = np.einsum('pi,pj->pij', n, n.conj())
        self.perms = []
        for s in X:
            Y = (X + s) % N
            idx = Y[:, 0] * N + Y[:, 1]
            self.perms.append((idx[:, None] * d + np.arange(d)).ravel())

    def op(self, f, grad=True):
        sym = f[:, None, None] * (self.nn if grad else np.eye(d)[None])
        A = np.einsum('xp,pij,py->xiyj', self.Fi, sym, self.F, optimize=True)
        return A.reshape(self.V * d, self.V * d).real

    def T(self, L):
        return self.op(1 - np.exp(-L ** 2 * self.mu))

    def heat(self, t):
        return self.op(np.exp(-t * self.mu), False)

    def H2first(self, Lm, Lj):
        return self.op(np.exp(self.mu * Lm ** 2 / 4) * (np.exp(-Lm ** 2 * self.mu) - np.exp(-Lj ** 2 * self.mu)))

    def mean(self, A):
        """average over all translates"""
        return sum(A[np.ix_(p, p)] for p in self.perms) / self.V


def field(V, q):
    B = np.zeros((V * d, V * d))
    for x in range(V):
        O, _ = np.linalg.qr(rng.normal(size=(d, d)))
        B[x * d:x * d + d, x * d:x * d + d] = O @ np.diag(rng.choice([0, q, q * rng.uniform()], size=d)) @ O.T
    return B


err = lambda A, B: np.abs(A - B).max()

print('--- Part A, B: Z_6^2, q = 0.95')
t = Torus(6)
I = np.eye(t.V * d)
q = 0.95
pats = [field(t.V, q) for _ in range(2)]
D = lambda b, L: b @ inv(I - t.T(L) @ b)
for l in (1, 2, 3, 4, 6):
    chain = [l]
    while chain[-1] > 0:
        chain.append(3 * chain[-1] // 4)
    Dk = {k: [D(b, 2.0 ** k) for b in pats] for k in chain}
    M = {k: sum(t.mean(A) for A in Dk[k]) / len(pats) for k in chain}
    left = [A - M[l] for A in Dk[l]]
    right = [np.zeros_like(I) for _ in pats]
    JJ = I.copy()                                      # J_1 J_2 ... J_i
    e_q = e_B = e_fr = 0.0
    opn, opn_smooth = [], []
    for i, (j, m) in enumerate(zip(chain[:-1], chain[1:]), 1):
        N = t.T(2.0 ** j) - t.T(2.0 ** m)
        J = inv(I - M[m] @ N)
        H = N @ J
        JJ = JJ @ J
        S14 = t.heat(4.0 ** m / 8)
        H2 = t.H2first(2.0 ** m, 2.0 ** j) @ J
        cs = JJ.T @ t.heat((4.0 ** l - 4.0 ** m) / 8)
        e_q = max(e_q, err(JJ.T @ t.heat(4.0 ** l / 8), S14 @ cs), err(H, S14 @ H2 @ S14))
        qi = []
        for a in range(len(pats)):
            W = Dk[m][a] - M[m]
            cW = (I - M[m] @ N) @ (I + Dk[j][a] @ N) @ W
            qi.append(JJ @ (cW - W) @ JJ.T)
            Z = S14 @ W @ S14
            B = H2 + H2 @ S14 @ cW @ S14 @ H2
            z = Z @ cs
            e_B = max(e_B, err(t.heat(4.0 ** l / 8) @ qi[-1] @ t.heat(4.0 ** l / 8), z.T @ B @ z))
        Eq = sum(t.mean(x) for x in qi) / len(pats)
        for a in range(len(pats)):
            right[a] += qi[a] - Eq
        # Part B
        V = rng.random(t.V) < 0.5
        cut = np.diag(np.repeat(V, d).astype(float))
        for beta in (field(t.V, q), cut @ pats[0], 0 * I):
            Dm, Dj = D(beta, 2.0 ** m), D(beta, 2.0 ** j)
            Wb = Dm - M[m]
            cWb = (I - M[m] @ N) @ (I + Dj @ N) @ Wb
            e_fr = max(e_fr, err(cWb, inv(I - Wb @ H) @ Wb), err(Dj, J @ M[m] + J @ cWb @ J.T))
        opn.append(np.linalg.norm(JJ, 2))
        opn_smooth.append(np.linalg.norm(JJ.T @ t.heat(4.0 ** l / 64), 2))
    m = chain[-1]
    for a in range(len(pats)):
        right[a] += JJ @ (Dk[0][a] - M[0]) @ JJ.T
    e5 = max(err(x, y) for x, y in zip(left, right))
    print(f'chain {chain}: (11.12) {e5:.1e} (size {max(np.abs(x).max() for x in left):.2f}), '
          f"H=S^1/4 H'' S^1/4 {e_q:.1e}, (11.5) {e_B:.1e}, frozen formulas {e_fr:.1e}")
    print('     ||J_i*..J_1*||:', ' '.join(f'{x:.2f}' for x in opn))

print('--- Part C: Z_24^2, q = 0.9, (m,j) = (0,1): || 1_Q (B Z_m[b] - B Z_m[1_V b]) ||, Q a cube of side 2')
t = Torus(24)
I = np.eye(t.V * d)
q = 0.9
b = field(t.V, q)
T0, T1 = t.T(1.0), t.T(2.0)
N = T1 - T0
D0, D1 = b @ inv(I - T0 @ b), b @ inv(I - T1 @ b)
M0 = t.mean(D0)
J = inv(I - M0 @ N)
S14 = t.heat(1 / 8)
H2 = t.H2first(1.0, 2.0) @ J


def BZ(beta):
    Dm, Dj = beta @ inv(I - T0 @ beta), beta @ inv(I - T1 @ beta)
    W = Dm - M0
    cW = (I - M0 @ N) @ (I + Dj @ N) @ W
    return (H2 + H2 @ S14 @ cW @ S14 @ H2) @ S14 @ W @ S14


full = BZ(b)
X = (t.X + 12) % 24 - 12
inQ = np.repeat(np.all((X >= 0) & (X < 2), axis=1), d)
gap = np.maximum(np.maximum(-X, X - 1), 0)
dist = np.sqrt((gap ** 2).sum(1))
for ell in (0, 2, 4, 6, 8):
    cut = np.repeat(dist <= ell, d).astype(float)
    print(f'  dist {ell}: {np.linalg.norm((full - BZ(cut[:, None] * b))[inQ], 2):.2e}')
print(f'  size of 1_Q B Z_m: {np.linalg.norm(full[inQ], 2):.2e}')
