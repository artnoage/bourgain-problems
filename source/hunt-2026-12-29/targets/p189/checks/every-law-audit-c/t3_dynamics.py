"""T3: true trajectories of the DNLS (double precision, DOP853).
(a) isolated chain of 7 sites, all modes near: j + d/dt(U_0+..+U_K) = J_{K+1} exactly.  Compare
    int_0^t j ds  with  -[U]  for K=0,1,2,3 and several amplitudes.
(b) chain of 61 sites with Bernoulli potential, box of 13 or 25 sites in the middle, near-mode sets as in the text;
    compare |int j + [U]| with delta * int m_b (measured theta,kappa,gamma_0), as in (6.7)."""
import numpy as np, random, sys
from scipy.integrate import solve_ivp
import mpmath as mp
from scheme import Box
mp.mp.dps = 30


def rhs(V, lam, p, bond):
    n = len(V)
    b, x = bond
    def f(t, z):
        u = z[:n] + 1j * z[n:2 * n]
        Hu = V * u
        Hu[1:] += u[:-1]; Hu[:-1] += u[1:]
        du = -1j * (Hu + lam * np.abs(u) ** (2 * p) * u)
        j = 2 * (np.conj(u[b]) * u[x]).imag
        return np.concatenate([du.real, du.imag, [j]])
    return f


class FB(Box):
    """float evaluation of U on a trajectory"""
    def to_float(self):
        self.Uf = []
        for F in self.U:
            keys = [(A, B) for (A, B), c in F.items()]
            c = np.array([float(F[k]) for k in keys])
            A = np.array([k[0] for k in keys]); B = np.array([k[1] for k in keys])
            self.Uf.append((c, A, B))
        self.ph = np.array([[float(z) for z in f] for f in self.phi])

    def Uvals(self, ubox):
        a = self.ph @ ubox
        out = []
        for c, A, B in self.Uf:
            if len(c) == 0:
                out.append(0.0); continue
            out.append(np.sum(c * np.prod(a[A], axis=1) * np.prod(np.conj(a[B]), axis=1)))
        return np.array(out)


def part_a():
    p, lam = 1, 1.0
    rng = random.Random(5)
    for sample in range(3):
        V = [rng.choice([-1.0, 1.0]) for _ in range(7)]
        # fake box: r arbitrary, all modes near
        B = FB.__new__(FB)
        B.p, B.K, B.r, B.R, B.n, B.conv = p, 3, 1, 3, 7, mp.mpf
        B.lam = mp.mpf(lam); B.V = [mp.mpf(v) for v in V]
        from scheme import eig
        B.E, B.phi = eig(V)
        B.b = 3; B.cent = [0] * 7; B.N = [list(range(7))] * 5
        B.build(4); B.to_float()
        den = sorted(B.denoms)[0]
        print(f"(a) sample {sample}: V={V}, smallest denominator {float(den[0]):.4g} (order {den[1]}), monomials {[len(z) for z in B.U]}")
        for amp2 in (1e-3, 1e-2, 3e-2):
            u0 = np.array([np.sqrt(amp2 * rng.random()) * np.exp(2j * np.pi * rng.random()) for _ in range(7)])
            z0 = np.concatenate([u0.real, u0.imag, [0.0]])
            T = 2000.0
            ts = np.linspace(0, T, 401)
            sol = solve_ivp(rhs(np.array(V), lam, p, (3, 4)), (0, T), z0, method='DOP853', rtol=1e-13, atol=1e-15, t_eval=ts)
            U0 = B.Uvals(u0)
            res = np.zeros((len(ts), 5))
            for k in range(len(ts)):
                u = sol.y[:7, k] + 1j * sol.y[7:14, k]
                Uk = B.Uvals(u) - U0
                I = sol.y[14, k]
                res[k, 0] = I
                res[k, 1:] = [I + np.sum(Uk[:q + 1]).real for q in range(4)]
            mass = np.sum(np.abs(u0) ** 2)
            mt = np.sum(sol.y[:7, -1] ** 2 + sol.y[7:14, -1] ** 2)
            print(f"   mu={amp2:g}: sup_t|int j|/M={np.max(np.abs(res[:,0]))/mass:.3g};  sup_t|int j+[U_0+..+U_K]|/M, K=0..3: "
                  + ", ".join(f"{np.max(np.abs(res[:,q+1]))/mass:.3g}" for q in range(4)) + f";  mass error {abs(mt-mass)/mass:.1e}", flush=True)


def part_b():
    p, lam = 1, 1.0
    for (K, r, vals, seed) in ((1, 1, [-1.5, 1.5], 1), (1, 1, [0, 6], 2), (1, 2, [0, 7, 19, 40, 77], 3)):
        rng = random.Random(seed)
        n = 2 * (4 * K + 2) * r + 1
        best = None
        for _ in range(60):
            V = [float(rng.choice(vals)) for _ in range(61)]
            B = FB(V[30 - (n - 1) // 2:30 + (n - 1) // 2 + 1], p, K, r, mp.mpf(lam))
            if len(B.N[0]) >= 2 and (best is None or B.theta < best[1].theta):
                best = (V, B)
        V, B = best
        B.build(B.b + 1); B.to_float()
        kappa = min([1.0] + [float(d[0]) for d in B.denoms if d[1] >= 1]); g0 = min(1.0, float(B.gamma0)); th = float(B.theta)
        n1 = n + 2
        for frac in (0.5, 0.05):
            mu = frac * kappa / (2 * (p * K + 1) * n ** (p + 1)) / n1
            Gam = frac
            u0 = np.array([np.sqrt(mu / 4 * rng.random()) * np.exp(2j * np.pi * rng.random()) for _ in range(61)])
            z0 = np.concatenate([u0.real, u0.imag, [0.0]])
            T = 500.0; ts = np.linspace(0, T, 1001)
            sol = solve_ivp(rhs(np.array(V), lam, p, (30, 31)), (0, T), z0, method='DOP853', rtol=1e-12, atol=1e-18, t_eval=ts)
            uu = sol.y[:61] + 1j * sol.y[61:122]
            mb = np.sum(np.abs(uu[30 - (n - 1) // 2 - 1:30 + (n - 1) // 2 + 2]) ** 2, axis=0)
            sup = np.max(np.abs(uu[30 - (n - 1) // 2 - 1:30 + (n - 1) // 2 + 2]) ** 2)
            Us = np.array([np.sum(B.Uvals(uu[30 - (n - 1) // 2:30 + (n - 1) // 2 + 1, k])).real for k in range(len(ts))])
            I = sol.y[122]
            delta = 2 * n / g0 * Gam ** (K + 1) + 44 * K * n ** 1.5 / g0 * th
            CU = 4 * n / g0
            cum = np.concatenate([[0], np.cumsum(0.5 * (mb[1:] + mb[:-1]) * np.diff(ts))])
            q = np.abs(I + Us - Us[0])[1:] / (delta * cum[1:])
            print(f"(b) K={K} r={r} n={n} vals={vals} theta={th:.3g} kappa={kappa:.3g} gamma0={g0:.3g} mu={mu:.3g} (sup|u|^2 on the box {sup:.3g}, allowed {sup<=mu}) "
                  f"sup|int j|/m={np.max(np.abs(I))/mb[0]:.3g} sup|int j+[U]|/m={np.max(np.abs(I+Us-Us[0]))/mb[0]:.3g} "
                  f"max quotient (6.7) integrated {np.max(q):.3g}, max|U|/(C_U m) {np.max(np.abs(Us)/(CU*mb)):.3g}", flush=True)


if __name__ == '__main__':
    part_a()
    part_b()
