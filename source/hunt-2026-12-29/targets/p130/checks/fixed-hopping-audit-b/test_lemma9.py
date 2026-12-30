"""Direct test of Lemma 9(a) and of the derivative of omega^B in the coordinates (g,v,theta^0); 5 sites, no cut-off (Delta = 0).
omega^B_i = lambda_i + (S h)_i + sum_m B_im xi'_m with xi' = sum_{n<=K1} (-1)^n/n! ad_F^n J (polynomials in u, ubar, h computed exactly up to rounding).
d/dv_j at fixed (g, v_i (i != j), theta^0):  xi_j -> xi_j - t/G_j,  h_x -> h_x + 2 b_x S_jx t/G_j.
Reported: max_ij |d omega^B_i/d v_j - delta_ij| = max |d r_i/d v_j|, for generic points and for points with one very small action xi_j = A^(1+kappa)/2;
and, for comparison, the same with h fixed."""
import numpy as np, itertools
rng = np.random.default_rng(11)
N = 2; n = 2 * N + 1; kap = 1 / 32
T0 = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
b = rng.uniform(1, 2, n)

def divisors(l):
    m = min(abs(l[i] - l[j]) for i, j in itertools.combinations(range(n), 2))
    P = list(itertools.combinations_with_replacement(range(n), 2))
    for p, q in itertools.combinations(P, 2):
        if not set(p) & set(q): m = min(m, abs(l[p[0]] + l[p[1]] - l[q[0]] - l[q[1]]))
    return m

def E(*ix):
    v = [0] * n
    for i in ix: v[i] += 1
    return tuple(v)

def bracket(G, H):
    out = {}
    for (a, ap), g in G.items():
        for (c, cp), h in H.items():
            for j in range(n):
                w = a[j] * cp[j] - ap[j] * c[j]
                if w:
                    k = (tuple(a[i] + c[i] - (i == j) for i in range(n)), tuple(ap[i] + cp[i] - (i == j) for i in range(n)))
                    out[k] = out.get(k, 0) - 1j * w * g * h
    return out

def ev(P, u):
    uc = np.conj(u); s = 0
    for (a, ap), c in P.items():
        t = c
        for j in range(n):
            if a[j]: t = t * u[j] ** a[j]
            if ap[j]: t = t * uc[j] ** ap[j]
        s += t
    return s

def omegaB_minus_lambda(h, xi, th, V0data, K1):
    lam, U, S, B = V0data
    F = {}
    for i in range(n):
        for j in range(n):
            if i != j: F[(E(i), E(j))] = 1j * np.sum(h * U[:, i] * U[:, j]) / (lam[i] - lam[j])
    Q = {}
    for i, j, m, k in itertools.product(range(n), repeat=4):
        key = (E(i, j), E(m, k)); Q[key] = Q.get(key, 0) + 0.5 * np.sum(b * U[:, i] * U[:, j] * U[:, m] * U[:, k])
    for (x, y), c in Q.items():
        if x != y: F[(x, y)] = 1j * c / np.dot(np.array(x) - np.array(y), lam)
    u = np.sqrt(xi) * np.exp(-1j * th)
    xp = np.zeros(n)
    for j in range(n):
        p = {(E(j), E(j)): 1.0}; f = 1.0; tot = xi[j]
        for k in range(1, K1 + 1):
            p = bracket(p, F); f *= -1.0 / k; tot += f * ev(p, u).real
        xp[j] = tot
    return S @ h + B @ xp, xp

def data(V0):
    lam, U = np.linalg.eigh(np.diag(V0) + T0); S = (U ** 2).T
    B = 2 * np.einsum('x,ix,jx->ij', b, S, S); B[np.diag_indices(n)] /= 2
    return lam, U, S, B

cand = [rng.uniform(0, 5, n) for _ in range(4000)]
good = max(cand, key=lambda V: divisors(np.linalg.eigvalsh(np.diag(V) + T0)))
def offdiag(V):
    B = data(V)[3]; return max((B[:, j].sum() - B[j, j]) / B[j, j] for j in range(n))
res = max((V for V in cand if divisors(data(V)[0]) > 0.15), key=offdiag)
for name, V0 in (("good divisors", good), ("strong overlap", res)):
    D = data(V0); lam, U, S, B = D; G = np.diag(B)
    print(f"{name}: smallest divisor {divisors(lam):.3f}, max_j sum_(i!=j) B_ij/B_jj = {offdiag(V0):.2f}")
    for K1 in (1, 2):
        for A in (1e-3, 1e-4, 1e-5, 1e-6):
            out = []
            for small in (False, True):
                xi = A * rng.uniform(.3, 1, n)
                if small: xi[rng.integers(n)] = 0.5 * A ** (1 + kap)
                th = rng.uniform(0, 2 * np.pi, n); h = rng.uniform(-1, 1, n) * A ** (1 + kap)
                Dg = np.zeros((n, n)); Dh = np.zeros((n, n))
                for j in range(n):
                    t = 1e-3 * xi[j] * G[j]
                    for sg in (1, -1):
                        x2 = xi.copy(); x2[j] -= sg * t / G[j]
                        Dg[:, j] += sg * omegaB_minus_lambda(h + sg * 2 * b * S[j] * t / G[j], x2, th, D, K1)[0] / (2 * t)
                        Dh[:, j] += sg * omegaB_minus_lambda(h, x2, th, D, K1)[0] / (2 * t)
                # with g fixed:  sum_x S_ix h_x changes, so Dg contains it; subtract nothing
                out += [np.abs(Dg - np.eye(n)).max(), np.abs(Dh - np.eye(n)).max()]
            print(f"  K1={K1} A={A:.0e}: generic point: g fixed {out[0]:.2e} (/A^(1-kappa) = {out[0]/A**(1-kap):.2f}), h fixed {out[1]:.2f};  one small action: g fixed {out[2]:.2e} (/A^(1-kappa) = {out[2]/A**(1-kap):.2f})")

# Jacobian of (h, Re u, Im u) -> (g, v, theta^0): constant modulus
print("Jacobian determinant of (h,Re u,Im u) -> (g,v,theta0) at random points, divided by prod(2|G_j|)/... (must be constant)")
lam, U, S, B = data(good); G = np.diag(B)
def chart(z):
    h, u = z[:n], z[n:2 * n] + 1j * z[2 * n:]
    xi = np.abs(u) ** 2
    return np.concatenate([h + 2 * b * (S.T @ xi), -G * xi, -np.angle(u)])
for _ in range(4):
    z = np.concatenate([rng.normal(size=n), rng.normal(size=2 * n)]); J = np.zeros((3 * n, 3 * n)); e = 1e-6
    for i in range(3 * n):
        d = np.zeros(3 * n); d[i] = e; df = chart(z + d) - chart(z - d); df[2 * n:] = (df[2 * n:] + np.pi) % (2 * np.pi) - np.pi; J[:, i] = df / (2 * e)
    print(f"  |det| / prod(2 G_j) = {abs(np.linalg.det(J)) / np.prod(2 * G):.8f}")
