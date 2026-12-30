"""Test (h): dependence of the true nonlinear frequencies on the actions, (i) at fixed potential h, (ii) at fixed effective potential g."""
import numpy as np, struct, subprocess, sys, itertools
N = int(sys.argv[1]); W = float(sys.argv[2]); A = float(sys.argv[3]); M = float(sys.argv[4]); seed = int(sys.argv[5])
T = float(sys.argv[6]) if len(sys.argv) > 6 else 4e4
rng = np.random.default_rng(seed)
n = 2 * N + 1
xs = np.arange(-N, N + 1); w = np.maximum(1, np.abs(xs)); a = A * w ** (-M); kap = 1 / 32
T0 = np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
b = rng.uniform(1, 2, n)

def eig(V):
    E, P = np.linalg.eigh(np.diag(V) + T0)
    return E, P

def label(P):
    c = np.argmax(np.abs(P), axis=0)
    return np.argsort(c + 1e-6 * np.arange(n), kind="stable")

def mindiv(l):
    m2 = min(abs(l[i] - l[j]) for i, j in itertools.combinations(range(n), 2))
    s = np.array([l[i] + l[j] for i, j in itertools.combinations_with_replacement(range(n), 2)])
    ix = list(itertools.combinations_with_replacement(range(n), 2))
    o = np.argsort(s); m4 = 9e9
    for p in range(len(o)):
        for r in range(p + 1, min(p + 6, len(o))):
            if not set(ix[o[p]]) & set(ix[o[r]]):
                m4 = min(m4, s[o[r]] - s[o[p]]); break
    return m2, m4
# choose a frozen potential with reasonable divisors (this plays the role of the good potential)
best = None
for t in range(400):
    V0 = rng.uniform(0, W, n)
    E, P = eig(V0); m2, m4 = mindiv(E)
    if best is None or min(m2, m4) > best[0]: best = (min(m2, m4), V0, m2, m4)
V0 = best[1]; lam, U = eig(V0); o = label(U); lam = lam[o]; U = U[:, o]
print(f"N={N} W={W} A={A} M={M} seed={seed}: smallest |l|=2 divisor {best[2]:.4f}, |l|=4 divisor {best[3]:.5f}")
S = (U ** 2).T                      # S[j,x]
G = np.einsum('x,jx->j', b, S ** 2)
B = 2 * np.einsum('x,ix,jx->ij', b, S, S); B[np.diag_indices(n)] /= 2
# Lemma 8 without cut-off: Delta = 0
D = B + np.diag(G) - 2 * np.einsum('x,ix,jx->ij', b, S, S)
print("max |Delta| without cut-off:", np.abs(D).max())
offdiag = (B.sum(1) - np.diag(B)) / np.diag(B)
print("sum_{i!=j} B_ij / B_jj: min %.2f max %.2f  (diagonal dominance would need < 1);  cond(B) = %.3g, min |eig B| = %.3g" % (offdiag.min(), offdiag.max(), np.linalg.cond(B), np.abs(np.linalg.eigvalsh(B)).min()))
# the given point
h = rng.uniform(-0.5, 0.5, n) * a ** (1 + kap)
z = np.sqrt(rng.uniform(0.3, 1, n)) * np.exp(2j * np.pi * rng.uniform(0, 1, n))
q = np.sqrt(a) * z; u = U.T @ q; xi = np.abs(u) ** 2; ph = u / np.abs(u)
print("xi_j/a_j: min %.3g max %.3g" % ((xi / a).min(), (xi / a).max()))
g = h + 2 * b * (S.T @ xi)
runs = []; tags = []
def add(tag, hh, x2):
    E, P = eig(V0 + hh); qq = U @ (np.sqrt(x2) * ph)
    runs.append(np.concatenate([E, P.ravel(), b, np.column_stack([qq.real, qq.imag]).ravel()])); tags.append(tag)
add("base", h, xi)
eps = 0.02
dv = eps * np.abs(G) * xi
for j in range(n):
    for s in (1, -1):
        v = -G * xi; v = v.copy(); v[j] += s * dv[j]; x2 = -v / G
        add(("g", j, s), g - 2 * b * (S.T @ x2), x2)          # g fixed, h moves
        add(("h", j, s), h, x2)                                # h fixed
dt = 0.1; ns = int(T / dt)
with open("in.bin", "wb") as f:
    f.write(struct.pack("iidl", n, len(runs), dt, ns)); f.write(U.ravel().tobytes()); f.write(lam.tobytes())
    for r in runs: f.write(r.tobytes())
subprocess.check_call(["./nls_freq", "in.bin", "out.bin"])
out = np.fromfile("out.bin").reshape(len(runs), 3, n)
om = {t: out[i, 0] for i, t in enumerate(tags)}
print("action variation over t in [0,%g] (base run): min %.4f max %.4f" % (T, out[0, 1].min(), out[0, 2].max()))
pred = S @ h + B @ xi
print("omega_j - lambda_j versus (Sh)_j + (B xi)_j: max abs error / a_j^2 =", (np.abs(om["base"] - pred) / a ** 2).max(), "; max relative error", (np.abs(om["base"] - pred) / np.abs(pred)).max())
Jg = np.array([(om[("g", j, 1)] - om[("g", j, -1)]) / (2 * dv[j]) for j in range(n)]).T    # d omega_i / d v_j, g fixed
Jh = np.array([(om[("h", j, 1)] - om[("h", j, -1)]) / (2 * dv[j]) for j in range(n)]).T    # d omega_i / d v_j, h fixed
R = Jg - np.eye(n)
print("(ii) g fixed: max_ij |d omega_i/d v_j - delta_ij| = %.3g ; max over i of that divided by a_j: max_j %.3g" % (np.abs(R).max(), (np.abs(R).max(0) / a).max()))
print("     by columns j=-N..N, max_i |.|:", np.array2string(np.abs(R).max(0), precision=1, max_line_width=200))
print("(i)  h fixed: d omega_i/d v_j + B_ij/G_j: max dev %.3g ; largest |off-diagonal entry| %.3g, largest off-diagonal column sum %.3g" % (np.abs(Jh + B / G[None, :]).max(), np.abs(Jh - np.diag(np.diag(Jh))).max(), (np.abs(Jh).sum(0) - np.abs(np.diag(Jh))).max()))
