"""T1: identity (6.15) and the symmetry properties in 50-digit arithmetic, small boxes."""
import random, sys, time
import mpmath as mp
from scheme import Box
mp.mp.dps = 50


def rnd(n, amp, rng):
    out = []
    for _ in range(n):
        rho = mp.mpf(rng.random()); ph = mp.mpf(rng.random()) * 2 * mp.pi
        out.append(mp.sqrt(rho) * amp * mp.mpc(mp.cos(ph), mp.sin(ph)))
    return out


def run(p, K, r, vals, seed, lam=mp.mpf('0.37'), amp=mp.mpf('0.8'), npts=3):
    rng = random.Random(seed)
    n = 2 * (4 * K + 2) * r + 1
    V = [rng.choice(vals) for _ in range(n)]
    t0 = time.time()
    B = Box(V, p, K, r, lam)
    for x in (B.b - 1, B.b + 1):
        J, U = B.build(x)
        sj = max(B.swap_defect(F, -1) / (1 + B.norm(F)) for F in J)
        su = max(B.swap_defect(F, +1) / (1 + B.norm(F)) for F in U)
        den = min(B.denoms)
        worst = 0
        for _ in range(npts):
            u = rnd(n + 2, amp, rng)
            T = B.test_point(u)
            size = abs(T['j']) + abs(T['dU']) + abs(T['JK1']) + sum(map(abs, T['F'])) + sum(map(abs, T['G']))
            worst = max(worst, abs(T['lhs'] - T['rhs']) / size, abs(T['U'].imag) / (abs(T['U']) + size))
        print(f"p={p} K={K} r={r} n={n} x-b={x-B.b:+d} |N_j|={[len(z) for z in B.N]} monomials U:{[len(z) for z in U]} "
              f"antisym(J) {mp.nstr(sj,3)} sym(U) {mp.nstr(su,3)} diag(J) {mp.nstr(B.maxdiag,3)} min|f| {mp.nstr(den[0],4)} (order {den[1]}) "
              f"rel. defect of (6.15), Im U: {mp.nstr(worst,3)}  [{time.time()-t0:.1f}s]", flush=True)


if __name__ == '__main__':
    run(1, 1, 1, [-1, 1], 1)
    run(1, 1, 1, [0, 3], 2)
    run(1, 1, 1, [-1.5, 1.5], 3)
    run(2, 1, 1, [-1, 1], 4)
    run(1, 1, 2, [0, 4], 5, npts=2)
    run(1, 2, 1, [-1, 1], 6, npts=1)
