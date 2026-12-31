"""Numerical test of the variational part of the proof of Theorem B on T, discretised by N points.
V(M) = max over P_delta of (int H dnu - D(nu||dx)) = min over real h without constant term of log int e^(H-h) + delta*||h^||_1.
Checks:
 (i)   optimality (duality gap), |nu^| <= delta, Act(M);
 (ii)  Lemma 2.1 of [BE] with Pi_M = projection onto span(Act(M) u {0}): second order lower bound;
 (iii) d/dt E V(M(t)) >= (kappa^2 d/2)(1 - E omega(M(t))) (Lemma 2.2 of [BE] with Pi_M), by common random numbers;
 (iv)  E D_M <= y d,  E log sum|nu_M^|^4 <= (2 beta + 4 y) d,  E log iint e^{2k^2X} dnu_M dnu_M <= (beta + 2y) d."""
import numpy as np, math, sys, time
rng = np.random.default_rng(3)
N = 96
x = 2 * np.pi * np.arange(N) / N
KM = N // 2 - 1
ks = np.arange(1, KM + 1)


def synth(c):                                   # real h from coefficients c_k, k = 1..KM  (batch, KM)
    full = np.zeros(c.shape[:-1] + (N,), complex)
    full[..., 1:KM + 1] = c
    return 2 * (np.fft.ifft(full, axis=-1) * N).real


def solve(H, delta, iters=6000, tol=1e-11):
    """batch FISTA with restart; returns c, density g (mean 1), V upper (dual) value and primal value"""
    B = H.shape[0]
    c = np.zeros((B, KM), complex); z = c.copy(); th = np.ones(B)
    def dens(cc):
        E = H - synth(cc)
        m = E.max(-1, keepdims=True)
        W = np.exp(E - m); s = W.mean(-1, keepdims=True)
        return W / s, (np.log(s) + m)[:, 0]
    for it in range(iters):
        g, _ = dens(z)
        L = 2.0 * g.max(-1, keepdims=True) * 1.0
        gh = np.fft.fft(g, axis=-1)[..., 1:KM + 1] / N        # nu^(k)
        u = z + 2 * gh / L
        a = np.abs(u)
        cn = u * np.maximum(0, 1 - 2 * delta / L / np.maximum(a, 1e-300))
        # restart test
        inner = ((z - cn).conj() * (cn - c)).real.sum(-1)
        rs = inner > 0
        tn = (1 + np.sqrt(1 + 4 * th ** 2)) / 2
        beta = np.where(rs, 0, (th - 1) / tn); tn = np.where(rs, 1, tn)
        z = cn + beta[:, None] * (cn - c)
        diff = np.abs(cn - c).max()
        c, th = cn, tn
        if diff < tol and it > 50:
            break
    g, lz = dens(c)
    Vd = lz + 2 * delta * np.abs(c).sum(-1)
    return c, g, Vd, it


def primal(H, g):
    return (H * g).mean(-1) - (g * np.log(np.maximum(g, 1e-300))).mean(-1)


def omega_of(g, act, A):
    """||Pi_M a||^2 averaged over a in A; act: list of active k > 0"""
    T = [0] + [k for k in act] + [-k for k in act]
    ch = np.exp(1j * np.outer(T, x))
    G = (ch * g / N) @ ch.conj().T
    aa = np.exp(1j * np.outer(A, x))
    R = (aa * g / N) @ ch.conj().T                       # <a, chi>
    X = np.linalg.solve(G.T, R.T).T                      # coefficients: sum_j X_j G_{j i} = R_i
    val = np.einsum("aj,aj->a", X, R.conj()).real
    return val.mean(), T


def main(A, delta, kappa, samples=400, nt=11):
    A = np.array(A)
    chA = np.exp(1j * np.outer(A, x))
    fine = np.exp(1j * np.outer(A, 2 * np.pi * np.arange(1024) / 1024))
    gs = rng.normal(size=(20000, len(A))) + 1j * rng.normal(size=(20000, len(A)))
    d = np.abs(gs @ fine).max(-1).mean() ** 2 / len(A)
    K = len(A) / d
    Xf = chA.real.sum(0) / K
    F = lambda s: math.log(np.exp(s * Xf).mean())
    beta = F(3 * kappa ** 2) / d
    print("A =", list(A), "delta", delta, "kappa", kappa, " d =", round(d, 3), " K =", round(K, 3), " beta =", round(beta, 3))
    # Brownian paths
    ts = np.linspace(0, 1, nt)
    inc = (rng.normal(size=(samples, nt - 1, len(A))) + 1j * rng.normal(size=(samples, nt - 1, len(A)))) * math.sqrt(ts[1])
    W = np.concatenate([np.zeros((samples, 1, len(A))), inc.cumsum(1)], 1)
    u = []; om = []; ED = []; E4 = []; E2 = []; nact = []; gap = 0; big = 0
    for j, t in enumerate(ts):
        M = kappa / math.sqrt(K) * W[:, j]
        H = (M @ chA).real
        c, g, V, it = solve(H, delta)
        gap = max(gap, (V - primal(H, g)).max())
        gh = np.abs(np.fft.fft(g, axis=-1)[:, 1:KM + 1]) / N
        big = max(big, gh.max() - delta)
        lz = np.log(np.exp(H).mean(-1))
        dm = np.exp(H) / np.exp(H).mean(-1, keepdims=True)
        fh = np.abs(np.fft.fft(dm, axis=-1)) / N
        E4.append(np.log((fh ** 4).sum(-1)).mean())
        # iint e^{2k^2 X(x-x')} dnu_M dnu_M through the convolution
        conv = np.fft.ifft(np.abs(np.fft.fft(dm, axis=-1)) ** 2, axis=-1).real / N     # density of x-x'
        E2.append(np.log((conv * np.exp(2 * kappa ** 2 * Xf)).mean(-1)).mean())
        o = []; na = []
        for i in range(samples):
            act = [int(k) for k in ks if gh[i, k - 1] > delta - 1e-6]
            val, T = omega_of(g[i], act, A)
            o.append(val); na.append(len(T) - 1)
        om.append(np.mean(o)); nact.append(np.mean(na)); u.append(V.mean()); ED.append((lz - V).mean())
    u = np.array(u); om = np.array(om)
    y = kappa ** 2 * ts / 2 - u / d
    print("   duality gap <=", "%.1e" % gap, "  max |nu^| - delta =", "%.1e" % big)
    ok = True
    for j in range(nt - 1):
        lhs = (u[j + 1] - u[j]) / ts[1]
        rhs = kappa ** 2 * d / 2 * (1 - (om[j] + om[j + 1]) / 2)
        print("   t=%.2f u=%.4f y=%.4f  slope %.4f >= %.4f (1-omega bound)   E#Act %.1f  omega %.3f   E D %.3f <= y d %.3f   E log sum4 %.3f <= %.3f   E2 %.3f <= %.3f"
              % (ts[j], u[j], y[j], lhs, rhs, nact[j], om[j], ED[j], y[j] * d, E4[j], (2 * beta + 4 * y[j]) * d, E2[j], (beta + 2 * y[j]) * d))
    # (ii) second order lower bound at t = 1
    M = kappa / math.sqrt(K) * W[:, -1]
    H = (M @ chA).real
    c, g, V, it = solve(H, delta)
    xi = rng.normal(size=(samples, len(A))) + 1j * rng.normal(size=(samples, len(A)))
    xi /= np.abs(xi).sum(-1, keepdims=True)
    worst = 9
    for eps in (0.05, 0.02):
        Hx = (xi @ chA).real
        _, _, Vp, _ = solve(H + eps * Hx, delta)
        lin = (Hx * g).mean(-1)
        q = (Vp - V - eps * lin) / eps ** 2
        gh = np.abs(np.fft.fft(g, axis=-1)[:, 1:KM + 1]) / N
        mins = 9; ratio = []
        for i in range(samples):
            act = [int(k) for k in ks if gh[i, k - 1] > delta - 1e-6]
            T = [0] + act + [-k for k in act]
            ch = np.exp(1j * np.outer(T, x))
            G = (ch * g[i] / N) @ ch.conj().T
            r = (Hx[i] * g[i] / N) @ ch.conj().T
            X = np.linalg.solve(G.T, r)
            f2 = (Hx[i] ** 2 * g[i]).mean() - (X @ r.conj()).real
            mins = min(mins, q[i] - 0.5 * f2)
        print("   Lemma 2.1: eps =", eps, " min over samples of (V(M+eps xi)-V(M)-eps lin)/eps^2 - |f|^2/2 =", "%.4f" % mins)


t0 = time.time()
main([1, 2, 3, 4, 5, 6], 0.3, 1.0)
main([1, 2, 3, 5, 8, 13], 0.15, 1.0)
main([1, 4, 5, 7, 11, 12, 16, 18], 0.1, 0.8)
print("seconds", round(time.time() - t0, 1))
