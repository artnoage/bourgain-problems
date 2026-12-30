"""T6: a 'good' box for a Bernoulli potential with moderate parameters: K=1, p=1, r=4 (R=24, n=49).
Among many Bernoulli samples we take one with small theta and not too small denominators.
(a) pieces of (6.15) relative to m_b as functions of mu; (b) a true trajectory on a chain of 121 sites up to time T:
 int j ds, int j ds + [U_0], int j ds + [U_0+U_1]."""
import numpy as np, random, sys, time
from scipy.integrate import solve_ivp
import mpmath as mp
from scheme import Box
from t3_dynamics import FB, rhs
mp.mp.dps = 30

W = 10.0
VALS = np.array([0.0, 13.0, 31.0, 57.0, 92.0])


def score(V, r, R):
    n = len(V)
    A = np.diag(V) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    E, Q = np.linalg.eigh(A)
    cent = np.argmax(np.abs(Q), axis=0)
    d = np.abs(np.arange(n)[:, None] - cent[None, :])
    theta = np.abs(np.where(d >= r, Q, 0)).max()
    return theta, np.diff(E).min(), E, cent


def main():
    p, K, r = 1, 1, 4
    R = (4 * K + 2) * r; n = 2 * R + 1
    rng = np.random.default_rng(7)
    best = None
    for it in range(60000):
        Vlong = VALS[rng.integers(0, len(VALS), size=121)]
        box = Vlong[60 - R:60 + R + 1]
        th, gap, E, cent = score(box, r, R)
        if gap < 1e-3 or (np.abs(cent - R) <= r).sum() < 7:
            continue
        # moderately large denominators of order 4 among the near modes would cost time; first theta only
        if best is None or th < best[0]:
            best = (th, gap, Vlong.copy())
    th, gap, Vlong = best
    print('law uniform on {0,13,31,57,92}, box potential:', [int(v) for v in Vlong[60 - R:60 + R + 1]])
    t0 = time.time()
    B = FB(list(Vlong[60 - R:60 + R + 1]), p, K, r, mp.mpf(1))
    B.build(B.b + 1); B.to_float()
    kap = min(float(d[0]) for d in B.denoms if d[1] >= 1)
    print(f'theta={float(B.theta):.3g} gamma0={float(B.gamma0):.3g} kappa(measured)={kap:.3g} |N_j|={[len(z) for z in B.N]} monomials {[len(z) for z in B.U]} [{time.time()-t0:.0f}s]')
    rg = random.Random(3)
    print('   mu       |j|/m      |j+U_0\'|/m   |j+U_0\'+U_1\'|/m   |j-J_0|/m  |J_2|/m   |F|/m    |G|/m   |U|/m')
    base = [mp.sqrt(mp.mpf(rg.random())) * mp.expj(2 * mp.pi * mp.mpf(rg.random())) for _ in range(n + 2)]
    for lm in range(-7, 0):
        mu = mp.mpf(10) ** lm
        u = [z * mp.sqrt(mu) for z in base]
        T = B.test_point(u)
        # U_0 alone
        a, h, e = B.modes(u)
        I = mp.mpc(0, 1)
        adot = [-I * (B.E[i] * a[i] + B.lam * h[i] + e[i]) for i in range(n)]
        v, da, db = B.grad(B.U[0], a)
        dU0 = sum(da[i] * adot[i] + db[i] * adot[i].conjugate() for i in range(n))
        f = lambda z: f'{float(abs(z) / T["mb"]):9.2e}'
        print(f'{float(mu):8.0e} {f(T["j"])}  {f(T["j"]+dU0)}   {f(T["lhs"])}        {f(T["j"]-T["J0"])} {f(T["JK1"])} {f(sum(map(abs,T["F"])))} {f(sum(map(abs,T["G"])))} {f(T["U"])}', flush=True)
        assert abs(T['lhs'] - T['rhs']) < mp.mpf(10) ** (-20) * T['mb']
    # trajectory
    for mu in (1e-4, 1e-3, 1e-2):
        rr = np.random.default_rng(11)
        u0 = np.sqrt(mu / 3 * rr.random(121)) * np.exp(2j * np.pi * rr.random(121))
        z0 = np.concatenate([u0.real, u0.imag, [0.0]])
        Tm = 3000.0; ts = np.linspace(0, Tm, 3001)
        sol = solve_ivp(rhs(Vlong, 1.0, p, (60, 61)), (0, Tm), z0, method='DOP853', rtol=1e-11, atol=1e-16, t_eval=ts)
        uu = sol.y[:121] + 1j * sol.y[121:242]
        mb = np.sum(np.abs(uu[60 - R - 1:60 + R + 2]) ** 2, axis=0)
        Us = np.array([B.Uvals(uu[60 - R:60 + R + 1, k]).real for k in range(0, len(ts), 5)])
        J = sol.y[242][::5]
        d0 = J + Us[:, 0] - Us[0, 0]; d1 = d0 + Us[:, 1] - Us[0, 1]
        sup = np.max(np.abs(uu[60 - R - 1:60 + R + 2]) ** 2)
        print(f'trajectory: initial mu/3 with mu={mu:g}, sup |u|^2 on box and time {sup:.2e}; T={Tm:g}: sup|int j|/m={np.max(np.abs(J))/mb[0]:.2e}, '
              f'sup|int j+[U_0]|/m={np.max(np.abs(d0))/mb[0]:.2e}, sup|int j+[U_0+U_1]|/m={np.max(np.abs(d1))/mb[0]:.2e}', flush=True)


if __name__ == '__main__':
    main()
