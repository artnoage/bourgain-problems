"""Sanity checks (NOT part of the proof) of the deterministic lemmas.
1. two eigenvalues in I  ==> osc theta^-_j + osc theta^+_j >= pi for all j
2. Herglotz distortion lemma: osc_I theta <= 36/(R eps) if theta(I') avoids an arc of half-length eps
3. Loewner: |F(z)|>=kappa ==> omega_z{|F|>=kappa} >= 1/2
4. derivative formulas for the phases
"""
import numpy as np
rng = np.random.default_rng(1)

def left_vecs(E, lam, V):
    """bold u_j=(u_{j+1},u_j), j=0..n, for an array of energies E"""
    E = np.asarray(E, dtype=float)
    n = len(V)
    out = np.zeros((n+1, 2, E.size))
    up, u = np.ones(E.size), np.zeros(E.size)
    out[0, 0], out[0, 1] = up, u
    for j in range(1, n+1):
        up, u = (E-lam*V[j-1])*up-u, up
        s = np.hypot(up, u); up, u = up/s, u/s
        out[j, 0], out[j, 1] = up, u
    return out

def right_vecs(E, lam, V):
    """bold w_j=(w_{j+1},w_j), j=n..0, w_{n+1}=0"""
    E = np.asarray(E, dtype=float)
    n = len(V)
    out = np.zeros((n+1, 2, E.size))
    wp, w = np.zeros(E.size), np.ones(E.size)
    out[n, 0], out[n, 1] = wp, w
    for j in range(n, 0, -1):
        wp, w = w, (E-lam*V[j-1])*w-wp
        s = np.hypot(wp, w); wp, w = wp/s, w/s
        out[j-1, 0], out[j-1, 1] = wp, w
    return out

def osc(vecs, sign):
    """total variation of the (monotone) phase along the energy grid; sign=-1 left (decreasing), +1 right (increasing)"""
    th = np.arctan2(vecs[1], vecs[0])
    d = np.diff(th)
    d = (sign*d) % np.pi   # increments in [0,pi)
    d = np.where(d > np.pi-1e-6, 0.0, d)
    return d.sum()

def H(lam, V):
    n = len(V)
    return np.diag(lam*np.asarray(V, float))+np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1)

# check 1
bad = 0; cnt = 0; mn = 9
for trial in range(4000):
    lam = rng.choice([0.2, 0.45, 1.0, 2.0])
    n = int(rng.integers(4, 60))
    V = rng.choice([-1, 1], n)
    ev = np.linalg.eigvalsh(H(lam, V))
    k = int(rng.integers(0, n-1))
    a, b = ev[k], ev[k+1]
    w = b-a
    if w < 1e-8: continue
    I = (a-1e-3*w, b+1e-3*w)
    # adaptive grid: refine near the eigenvalues of all left and right sub-boxes
    grid = [np.linspace(I[0], I[1], 4001)]
    for j in range(1, n+1):
        for sub in (V[:j], V[j-1:]):
            e = np.linalg.eigvalsh(H(lam, sub))
            e = e[(e > I[0]-w) & (e < I[1]+w)]
            for x in e:
                g = x+w*np.concatenate([-np.logspace(-14, 0, 60), np.logspace(-14, 0, 60)])
                grid.append(g[(g >= I[0]) & (g <= I[1])])
    grid = np.unique(np.concatenate(grid))
    L = left_vecs(grid, lam, V); R = right_vecs(grid, lam, V)
    j = int(rng.integers(0, n+1))
    s = osc(L[j], -1)+osc(R[j], 1)
    cnt += 1
    mn = min(mn, s)
    if s < np.pi-1e-6:
        bad += 1
    if trial > 400: break
print("check1: trials", cnt, "violations", bad, "min of sum/pi", mn/np.pi)

# check 4: derivative formula
lam = 0.45; V = rng.choice([-1, 1], 12); E0 = 0.7
def unnorm(E, V, lam):
    u = [0.0, 1.0]
    for v in V: u.append((E-lam*v)*u[-1]-u[-2])
    return np.array(u)   # u_0..u_{n+1}
h = 1e-6
for j in (1, 5, 12):
    u = unnorm(E0, V, lam); up = unnorm(E0+h, V, lam); um = unnorm(E0-h, V, lam)
    th = lambda x: np.arctan2(x[j], x[j+1])
    print("check4 j", j, (th(up)-th(um))/(2*h), -(u[1:j+1]**2).sum()/(u[j]**2+u[j+1]**2))
