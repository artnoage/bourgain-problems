"""Test of (H) on the torus T^2 for translation invariant families (remark in Section 5 of AUDIT-PLANE-UNIFORM-MODULI-2.md).
Families: y_n = r_n c_n dx, y'_n = r'_n s_n dx, c_n = sqrt2 cos(2 pi n.x), s_n = sqrt2 sin(2 pi n.x), n in a half lattice.
(1) exact constants of the two estimates (sympy);  (2) numerical lower bounds for E||.|| by one explicit admissible
    test function (a truncated potential, normalised by its Lipschitz constant); this is an illustration, no proof."""
import numpy as np, sympy as sp

# (1) sup{ r(a+b) : 4 pi^2 |n|^2 (a^2+b^2) <= 2 } = |r|/(pi |n|)
r, k = sp.symbols('r k', positive=True)
a = sp.symbols('a', real=True)
val = sp.sqrt(2) * sp.sqrt(2 * r**2 / (4 * sp.pi**2 * k**2))
print('upper bound constant: sup =', sp.simplify(val), ' (expected r/(pi k))', sp.simplify(val - r / (sp.pi * k)) == 0)
# variance of V = grad Laplace^{-1} psi for one frequency: r^2 * (c^2+s^2) * |2 pi n|^2/(4 pi^2|n|^2)^2 with c^2+s^2 = 2
var = r**2 * 2 * (2 * sp.pi * k)**2 / (4 * sp.pi**2 * k**2)**2
print('pointwise variance of V:', sp.simplify(var), ' (expected r^2/(2 pi^2 k^2))', sp.simplify(var - r**2 / (2 * sp.pi**2 * k**2)) == 0)

# (2) numerics
rng = np.random.default_rng(5)
def lower(rn, N, M=256, reps=24):
    """rn: dict n -> (r_n, r'_n). returns mean over xi of max over truncation levels of int g psi / Lip(g)."""
    x = np.arange(M) / M; X, Y = np.meshgrid(x, x, indexing='ij')
    tot = []
    C = {n: (np.sqrt(2) * np.cos(2*np.pi*(n[0]*X+n[1]*Y)), np.sqrt(2) * np.sin(2*np.pi*(n[0]*X+n[1]*Y))) for n in rn}
    for _ in range(reps):
        psi = np.zeros((M, M)); pot = np.zeros((M, M))
        for n, (p, q) in rn.items():
            z = rng.standard_normal(2); t = p*z[0]*C[n][0] + q*z[1]*C[n][1]
            psi += t; pot += t / (4*np.pi**2*(n[0]**2+n[1]**2))
        Lip = lambda g: max(np.abs(np.roll(g, -1, 0)-g).max(), np.abs(np.roll(g, -1, 1)-g).max()) * M
        best = (psi*pot).mean() / Lip(pot)
        tot.append(best)
    return np.mean(tot)
for R in (1, 2, 4, 8, 16):
    fam = {}
    for i in range(-R, R+1):
        for j in range(0, R+1):
            if (j > 0 or i > 0) and i*i+j*j <= R*R: fam[(i, j)] = (1.0, 1.0)
    sig = np.sqrt(sum(p*p/(n[0]**2+n[1]**2) for n, (p, q) in fam.items()))
    lo = lower(fam, R)
    print('R=%2d: %4d frequencies  Pi <= sigma/pi = %.4f   E||.|| >= %.4f (test function pot/Lip)   quotient <= %.2f' % (R, len(fam), sig/np.pi, lo, sig/np.pi/lo), flush=True)
