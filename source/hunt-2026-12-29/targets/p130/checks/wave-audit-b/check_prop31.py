"""Numerical test of Proposition 3.1 for N = 2, 3, 4 modes.
(3.6) is integrated for all coefficients up to the degree DEG; Xi = x(0) is computed from dx/dtau = -X_F(tau)(x), x(1) = id.
Tests:  (1) (N+P)(Xi(q)) - (N+P'_{<=DEG})(q) = O(|q|^{DEG+2});  (2) Xi symplectic up to O(|q|^{DEG}),  real;
        (3) the bound (3.3), with the exact weights, for eps computed from (3.2);  (4) sign conventions, P'_gamma for fast gamma."""
import numpy as np, itertools, sys, math
from scipy.integrate import solve_ivp

rng = np.random.default_rng(3)


def exps(nvar, deg):
    if nvar == 1:
        return [(deg,)]
    out = []
    for a in range(deg + 1):
        for r in exps(nvar - 1, deg - a):
            out.append((a,) + r)
    return out


class Sys:
    def __init__(self, N, DEG, lam, mu, psi=None, quartic_only=True):
        self.N, self.DEG, self.lam = N, DEG, np.array(lam, float)
        self.idx = {}
        self.G = []
        for d in range(4, DEG + 1, 2):
            for g in exps(2 * N, d):
                self.idx[g] = len(self.G)
                self.G.append(g)
        self.G = np.array(self.G, dtype=int)                    # columns: alpha_1..alpha_N, alpha'_1..alpha'_N
        self.al = self.G[:, :N]
        self.be = self.G[:, N:]
        self.deg = self.G.sum(1)
        j = np.arange(1, N + 1)
        self.p = (self.be - self.al) @ j
        self.D = (self.be - self.al) @ self.lam
        self.fast = np.abs(self.p) >= self.deg / 4
        assert np.all(np.sign(self.D[self.fast]) == np.sign(self.p[self.fast])) and np.all(np.abs(self.D[self.fast]) >= abs(self.p[self.fast]) / 2)
        self.damp = np.where(self.fast, np.abs(self.D), 0.0)
        self.sg = np.where(self.fast, np.sign(self.D), 0.0)
        # bracket table: {q^g1, q^g2} = -i sum_l (alpha_l beta'_l - alpha'_l beta_l) q^{g1+g2-e_l-e'_l}
        I, Jx, T, C = [], [], [], []
        n = len(self.G)
        for a in range(n):
            for b in range(n):
                if self.deg[a] + self.deg[b] - 2 > DEG:
                    continue
                for l in range(N):
                    c = self.al[a, l] * self.be[b, l] - self.be[a, l] * self.al[b, l]
                    if c:
                        t = self.G[a] + self.G[b]
                        t[l] -= 1
                        t[N + l] -= 1
                        I.append(a); Jx.append(b); T.append(self.idx[tuple(t)]); C.append(-1j * c)
        self.I, self.J, self.T, self.C = map(np.array, (I, Jx, T, C))
        # quartic mu * int G(y), y = sum (2 lam)^-1/2 (q+qbar) psi_j
        x = (np.arange(4000) + 0.5) * np.pi / 4000
        phi = np.array([np.sqrt(2 / np.pi) * np.sin(m * x) for m in j])
        self.P0 = np.zeros(n, complex)
        for tup in itertools.product(range(N), repeat=4):
            val = mu * 0.25 * np.prod(phi[list(tup)], axis=0).sum() * np.pi / 4000 * np.prod((2 * self.lam[list(tup)]) ** -0.5)
            for ch in itertools.product((0, 1), repeat=4):
                g = [0] * (2 * N)
                for m, c in zip(tup, ch):
                    g[m + c * N] += 1
                self.P0[self.idx[tuple(g)]] += val

    def bracket(self, A, B):
        out = np.zeros(len(self.G), complex)
        np.add.at(out, self.T, self.C * A[self.I] * B[self.J])
        return out

    def F(self, P):
        return -1j * self.sg * P

    def rhs(self, t, y):
        P = y
        return -self.damp * P + self.bracket(P, self.F(P))

    def flow(self, tmax=1.0):
        self.sol = solve_ivp(self.rhs, (0, tmax), self.P0, method="DOP853", rtol=1e-12, atol=1e-16, dense_output=True)
        return self.sol.y[:, -1]

    def evalH(self, P, z):                                      # z = (q, qbar) as 2N independent numbers
        N = self.N
        return np.sum(self.lam * z[:N] * z[N:]) + np.sum(P * np.prod(z[None, :] ** self.G, axis=1))

    def field(self, F, z):
        N = self.N
        out = np.zeros(2 * N, complex)
        for m in range(2 * N):
            e = self.G[:, m]
            H = self.G.copy()
            H[:, m] = np.maximum(e - 1, 0)
            d = np.sum(F * e * np.prod(z[None, :] ** H, axis=1))
            if m < N:
                out[m + N] = 1j * d                             # d/dt qbar_m = i dF/dq_m
            else:
                out[m - N] = -1j * d                            # d/dt q_m = -i dF/dqbar_m
        return out

    def Xi(self, z, tmax=1.0):
        f = lambda t, y: -self.field(self.F(self.sol.sol(t)), y)
        s = solve_ivp(f, (tmax, 0.0), z.astype(complex), method="DOP853", rtol=1e-13, atol=1e-18)
        return s.y[:, -1]

    def nk(self, P, i, rho, extra=0.0):
        N = self.N
        j = np.arange(1, N + 1)
        d = self.al + self.be
        Pi = np.prod(j[None, :] ** d.astype(float), axis=1)
        w = np.abs(P) * rho ** (self.deg - 2.0) * np.exp(extra * np.abs(self.p)) * Pi ** -1.5
        return np.array([k ** (4.0 - i) * np.sum(d[:, k - 1] * w) for k in j])


for N, DEG in [(2, 10), (3, 8), (4, 6)]:
    lam = np.arange(1, N + 1) + rng.uniform(-0.1, 0.1, N) / np.arange(1, N + 1)
    S = Sys(N, DEG, lam, mu=0.35)
    P1 = S.flow()
    # reality
    swap = [S.idx[tuple(np.concatenate([S.be[a], S.al[a]]))] for a in range(len(S.G))]
    print(f"N={N} DEG={DEG} #coeff={len(S.G)} #bracket terms={len(S.T)}; reality defect {np.abs(P1[swap]-P1.conj()).max():.1e};",
          f"degree 4: |P'_g - exp(-|D_g|) P_g| max = {np.abs(P1 - np.exp(-S.damp) * S.P0)[S.deg == 4].max():.1e}")
    q0 = (rng.normal(size=N) + 1j * rng.normal(size=N))
    q0 /= np.abs(q0).max()
    q0c = (rng.normal(size=2 * N) + 1j * rng.normal(size=2 * N))            # complex, not real point
    q0c /= np.abs(q0c).max()
    for name, z0 in [("real point", np.concatenate([q0, q0.conj()])), ("complex point", q0c)]:
        prev = None
        for h in [0.4, 0.4 / math.sqrt(2), 0.2]:
            z = h * z0
            X = S.Xi(z)
            e1 = abs(S.evalH(S.P0, X) - S.evalH(P1, z))
            e0 = abs(S.evalH(S.P0, X) - S.evalH(S.P0, z))
            slope = "" if prev is None else f" slope {math.log(prev / e1) / math.log(math.sqrt(2)):.2f}"
            prev = e1
            print(f"   {name}: |q|~{h:.3f}  |(N+P)oXi - (N+P')| = {e1:.3e}  (|(N+P)oXi-(N+P)| = {e0:.2e}){slope}  reality of Xi {np.abs(X[:N].conj()-X[N:]).max() if name=='real point' else float('nan'):.1e}")
    # symplecticity: Jacobian M of Xi: M^T J M = J  for the form  -i dq ^ dqbar
    z = 0.3 * np.concatenate([q0, q0.conj()])
    M = np.zeros((2 * N, 2 * N), complex)
    for m in range(2 * N):
        e = np.zeros(2 * N, complex); e[m] = 1e-4
        M[:, m] = (S.Xi(z + e) - S.Xi(z - e)) / 2e-4
    J = np.block([[np.zeros((N, N)), np.eye(N)], [-np.eye(N), np.zeros((N, N))]])
    print("   symplectic defect", np.abs(M.T @ J @ M - J).max(), " |M-1| =", np.abs(M - np.eye(2 * N)).max())
    # bound (3.3), i = 0
    for r in [0.05, 0.1]:                                     # r = e^{-6} rho
        rho = r * math.exp(6)
        eps = max(S.nk(S.P0, 0, rho).max(), S.nk(S.P0, 1, rho).max())
        lhs = S.nk(P1, 0, r, extra=0.25)
        print(f"   (3.2) eps = {eps:.3f} (rho={rho:.1f});  (3.3) lhs/(2 eps) = {lhs.max()/(2*eps):.2e} (truncated at degree {DEG})")
