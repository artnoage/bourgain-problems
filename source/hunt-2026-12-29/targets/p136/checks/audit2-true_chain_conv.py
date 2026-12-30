"""Convergence of the discretisation used in true_chain*.py: positions of the crossings (phases phi_a) for step sizes h0, h0/2, h0/4, and
one-step defects of the midpoint rule against an independent integrator (DOP853) on a chain of 6 crossings in the true geometry."""
import numpy as np, sys, io, contextlib
from scipy.integrate import solve_ivp
import true_chain as tc
from true_chain import Geo, R

G = Geo(2, 4, 2e-4, 0.2, 1e-4)
D = G.D
orig = tc.mesh
res = {}
for fac in (1.0, 0.5, 0.25):
    tc.mesh = lambda T, h0, flat, r1, t1, r2: orig(T, h0 * fac, flat, 1 + (r1 - 1) * fac, t1, r2)
    with contextlib.redirect_stdout(io.StringIO()):
        out = tc.chain(G, 2e5, 1.3e-3, 6, 0.7)
    z, Xo, e, ns, hs, Mx = out
    cr = z[ns * np.arange(7)]
    phi = (cr[:, 2 * D - 1:2 * D + 1] - Xo) @ Mx.T
    res[fac] = phi
    H, _ = G.ev(z[:, :-1], False)
    print(flush=True, end="");print(f"h factor {fac}: steps per arc {ns}, phi at crossing 1..5:", np.array2string(phi[1:6].ravel(), precision=6), " max|H-E|/E %.1e" % (np.abs(H - R * R / 2).max() / (R * R / 2)))
print("differences: h - h/2: %.1e, h/2 - h/4: %.1e" % (np.abs(res[1.0] - res[0.5]).max(), np.abs(res[0.5] - res[0.25]).max()))


def rhs(t, y):
    _, g = G.ev(y[None], False)
    return G.JJ @ g[0]


mx = 0
rng = np.random.default_rng(0)
n = z.shape[0] - 1
dts = hs * z[1:, -1]
short = np.where(dts < 12)[0]  # long steps lie on the sheets (exact straight lines); there forward integration is unstable (hyperbolic)
for i in rng.choice(short, 150, replace=False):
    dt = dts[i]
    s = solve_ivp(rhs, (0, dt), z[i, :-1], method='DOP853', rtol=1e-12, atol=1e-13)
    df = np.abs(s.y[:, -1] - z[i + 1, :-1])
    df[2 * D - 1:2 * D + 1] = np.maximum(df[2 * D - 1:2 * D + 1] - 1e-7 * dt / 1e5, 0)
    mx = max(mx, df.max())
print("max one-step defect against DOP853 on the finest mesh (150 random steps near the crossings): %.1e" % mx)
