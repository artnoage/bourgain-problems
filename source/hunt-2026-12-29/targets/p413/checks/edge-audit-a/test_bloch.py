"""Test of Proposition 28.4 at the golden frequency (own code, double precision; an illustration, not a proof).

A^phi_t(n,n+j) = e^{2 pi i n phi} alpha_j(t+n om) solves H'_{om,t}A = EA for all t if and only if L_phi alpha = E alpha,
 (L_phi alpha)_j(x) = e^{2 pi i phi} alpha_{j-1}(x+om) + e^{-2 pi i phi} alpha_{j+1}(x-om) - alpha_{j+1}(x) - alpha_{j-1}(x)
                      + lam F_{-j}(x) alpha_j(x),
a self-adjoint operator on L^2(R/Z; l^2(Z)); e^{2 pi i l x} alpha is an eigenfunction of L_{phi - l om} with the same E.
If the Bloch solutions are complete, L_phi (Fourier modes |m| <= M) has near f(k) one eigenvector for each m, localized near m,
and its energy satisfies rho(s) = +-(phi + m om) mod 1.  rho is computed from the exact cocycle with a smooth weight."""
import numpy as np
from math import pi
from exact_cocycle import *
from test_count import make, v1, f1, v3, f3, golden


def L_op(mod, phi, M, Jm):
    ms = np.arange(-M, M + 1); nm = len(ms); js = np.arange(-Jm, Jm + 1)
    g = 128; x = np.arange(g) / g
    H = np.zeros((len(js) * nm, len(js) * nm), dtype=complex)
    ph = np.exp(2j * pi * (phi + ms * mod.om))
    for a, j in enumerate(js):
        c = np.fft.fft(mod.F(-j, x) * np.ones(g)) / g
        B = c[(ms[:, None] - ms[None, :]) % g] * (np.abs(ms[:, None] - ms[None, :]) < g // 2)
        H[a * nm:(a + 1) * nm, a * nm:(a + 1) * nm] = mod.lam * B
        if a > 0:
            H[np.arange(a * nm, (a + 1) * nm), np.arange((a - 1) * nm, a * nm)] = ph - 1
        if a + 1 < len(js):
            H[np.arange(a * nm, (a + 1) * nm), np.arange((a + 1) * nm, (a + 2) * nm)] = np.conj(ph) - 1
    return H, ms, js


def rho_w(mod, s, t, N, W=4, J=3, y0=0.123):
    om = mod.om
    xs = [t + i * om for i in range(-6, N + 6)]
    Nj = N_rows(mod, s, xs, om, J, W=W, pad=2)
    u, w, X, it = fixed_point(mod, s, xs, om, Nj)
    y, inc = y0, []
    for i in range(6, N + 6):
        z = rot_lift_step(np.array([[1, 0], [u[i], 1 + w[i]]]), y)
        z = rot_lift_step(np.array([[1, mod.s_lam(s, xs[i] + om)], [0, 1]]), z)
        inc.append(z - y); y = z
    tt = (np.arange(N) + 1) / (N + 1)
    wt = np.exp(-1 / (tt * (1 - tt)))
    return float(np.dot(wt, inc) / wt.sum())


dist = lambda x: abs(x - round(x))


def one(arg):
    im, s, N = arg
    return rho_w(models[im][1], s, 0.2137, N)


models = (("cos, u=3, eta=.03/lam^2, lam=60", make(v3, lambda j: 3.0 if j == 0 else 0.0, golden, 60., 0.03)),
          ("general v, eta=.03/lam^2, lam=80", make(v1, f1, golden, 80., 0.03)))
M, Jm, m0 = 60, 3, 9
phi = 0.1377

if __name__ == "__main__":
    import multiprocessing as mp
    with mp.Pool() as pool:
        for im, (name, mod) in enumerate(models):
            H, ms, js = L_op(mod, phi, M, Jm)
            ev, U = np.linalg.eigh(H)
            f0 = mod.lam * mod.f(mod.k)
            near = np.nonzero(np.abs(ev - f0) < 0.3 * mod.lam)[0]
            print("%s: number of modes %d, number of eigenvalues near f(k) %d" % (name, len(ms), len(near)))
            rows = []
            for i in near:
                p = np.abs(U[:, i].reshape(len(js), len(ms))) ** 2
                pm = p.sum(axis=0); c = ms @ pm; spread = np.sqrt(((ms - c) ** 2) @ pm)
                if pm[abs(ms) <= m0].sum() > 0.05:
                    rows.append((c, spread, mod.lam * (ev[i] - f0), 1 - p[Jm].sum(), pm))
            rows.sort(key=lambda z: z[0])
            res = {N: pool.map(one, [(im, r[2], N) for r in rows], chunksize=1) for N in (500, 2000)}
            found = {}
            for k, (c, spread, s, off, pm) in enumerate(rows):
                r = res[2000][k]
                e, m = min((min(dist(r - (phi + m * mod.om)), dist(r + (phi + m * mod.om))), m) for m in ms[abs(ms) <= 40])
                r5 = res[500][k]
                e5 = min(dist(r5 - (phi + m * mod.om)), dist(r5 + (phi + m * mod.om)))
                found.setdefault(int(m), []).append(e)
                print("   centre %7.3f spread %6.3f s=%10.6f lam^2*(mass off the line)=%.3f rho(s)=%.9f m=%4d weight at m: %.2f error %.1e (orbit 2000), %.1e (orbit 500)" % (
                    c, spread, s, mod.lam ** 2 * off, r, m, pm[ms == m][0], e, e5))
            ok = all(len(found.get(m, [])) == 1 for m in range(-m0 + 1, m0))
            print("   every m in [-%d,%d] occurs exactly once: %s; largest error for these m: %.1e" % (m0 - 1, m0 - 1, ok, max(max(found.get(m, [9])) for m in range(-m0 + 1, m0))))
