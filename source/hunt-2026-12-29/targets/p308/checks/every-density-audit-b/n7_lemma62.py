"""High precision test (ball arithmetic, python-flint, 400 bits) of Lemma 6.2 and of the second derivation in AUDIT.md:
 rho_s(x) = s((y_0)_x/psi_x - 1) on the four neighbours of the root, y_s = -G_s p :
 (I1) y_s = (1+s) y_0 - G_s rho_s
 (I2) xi_s - E = (1+s)(xi_0-E) + (G_s p)^T rho_s ,   xi_s = c0_s + sigma X_s
 (I3) p^T z_s = (1+s) p^T z_0 + rho_s^T z_s
and of the three bounds of Lemma 6.2.  Exteriors: random dissipative Theta, one with entries up to 1e8, one with a closed corner."""
import numpy as np, sys
import flint
from flint import acb_mat, acb, arb, ctx
from cell import Cell
ctx.prec = 400
rng = np.random.default_rng(5)

def mat(A): return acb_mat([[acb(x.real, x.imag) if isinstance(x, complex) or np.iscomplexobj(x) else acb(x) for x in row] for row in A])
def absf(z): return float(z.abs_upper()) if not isinstance(z, float) else abs(z)
def nrm(M): return max(absf(M[i, 0]) for i in range(M.nrows()))
def l2(M): return float(sum((abs(M[i, 0]) ** 2 for i in range(M.nrows())), arb(0)).sqrt().mid())

def run(L, k, nu, kind, a=-0.2, u=-0.4, q=3):
    c = Cell(L=L, k=k, nu=nu, a=a, u=u, q=q)
    # all data of the cell in high precision: psi and v0 are recomputed with arb so that (4.1) holds to working precision
    E = arb(0.3) * 1
    Vo, Z = c.Vo, c.Z; sites = Vo + Z; n = len(sites); ix = {x: i for i, x in enumerate(sites)}
    nuA = arb(nu); uA = arb(u)
    s_ = [1 if c.C[j % q] * c.C[(j + 1) % q] > 0 else -1 for j in range(q)]
    f2 = [sum((-1) ** i * s_[(j + i) % q] for i in range(q)) for j in range(q)]           # 2 f_j
    CC = [arb(float(x)) for x in c.C]
    def psih(x):
        j = (x[0] + x[1] + 1) % q
        return (-nuA * max(abs(x[0]), abs(x[1]))).exp() * CC[j] * (uA * f2[j] / 2).exp()
    nb = lambda x: [(x[0] + 1, x[1]), (x[0] - 1, x[1]), (x[0], x[1] + 1), (x[0], x[1] - 1)]
    p00 = psih((0, 0)); psi = {x: psih(x) / p00 for x in sites}
    v0 = {x: E - sum((psih(y) for y in nb(x)), arb(0)) / psih(x) for x in sites + [(0, 0)]}
    c0 = v0[(0, 0)]; eps = (-nuA * L).exp(); sig = eps ** 2; s0 = eps * eps.sqrt()
    dep = lambda x: L - max(abs(x[0]), abs(x[1]))
    w = {x: arb(1) / L * (-2 * nuA * dep(x)).exp() for x in sites}
    N = nb((0, 0))
    xi = {x: float(rng.uniform(-1, 1)) for x in sites}
    nz = len(Z); no = len(Vo)
    # exterior
    R = rng.normal(size=(nz, nz)); R = (R + R.T) / np.sqrt(nz); Q = rng.normal(size=(nz, nz)) / np.sqrt(nz); Th = R + 1j * (Q @ Q.T) * 0.3
    if kind == 'big': Th = Th * 1e8
    if kind == 'corner':
        fr = [c.iz[(L - i, L - k + i)] for i in range(k + 1)]
        for i in range(k):
            v = np.zeros(nz); v[fr[i]] = 1; v[fr[i + 1]] = 1; Th = Th + 1e8 * np.outer(v, v)
    r = rng.normal(size=nz) + 1j * rng.normal(size=nz)
    ThA = mat(Th); rA = acb_mat([[acb(x.real, x.imag)] for x in r])
    e = rA - acb(0, 1) * (ThA * rA)                       # (1 - i Theta) r
    evec = acb_mat([[acb(0)] for _ in range(no)] + [[e[i, 0]] for i in range(nz)])
    pvec = acb_mat([[acb(1 if x in N else 0)] for x in sites])
    base = [[acb(0)] * n for _ in range(n)]
    for x in sites:
        for y in nb(x):
            if y in ix: base[ix[x]][ix[y]] = acb(1)
    for i in range(nz):
        for j in range(nz): base[no + i][no + j] = base[no + i][no + j] - ThA[i, j]
    def solve(s):
        M = [row[:] for row in base]
        for x in sites:
            d = v0[x] + w[x] * xi[x] - E
            if x in N: d = d + s / ((1 + s) * psi[x])
            M[ix[x]][ix[x]] = M[ix[x]][ix[x]] + acb(d)
        G = acb_mat(M).inv()
        y = G * pvec * acb(-1); z = G * evec * acb(-1)
        cs = E + (1 + s) * (c0 - E)
        xis = acb(E) - (pvec.transpose() * y)[0, 0]
        X = (xis - acb(cs)) / acb(sig); g = acb(-1) / (X + acb(0, 1)); pz = (pvec.transpose() * z)[0, 0]
        t = -g * pz / acb(eps)
        return G, y, z, xis, X, t, pz, cs
    G0, y0, z0, xi0, X0, t0, pz0, _ = solve(arb(0))
    GZ = np.array([[absf(G0[no + i, no + j]) for j in range(nz)] for i in range(nz)])
    out = []
    for fac in (1.0, -1.0, 0.37):
        s = s0 * fac
        G, y, z, xis, X, t, pz, cs = solve(s)
        rho = acb_mat([[acb(s) * (y0[i, 0] / acb(psi[sites[i]]) - 1) if sites[i] in N else acb(0)] for i in range(n)])
        I1 = nrm(y - y0 * acb(1 + s) + G * rho) / nrm(y0)
        I2 = absf(xis - acb(E) - (xi0 - acb(E)) * acb(1 + s) + ((y.transpose()) * rho)[0, 0])
        I3 = absf(pz - pz0 * acb(1 + s) - (rho.transpose() * z)[0, 0]) / absf(pz0)
        dxi = absf((xis - xi0) / acb(s) - acb(c0 - E)); b1 = dxi / float((eps.sqrt()).mid())
        b2 = absf(xis - acb(cs)) / float((eps * eps.sqrt()).mid())
        b3 = absf(t - t0) / (float((eps ** 0.25 if False else eps.sqrt().sqrt()).mid()) * float(np.linalg.norm(r)))
        out.append((I1, I2, I3, b1, b2, b3))
    o = np.max(np.array(out), 0)
    print('L=%2d nu=%.2f eps=%.1e %-7s |G_ZZ|_max=%.1e |X0|=%.2e : identities (I1) %.0e (I2) %.0e (I3) %.0e ; Lemma 6.2, left/right: %.1e  %.1e  %.1e'
          % (L, nu, float(eps.mid()), kind, GZ.max(), absf(X0), *o), flush=True)

if __name__ == '__main__':
    # admissible design (max|v0-E| < 3.95); a first run with other designs: n7_out_first.txt
    L = int(sys.argv[1])
    for kind in ('normal', 'big', 'corner'): run(L, 3, 0.8, kind)
