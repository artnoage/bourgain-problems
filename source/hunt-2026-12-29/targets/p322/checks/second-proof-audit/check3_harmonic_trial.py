"""(4.2) with exact root finding; the trial function of Proposition 8 and the trace inequality; Lemma 6 identity."""
import numpy as np, math
rng = np.random.default_rng(12345)


def H(V, lam):
    n = len(V)
    return np.diag(lam * np.array(V, float)) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)


# ---------- (4.2)
worst = 0.0
half_ok = True
for _ in range(4000):
    lam = float(rng.choice([0.05, 0.1, 0.5, 1.0, 2.0]))
    n = int(rng.integers(1, 9))
    V = rng.choice([-1, 1], size=n)
    ev, W = np.linalg.eigh(H(V, lam)) if n > 1 else (np.array([lam * V[0]]), np.array([[1.0]]))
    j = int(rng.integers(0, n))
    r = W[j] ** 2
    keep = r > 1e-13
    p, r = ev[keep], r[keep]
    x = float(rng.uniform(-3, 3)); eta = 10 ** float(rng.uniform(-3, 0)); z = x + 1j * eta
    kap = 10 ** float(rng.uniform(-1.5, 2.5))
    F = np.sum(r / (p - z))
    # h_kappa(F(z)) = 1 - angle/pi
    ang = np.angle((kap - F) / (-kap - F))  # angle under which [-kap,kap] is seen
    h = 1 - abs(ang) / math.pi
    # {|F(E)| >= kap}: complement = union of the intervals between consecutive roots of F=-kap and F=+kap
    def roots(c):   # sum r/(p-E) = c   <=> eigenvalues of diag(p) - (1/c) sqrt(r)sqrt(r)^T  (rank one perturbation)
        M = np.diag(p) - np.outer(np.sqrt(r), np.sqrt(r)) / c
        return np.sort(np.linalg.eigvalsh(M))
    # E solves sum r_k/(p_k-E) = c  iff det(diag(p)-E - (1/c) s s^T) = 0
    lo, hi = roots(-kap), roots(kap)
    # F increases from -inf to +inf between poles; F ~ -1/E at infinity
    # |F|<kap on R minus the intervals [hi_k, lo_k] around the poles p_k
    pts = 0.0
    for a, b in zip(hi, lo):
        pts += (math.atan((b - x) / eta) - math.atan((a - x) / eta)) / math.pi
    worst = max(worst, abs(pts - h))
    if abs(F) >= kap * (1 + 1e-9) and h < 0.5 - 1e-9:
        half_ok = False
print("(4.2): max |h_kappa(F(z)) - harmonic measure| =", worst, "; h>=1/2 when |F|>=kappa:", half_ok)

# ---------- trial function of Prop. 8
PI = math.pi
bad = 0; cnt = 0; minY = 9
for trial in range(6000):
    lam = float(rng.choice([0.3, 0.6, 1.0, 1.5]))
    M = int(rng.integers(6, 60))
    V = rng.choice([-1, 1], size=M + 40)
    E0 = float(rng.uniform(-2 - lam, 2 + lam))
    R = float(rng.choice([2, 5, 50]))
    delta = 10 ** float(rng.uniform(-6, -1))
    eta = 2 * (R + 1) * delta
    if eta > 0.5:
        continue
    a = rng.uniform(0, PI)
    phi = np.zeros(M + 2)
    phi[M + 1], phi[M] = math.cos(a), math.sin(a)
    for i in range(M, 0, -1):
        phi[i - 1] = (E0 - lam * V[i - 1]) * phi[i] - phi[i + 1]
    # find j and E with u_j(E) parallel to phi_j: eigenvalues of H_{[1,j]} with the boundary condition phi_{j+1}/phi_j
    for j in rng.permutation(np.arange(1, M))[:6]:
        j = int(j)
        if abs(phi[j]) < 1e-9 * abs(phi[j + 1]):
            continue
        nrm = math.hypot(phi[j], phi[j + 1])
        if nrm < 1 / delta:
            continue
        Hj = H(V[:j], lam) if j > 1 else np.array([[lam * V[0]]], float)
        Hj = Hj.copy(); Hj[-1, -1] += phi[j + 1] / phi[j]
        ev = np.linalg.eigvalsh(Hj)
        k = int(np.argmin(abs(ev - E0)))
        if abs(ev[k] - E0) > R * delta:
            continue
        E = ev[k]
        u = np.zeros(j + 2); u[1] = 1
        for i in range(1, j + 1):
            u[i + 1] = (E - lam * V[i - 1]) * u[i] - u[i - 1]
        rho = (u[j + 1] * phi[j + 1] + u[j] * phi[j]) / nrm**2
        psi = np.zeros(M + 40)
        psi[:j] = u[1:j + 1]
        psi[j:M] = rho * phi[j + 1:M + 1]
        HH = H(V, lam)
        lhs = np.linalg.norm(HH @ psi - E0 * psi) / np.linalg.norm(psi)
        w, Q = np.linalg.eigh(HH)
        sel = abs(w - E0) <= eta
        Y = float(np.sum(Q[:M, sel] ** 2))
        cnt += 1
        minY = min(minY, Y)
        if lhs > (R + 1) * delta * (1 + 1e-6) + 1e-12 or Y < 0.75 - 1e-9:
            bad += 1
print("Prop. 8 trial function: tested", cnt, " violations", bad, " min Y =", minY)

# ---------- Lemma 6: decoupling identity and the eigenvector bound
worst = 0
for _ in range(500):
    lam = float(rng.uniform(0.05, 2)); n = int(rng.integers(2, 12)); big = 60
    V = rng.choice([-1, 1], size=big)
    z = float(rng.uniform(-3, 3)) + 1j * 10 ** float(rng.uniform(-2, 0))
    s = int(rng.integers(5, big - n - 5)); idx = np.arange(s, s + n)
    G = np.linalg.inv(H(V, lam) - z * np.eye(big))
    GL = np.linalg.inv(H(V[idx], lam) - z * np.eye(n))
    j = int(rng.integers(0, n))
    rhs = GL[j, 0] * G[s - 1, s + j] + GL[j, n - 1] * G[s + n, s + j]
    worst = max(worst, abs(GL[j, j] - G[s + j, s + j] - rhs))
    # |G_L(1,j)| |u_{j-1}(z)| <= 1/eta
    u = [0, 1]
    for i in range(j):
        u.append((z - lam * V[idx[i]]) * u[-1] - u[-2])
    val = abs(GL[0, j]) * math.hypot(abs(u[j + 1]), abs(u[j]))
    if val > 1 / z.imag * (1 + 1e-9):
        print("violation Lemma 6")
print("Lemma 6 identity: max error", worst)
