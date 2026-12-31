"""(3.8) for DISCONTINUOUS kernels with large influences on cyclic groups, and the whole chain of Steps 4 to 6.

Part 1.  G = Z_N cyclic, two letters, T_w = mixture of point masses at step functions of w (constant on products of arcs
         [j/M,(j+1)/M)).  nu^t is computed as the law of y+s-s' (Gauss-Legendre in w on every cell, exact measure of the
         W-cells) and compared with sum_n |a(chi,n)|^2 N^t^(chi,n).
Part 2.  G = Z_q^r, blocks A_x of coordinates; the j-th coordinate of g is  [w_x rounded] + noise_j; so the influences are large
         and unequal.  Everything with psi(S_x), weights u_b = beta^2/|a(b,x)|^2, eps_b random.  Checked: (3.8), nu^t >= 0,
         max|nu^t^| <= max|N^t^|, int int p^t dnu^t dt = beta^2 sqrt(d)/4 sum_x int S_x conj psi(S_x), and
         S conj psi(S) = min(|S|,|S|^2).
"""
import itertools
import numpy as np

rng = np.random.default_rng(1)
GLx, GLw = np.polynomial.legendre.leggauss(16)
GLx = (GLx + 1) / 2; GLw = GLw / 2                       # nodes and weights on [0,1]
e = lambda u: np.exp(2j * np.pi * u)
psi = lambda u: u / np.maximum(1, np.abs(u))

def arc_coeff(M, n):
    """int over the arc [j/M,(j+1)/M) of w^n, as a vector in j"""
    j = np.arange(M)
    if n == 0: return np.full(M, 1 / M, dtype=complex)
    return (e(n * (j + 1) / M) - e(n * j / M)) / (2j * np.pi * n)

def part1(N, M, comps, structured):
    G = np.arange(N)
    ch = e(np.outer(G, G) / N)                            # ch[c,g]
    # kernel: sum_i p_i delta_{g_i(w)}
    p = rng.dirichlet(np.ones(comps))
    gs = []
    for i in range(comps):
        if structured:                                    # g(w) = u*floor(M w1) + v*floor(M w2): large influences
            u, v = rng.integers(0, N, 2)
            J = np.arange(M)
            gs.append((u * J[:, None] + v * J[None, :]) % N)
        else:
            gs.append(rng.integers(0, N, (M, M)))
    That = sum(pi * np.conj(ch[:, g]) for pi, g in zip(p, gs))       # That[c,j1,j2]
    a = {}
    for n1 in (-1, 0, 1):
        for n2 in (-1, 0, 1):
            a[n1, n2] = np.einsum('cjk,j,k->c', That, arc_coeff(M, n1), arc_coeff(M, n2))
    # law of s on each cell
    Tm = np.zeros((N, M, M))
    for pi, g in zip(p, gs):
        for j in range(M):
            for k in range(M):
                Tm[g[j, k], j, k] += pi
    # discrete correlation  D[i1,i2][r] = M^-2 sum_{j,k} sum_{s-s'=r} T_{(j+i1,k+i2)}(s) T_{(j,k)}(s')
    D = np.zeros((M, M, N))
    for i1 in range(M):
        for i2 in range(M):
            Sh = np.roll(np.roll(Tm, -i1, axis=1), -i2, axis=2)
            for r in range(N):
                D[i1, i2, r] = np.sum(np.roll(Sh, -r, axis=0) * Tm) / M ** 2      # s = s'+r
    Psi = np.array([psi((rng.normal(size=N) + 1j * rng.normal(size=N)) * 1.3) for _ in range(2)])
    t = e(rng.random(2))
    nu = np.zeros(N)
    # w = ((i1+l1)/M,(i2+l2)/M); W uniform; the cell of wW is shifted by i or i+1 with probabilities 1-l, l
    for i1 in range(M):
        for l1, q1 in zip(GLx, GLw):
            for i2 in range(M):
                for l2, q2 in zip(GLx, GLw):
                    w1, w2 = e((i1 + l1) / M), e((i2 + l2) / M)
                    R = ((1 - l1) * (1 - l2) * D[i1, i2] + l1 * (1 - l2) * D[(i1 + 1) % M, i2]
                         + (1 - l1) * l2 * D[i1, (i2 + 1) % M] + l1 * l2 * D[(i1 + 1) % M, (i2 + 1) % M])
                    Nt = (1 + 0.5 * (t[0] * w1 * Psi[0]).real) * (1 + 0.5 * (t[1] * w2 * Psi[1]).real)
                    # law of y+r, y with density Nt/N
                    conv = np.array([np.sum(Nt * R[(g - G) % N]) for g in range(N)]) / N
                    nu += conv * q1 * q2 / M ** 2
    assert nu.min() > -1e-14 and abs(nu.sum() - 1) < 1e-12
    nuhat = np.conj(ch) @ nu
    rhs = np.zeros(N, dtype=complex); mx = 0
    for (n1, n2), ac in a.items():
        f = np.ones(N, dtype=complex)
        for n, P in ((n1, Psi[0]), (n2, Psi[1])):
            if n == 1: f = f * P
            if n == -1: f = f * np.conj(P)
        Nh = (np.conj(ch) @ f) / N * 4.0 ** (-(abs(n1) + abs(n2))) * t[0] ** n1 * t[1] ** n2
        rhs += np.abs(ac) ** 2 * Nh
        Nh2 = Nh.copy()
        if (n1, n2) == (0, 0): Nh2[0] = 0
        mx = max(mx, np.abs(Nh2).max())
    err = np.abs(nuhat - rhs).max()
    l2 = max(sum(abs(a[n][c]) ** 2 for n in a) for c in range(N))
    infl = max(np.abs(a[1, 0]).max(), np.abs(a[0, 1]).max())
    assert l2 <= 1 + 1e-12 and np.abs(nuhat[1:]).max() <= mx + 1e-13
    return err, infl, np.abs(nuhat[1:]).max(), mx

def part2(q, d, seed):
    """G = Z_q^{2d}; letters 0,1; block x = coordinates x*d .. x*d+d-1"""
    r = np.random.default_rng(seed)
    dim = 2 * d
    pts = np.array(list(itertools.product(range(q), repeat=dim)))
    nG = len(pts)
    zeta = e(np.arange(q) / q)
    # characters b_{x,j}: g -> zeta^{g_j}
    B = zeta[pts].T                                       # B[j,g]
    noise = r.dirichlet(np.concatenate(([6.0], 0.5 * np.ones(q - 1))), size=dim)     # noise[j,.]
    # influence of letter x on b_j (j in block x): int w_x conj(E zeta^{coord}) dw_x,  coord = floor(q u) + noise
    lam = np.array([np.sum(noise[j] * np.conj(zeta)) for j in range(dim)])
    arc = arc_coeff(q, 1)
    infl = np.array([lam[j] * np.sum(arc * np.conj(zeta)) for j in range(dim)])
    beta = 0.999 * np.abs(infl).min()
    u = beta ** 2 / np.abs(infl) ** 2
    eps = e(r.random(dim))
    S = [d ** -0.5 * sum(eps[j] * B[j] for j in range(x * d, x * d + d)) for x in (0, 1)]
    Su = [d ** -0.5 * sum(u[j] * eps[j] * B[j] for j in range(x * d, x * d + d)) for x in (0, 1)]
    for x in (0, 1):
        assert np.allclose(S[x] * np.conj(psi(S[x])), np.minimum(np.abs(S[x]), np.abs(S[x]) ** 2))
    # law of noise-noise' in each coordinate
    diff = np.array([[sum(noise[j][(k + l) % q] * noise[j][l] for l in range(q)) for k in range(q)] for j in range(dim)])
    shape = (q,) * dim
    def convolve_noise(f):
        f = f.reshape(shape)
        for j in range(dim):
            g = np.zeros_like(f)
            for k in range(q):
                g += diff[j, k] * np.roll(f, k, axis=j)
            f = g
        return f
    def shift(f, x, k):
        return np.roll(f, (k,) * d, axis=tuple(range(x * d, x * d + d)))
    avg = 0; worst = 0; mx_all = 0; nu_all = 0; sup_int = 0; sup_norm = 0
    for t0 in range(4):
        for t1 in range(4):
            t = (1j ** t0, 1j ** t1)
            nu = np.zeros(shape)
            # N^t is a product, but we do not use this: loop over cells and nodes
            for i1 in range(q):
                for l1, q1 in zip(GLx[::1], GLw):
                    w1 = e((i1 + l1) / q)
                    F1 = 1 + 0.5 * (t[0] * w1 * psi(S[0])).real
                    for i2 in range(q):
                        # integrate the second variable with the same nodes, vectorised by hand
                        for l2, q2 in zip(GLx, GLw):
                            w2 = e((i2 + l2) / q)
                            Nt = (F1 * (1 + 0.5 * (t[1] * w2 * psi(S[1])).real)).reshape(shape) / nG
                            a1 = (1 - l1) * shift(Nt, 0, i1) + l1 * shift(Nt, 0, i1 + 1)
                            nu += q1 * q2 / q ** 2 * ((1 - l2) * shift(a1, 1, i2) + l2 * shift(a1, 1, i2 + 1))
            nu = convolve_noise(nu)
            assert nu.min() > -1e-15 and abs(nu.sum() - 1) < 1e-10
            nuhat = np.fft.fftn(nu)                       # sum nu(g) zeta^{-c.g}
            # right side of (3.8); a(chi,n) = prod_j conj-mean(noise_j)(chi_j) * prod_x arcs
            cs = np.array(list(itertools.product(range(q), repeat=dim)))
            nm = np.array([[np.sum(noise[j] * np.conj(zeta) ** c) for c in range(q)] for j in range(dim)])
            pn = np.prod(np.abs(nm[np.arange(dim), cs]) ** 2, axis=1)
            sums = [cs[:, x * d:x * d + d].sum(axis=1) % q for x in (0, 1)]
            rhs = np.zeros(nG, dtype=complex); mx = 0
            for n1 in (-1, 0, 1):
                for n2 in (-1, 0, 1):
                    A1 = np.array([abs(np.sum(arc_coeff(q, n1) * np.conj(zeta) ** c)) ** 2 for c in range(q)])[sums[0]]
                    A2 = np.array([abs(np.sum(arc_coeff(q, n2) * np.conj(zeta) ** c)) ** 2 for c in range(q)])[sums[1]]
                    f = np.ones(nG, dtype=complex)
                    for n, Sx in ((n1, S[0]), (n2, S[1])):
                        if n == 1: f = f * psi(Sx)
                        if n == -1: f = f * np.conj(psi(Sx))
                    Nh = np.fft.fftn(f.reshape(shape)).reshape(-1) / nG * 4.0 ** (-(abs(n1) + abs(n2))) * t[0] ** n1 * t[1] ** n2
                    rhs += pn * A1 * A2 * Nh
                    if n1 == 0 and n2 == 0: Nh[0] = 0
                    mx = max(mx, np.abs(Nh).max())
            worst = max(worst, np.abs(nuhat.reshape(-1) - rhs).max())
            nz = np.abs(nuhat.reshape(-1)); nz[0] = 0
            assert nz.max() <= mx + 1e-12
            mx_all = max(mx_all, mx); nu_all = max(nu_all, nz.max())
            pt = np.sqrt(d) * (t[0] * Su[0] + t[1] * Su[1])
            val = np.sum(pt * nu.reshape(-1))
            sup_int = max(sup_int, abs(val)); sup_norm = max(sup_norm, np.abs(pt).max())
            avg += val / 16
    rhs6 = beta ** 2 * np.sqrt(d) / 4 * sum(np.mean(np.minimum(np.abs(Sx), np.abs(Sx) ** 2)) for Sx in S)
    mins = min(np.mean(np.minimum(np.abs(Sx), np.abs(Sx) ** 2)) for Sx in S)
    return worst, abs(avg - rhs6), beta, u.min(), mx_all, nu_all, mins, avg.real, sup_int, sup_norm

print("Part 1: cyclic groups, step kernels.  columns: error of (3.8), largest influence, max|nu^|, max|N^|")
W = 0; k = 0
for N, M in [(7, 3), (12, 4), (15, 5), (16, 4), (9, 3), (35, 5)]:
    for comps, st in [(1, True), (1, False), (3, True), (4, False)]:
        err, infl, a_, b_ = part1(N, M, comps, st); W = max(W, err); k += 1
        print(f"  Z_{N:<3d} M={M} comps={comps} structured={st!s:5}  err={err:.1e}  infl={infl:.3f}  {a_:.4f} <= {b_:.4f}")
print("  instances", k, " largest error", W)
print("Part 2: G = Z_q^(2d).  err(3.8), err(Step 6), beta, min u_b, max|N^|, max|nu^|, min int min(|S|,|S|^2), average, sup_t|int p dnu|, sup_t||p||")
for q, d, seed in [(3, 2, 1), (3, 3, 2), (4, 2, 3), (4, 3, 4), (5, 2, 5), (3, 2, 6), (2, 4, 7), (2, 5, 8)]:
    out = part2(q, d, seed)
    print(f"  q={q} d={d}: " + "  ".join(f"{v:.3g}" for v in out), flush=True)
