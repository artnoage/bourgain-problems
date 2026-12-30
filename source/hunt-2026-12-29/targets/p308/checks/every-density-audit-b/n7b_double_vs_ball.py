"""Are the cancellation-free double precision formulas of cell.py (used in n3, n3b, n3c) reliable when the resonance is narrower than 1e-16 ?
X_s and t_s for s = 0, s_0, -s_0 from the FULL matrix N_v in 400-bit ball arithmetic (definition (4.7), no rescaling) against cell.py, same potentials, same (Theta, r)."""
import numpy as np, sys, time
from flint import acb_mat, acb, arb, ctx
from cell import Cell, G_from_S
ctx.prec = 400
def run(L, nu, a, u, kind, seed, k=3, q=3):
    rng = np.random.default_rng(seed); c = Cell(L=L, k=k, nu=nu, a=a, u=u, q=q); Vo, Z = c.Vo, c.Z; sites = Vo + Z; n = len(sites); ix = {x: i for i, x in enumerate(sites)}
    nz, no = c.nz, c.no; E = arb(c.E); nuA = arb(nu); uA = arb(u); L_ = arb(L)
    sg = [1 if c.C[j % q] * c.C[(j + 1) % q] > 0 else -1 for j in range(q)]; f2 = [sum((-1) ** i * sg[(j + i) % q] for i in range(q)) for j in range(q)]; CC = [arb(float(x)) for x in c.C]
    psih = lambda x: (-nuA * max(abs(x[0]), abs(x[1]))).exp() * CC[(x[0] + x[1] + 1) % q] * (uA * f2[(x[0] + x[1] + 1) % q] / 2).exp()
    nb = lambda x: [(x[0] + 1, x[1]), (x[0] - 1, x[1]), (x[0], x[1] + 1), (x[0], x[1] - 1)]
    p0 = psih((0, 0)); v0 = {x: E - sum((psih(y) for y in nb(x)), arb(0)) / psih(x) for x in sites + [(0, 0)]}; psi = {x: psih(x) / p0 for x in sites}
    eps = (-nuA * L).exp(); sig = eps ** 2; s0 = eps * eps.sqrt(); dep = lambda x: L - max(abs(x[0]), abs(x[1])); N = nb((0, 0))
    xo = rng.uniform(-1, 1, no); xz = rng.uniform(-1, 1, nz); xi = np.r_[xo, xz]
    R = rng.normal(size=(nz, nz)); R = (R + R.T) / np.sqrt(nz); Q = rng.normal(size=(nz, nz)) / np.sqrt(nz); Th = R + 0.3j * (Q @ Q.T)
    if kind == 'corner':
        fr = [c.iz[(L - i, L - k + i)] for i in range(k + 1)]
        for i in range(k): v = np.zeros(nz); v[fr[i]] = 1; v[fr[i + 1]] = 1; Th = Th + 1e4 * np.outer(v, v)
    r = rng.normal(size=nz) + 1j * rng.normal(size=nz)
    ThA = acb_mat([[acb(z.real, z.imag) for z in row] for row in Th]); rA = acb_mat([[acb(z.real, z.imag)] for z in r]); e = rA - acb(0, 1) * (ThA * rA)
    rhs = acb_mat([[acb(1 if x in N else 0), acb(0)] for x in Vo] + [[acb(0), e[i, 0]] for i in range(nz)])
    out = []
    for fac in (0, 1, -1):
        s = s0 * fac; M = [[acb(0)] * n for _ in range(n)]
        for x in sites:
            d = v0[x] + (-2 * nuA * dep(x)).exp() / L_ * arb(float(xi[ix[x]])) - E
            if x in N: d = d + s / ((1 + s) * psi[x])
            M[ix[x]][ix[x]] = acb(d)
            for y in nb(x):
                if y in ix: M[ix[x]][ix[y]] = acb(1)
        for i in range(nz):
            for j in range(nz): M[no + i][no + j] = M[no + i][no + j] - ThA[i, j]
        Y = acb_mat(M).solve(rhs)                                     # columns G_s p, G_s (1-i Theta) r
        pGp = sum((Y[ix[x], 0] for x in N), acb(0)); pz = -sum((Y[ix[x], 1] for x in N), acb(0)); cs = E + (1 + s) * (v0[(0, 0)] - E)
        X = (acb(E) + pGp - acb(cs)) / acb(sig); t = pz / acb(eps) / (X + acb(0, 1))
        Xb = complex(float(X.real.mid()), float(X.imag.mid())); tb = complex(float(t.real.mid()), float(t.imag.mid())); rad = float(X.real.rad()) + float(X.imag.rad())
        H, be, x_ = c.sample(rng, float(s.mid()), xo, xz)              # double precision, rescaled
        G = np.linalg.inv(H - Th); Xd = x_ + be @ G @ be
        zZ = -G @ (r - 1j * Th @ r); td = (be @ zZ) / (Xd + 1j)       # f^T z = (b_v/eps)^T z_Z
        out.append((abs(Xd - Xb) / abs(Xb), abs(td - tb) / abs(tb), abs(Xb), rad))
    o = np.array(out)
    print('L=%2d nu=%.1f eps=%.1e sigma=%.1e %-6s |V*|=%d : |X_0| = %.3e (radius of the ball %.0e)   relative difference, max over s=0,s0,-s0:  X %.1e   t %.1e' % (L, nu, c.eps, c.sig, kind, n, o[0, 2], o[:, 3].max(), o[:, 0].max(), o[:, 1].max()), flush=True)
if __name__ == '__main__':
    for (L, nu, a, u) in ((8, 0.8, -0.2, -0.4), (10, 1.0, 1.5, 0.0), (12, 0.8, -0.2, -0.4), (10, 2.0, 1.5, 0.0), (12, 1.6, 1.5, 0.0)):
        for kind in ('normal', 'corner'): run(L, nu, a, u, kind, 7)
