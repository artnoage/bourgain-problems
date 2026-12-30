"""T2: the bounds (6.13), (6.14), (6.7) with *measured* theta, kappa, gamma_0 (30 digits).
The proof of Lemma 10 uses only (L),(G),(N), n=2R+1, R=(4K+2)r, kappa<=1, gamma_0<=1 and Gamma<=1/2.
For each sample: mu is chosen such that Gamma = given value (<=1/2), u random with |u|^2<=mu, and also a few
'adversarial' u (all |u|^2=mu, phases aligned with one or two modes)."""
import random, sys, time
import mpmath as mp
from scheme import Box
mp.mp.dps = 30


def C9(p):
    return 20 * p + 24


def run(p, K, r, vals, seed, lam=mp.mpf(1), Gam=mp.mpf('0.5'), npts=6, choose=1):
    rng = random.Random(seed)
    n = 2 * (4 * K + 2) * r + 1
    best = None
    for _ in range(choose):
        V = [rng.choice(vals) for _ in range(n)]
        B = Box(V, p, K, r, lam)
        if best is None or B.theta < best.theta:
            best = B
    B = best
    t0 = time.time()
    x = B.b + rng.choice([-1, 1])
    J, U = B.build(x)
    ks = [d for d in B.denoms if d[1] >= 1]
    kappa = min([mp.mpf(1)] + [d[0] for d in ks])
    gamma0 = min(mp.mpf(1), B.gamma0)
    theta = B.theta
    n1 = n + 2
    m = 2 * p * K + 2
    # (6.13)
    r613 = 0
    for j in range(K + 1):
        for i in B.N[j]:
            full = B.h_poly(i, list(range(n))) if n <= 13 and p == 1 else None
            if full is None:
                break
            part = B.h_poly(i, B.N[j + 1])
            diff = sum(abs(c - part.get(k, 0)) for k, c in full.items())
            r613 = max(r613, diff / ((2 * p + 2) * mp.mpf(n) ** (p + mp.mpf(3) / 2) * theta))
    # (6.14)
    r614 = [B.norm(U[0]) / (2 * n / gamma0)]
    for j in range(1, K + 1):
        if B.norm(U[j - 1]) == 0 or B.norm(J[j]) == 0:
            continue
        r614.append(B.norm(U[j]) / (B.norm(J[j]) / kappa))
        r614.append(B.norm(J[j]) / (2 * (p * K + 1) * abs(lam) * mp.mpf(n) ** (p + 1) * B.norm(U[j - 1])))
    # mu from Gamma
    mu = (Gam * kappa / (2 * (p * K + 1) * mp.mpf(n) ** (p + 1) * abs(lam))) ** (mp.mpf(1) / p) / n1
    CU = 4 * n / gamma0
    delta = 2 * n / gamma0 * Gam ** (K + 1) + C9(p) * K * mp.mpf(n) ** 1.5 / gamma0 * theta
    rU = rd = 0
    pieces = [0, 0, 0, 0]
    for it in range(npts):
        u = []
        N0 = B.N[0] or list(range(n)); i0 = rng.choice(N0); i1 = rng.choice(N0)
        for y in range(n + 2):
            ph = mp.mpf(rng.random()) * 2 * mp.pi
            if it % 3 == 0:
                rho = mp.mpf(rng.random())
            elif it % 3 == 1:
                rho = mp.mpf(1)
            else:
                rho = mp.mpf(1)
                if 1 <= y <= n:
                    z = B.phi[i0][y - 1] + mp.mpc(0, 1) * B.phi[i1][y - 1]
                    ph = mp.arg(z) if z != 0 else ph
            u.append(mp.sqrt(rho * mu) * mp.mpc(mp.cos(ph), mp.sin(ph)))
        T = B.test_point(u)
        rU = max(rU, abs(T['U']) / (CU * T['mb']))
        rd = max(rd, abs(T['lhs']) / (delta * T['mb']))
        assert abs(T['lhs'] - T['rhs']) < mp.mpf(10) ** (-22) * (abs(T['j']) + abs(T['dU']) + 1)
        pieces = [max(pieces[0], abs(T['j'] - T['J0']) / T['mb']), max(pieces[1], abs(T['JK1']) / T['mb']),
                  max(pieces[2], sum(map(abs, T['F'])) / T['mb']), max(pieces[3], sum(map(abs, T['G'])) / T['mb'])]
    f = lambda z: mp.nstr(z, 3)
    print(f"p={p} K={K} r={r} n={n} vals={vals} theta={f(theta)} gamma0={f(gamma0)} kappa={f(kappa)} mu={f(mu)} "
          f"(6.13):{f(r613)} (6.14):{[f(z) for z in r614]} |U|/(C_U m_b)={f(rU)} |j+U'|/(delta m_b)={f(rd)} "
          f"pieces/m_b [j-J0,J_K+1,F,G]={[f(z) for z in pieces]} [{time.time()-t0:.0f}s]", flush=True)
    return rU, rd


if __name__ == '__main__':
    W = 0
    for seed in range(8):
        W = max(W, *run(1, 1, 1, [-1, 1], 100 + seed))
    for seed in range(6):
        W = max(W, *run(1, 1, 1, [0, 10], 200 + seed, choose=20))
    for seed in range(4):
        W = max(W, *run(1, 1, 1, [0, 7, 19, 40, 77], 300 + seed, choose=40))
    for seed in range(3):
        W = max(W, *run(2, 1, 1, [0, 7, 19, 40, 77], 400 + seed, choose=40, npts=3))
    for seed in range(2):
        W = max(W, *run(1, 1, 2, [0, 7, 19, 40, 77], 500 + seed, choose=40, npts=3))
    for seed in range(2):
        W = max(W, *run(1, 2, 1, [0, 7, 19, 40, 77], 600 + seed, choose=40, npts=3))
    print('largest quotient:', mp.nstr(W, 5))
