"""Lemma 9.5 (a),(b),(c), d = 2: measured N(m) against the bound. Degenerate orientation: R_w nu orthogonal to nu'."""
import numpy as np
from t2_blocks import Nm, cells, near_circle
def refl(w): w = w/np.linalg.norm(w); return np.eye(2)-2*np.outer(w, w)
def rot(v, t): c, s = np.cos(t), np.sin(t); return np.array([c*v[0]-s*v[1], s*v[0]+c*v[1]])
def DS(c0, r, y): return abs((y-c0)@(y-c0)-r*r)/r

x0 = np.array([0., 0.]); y0 = np.array([0.9, 0.35]); w = x0-y0
print("(a): S through x0 with radius r = rho*a, S' through y0 with radius r'; angle = deviation from the degenerate direction")
for rho in (1., 4.):
    for ang in (0., 0.4):
        for rp_kind in ('big', 'critical'):
            row = []
            for L in (8, 16, 32, 64, 128):
                a = 2**-2; bp = 1/L; ap = a/L; b = bp/L
                r = rho*a; rp = 3. if rp_kind == 'big' else bp*L*1.0   # r' >= b' L
                nu = rot(np.array([1., 0.]), 0.7); c0 = x0+r*nu
                # degenerate: nu' orthogonal to R nu
                nup = rot(refl(w)@nu, np.pi/2+ang); c1 = y0+rp*nup
                Ac, _ = cells(x0, a, L); Bc, _ = cells(y0, bp, L)
                m1 = near_circle(Ac, c0, r, ap); m2 = near_circle(Bc, c1, rp, b)
                n = Nm(x0, a, y0, bp, L, m1, m2, q=6)
                D = DS(c0, r, y0); bound = (ap/(a*a*D))**.25
                row.append((n, n/bound))
            print(f" rho={rho:4.1f} angle={ang:.1f} r'={rp_kind:8s}", "  ".join(f"L{L}: N={n:.3f} N/bound={q:.2f}" for L, (n, q) in zip((8, 16, 32, 64, 128), row)), flush=True)

print("(b): mirror image, S' young with radius r' = rho*b', S old")
for rho in (1., 4.):
    row = []
    for L in (8, 16, 32, 64, 128):
        a = 1/L; bp = 2**-2; ap = a/L; b = bp/L
        rp = rho*bp; r = 3.
        nu = rot(np.array([1., 0.]), 0.7); c0 = x0+r*nu
        nup = rot(refl(w)@nu, np.pi/2); c1 = y0+rp*nup
        Ac, _ = cells(x0, a, L); Bc, _ = cells(y0, bp, L)
        m1 = near_circle(Ac, c0, r, ap); m2 = near_circle(Bc, c1, rp, b)
        n = Nm(x0, a, y0, bp, L, m1, m2, q=6)
        D = DS(c1, rp, x0); bound = (b/(bp*bp*D))**.25
        row.append((n, n/bound))
    print(f" rho={rho:4.1f}", "  ".join(f"L{L}: N={n:.3f} N/bound={q:.2f}" for L, (n, q) in zip((8, 16, 32, 64, 128), row)), flush=True)

print("(c): x and y both near the same circle S (radius 1), y in the tau-neighbourhood, tau = b'*theta")
for theta in (1/4, 1/16):
    row = []
    for L in (16, 32, 64, 128):
        a = 1/L; bp = 2**-3; ap = a/L; b = bp/L; tau = theta*bp
        c0 = np.array([0., 0.]); r = 1.; xx = np.array([1., 0.]); yy = rot(xx, 0.8)
        Ac, _ = cells(xx, a, L); Bc, _ = cells(yy, bp, L)
        m1 = near_circle(Ac, c0, r, ap); m2 = abs(np.linalg.norm(Bc-c0, axis=1)-r) <= tau
        n = Nm(xx, a, yy, bp, L, m1, m2, q=6); bound = np.sqrt((tau+b)/bp)
        row.append((n, n/bound))
    print(f" tau/b'={theta:.4f}", "  ".join(f"L{L}: N={n:.3f} N/bound={q:.2f}" for L, (n, q) in zip((16, 32, 64, 128), row)), flush=True)

print("no-gain configuration: both circles old (radius >= L*side), degenerate direction: N(m) stays of size 1")
row = []
for L in (8, 16, 32, 64, 128):
    a = 1/L; bp = 1/L; ap = a/L; b = bp/L
    r = 1.; rp = 1.
    nu = rot(np.array([1., 0.]), 0.7); c0 = x0+r*nu
    nup = rot(refl(w)@nu, np.pi/2); c1 = y0+rp*nup
    Ac, _ = cells(x0, a, L); Bc, _ = cells(y0, bp, L)
    m1 = near_circle(Ac, c0, r, ap); m2 = near_circle(Bc, c1, rp, b)
    row.append(Nm(x0, a, y0, bp, L, m1, m2, q=6))
print("  ".join(f"L{L}: N={n:.3f}" for L, n in zip((8, 16, 32, 64, 128), row)))
