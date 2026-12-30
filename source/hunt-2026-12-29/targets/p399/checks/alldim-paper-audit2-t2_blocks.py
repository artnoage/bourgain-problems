"""T2/T3: numerical size of N(m) (paper (9.5)) for d = 2, with the true phase T log|x-y|.
A = cube of side a at xA, B' = cube of side b' at yB', a T b = 3.
N(m)^2 a^d = largest eigenvalue of G_{B,B1} = int_A m m e^{iT(Phi(x,yB)-Phi(x,yB1))} dx  (midpoint rule on each A')."""
import numpy as np, sys, time
rng = np.random.default_rng(3)

def cells(center, side, L):
    # centres of the L^2 subcubes
    s = side/L
    g = (np.arange(L)+.5)*s - side/2
    X, Y = np.meshgrid(g, g, indexing='ij')
    return np.stack([X.ravel()+center[0], Y.ravel()+center[1]], 1), s

def Nm(xA, a, yB, bp, L, m1, m2, q=6, general=None):
    """m1,m2 boolean arrays over subcubes (product form) or general = boolean matrix (#A', #B)."""
    Ac, ap = cells(xA, a, L); Bc, b = cells(yB, bp, L)
    T = 3/(a*b)
    off, _ = cells((0, 0), ap, q)
    if general is None:
        Ai = np.nonzero(m1)[0]; Bi = np.nonzero(m2)[0]
        if len(Ai) == 0 or len(Bi) == 0: return 0.
    else:
        Ai = np.arange(L*L); Bi = np.arange(L*L)
    yb = Bc[Bi]
    G = np.zeros((len(Bi), len(Bi)), complex)
    w = (ap/q)**2
    chunk = max(1, 200000//(q*q*max(1, len(Bi)//50+1)))
    for s in range(0, len(Ai), chunk):
        idx = Ai[s:s+chunk]
        x = (Ac[idx][:, None, :]+off[None, :, :]).reshape(-1, 2)
        dx = x[:, None, :]-yb[None, :, :]
        E = np.exp(1j*T*.5*np.log((dx**2).sum(2)))
        if general is not None:
            E = E*np.repeat(general[idx][:, Bi], q*q, axis=0)
        G += w*(E.conj().T@E)
    lam = np.linalg.eigvalsh(G)[-1]
    return np.sqrt(max(lam, 0)/a**2)

def near_circle(C, c0, r, s, fac=1.5):
    """cubes with centre C and side s such that the circle meets the concentric cube of side 3s (approx.: distance <= fac*s)"""
    return abs(np.linalg.norm(C-c0, axis=1)-r) <= fac*s

if __name__ == '__main__':
    print("T3: product masks (random, density 1/2, or full) and non-product random masks; N(m) must not grow for product form")
    for L in (4, 8, 16, 32):
        a = 2**-3; bp = 2**-3
        xA, yB = np.array([0., 0.]), np.array([0.9, 0.35])
        full = np.ones(L*L, bool)
        r1 = rng.random(L*L) < .5; r2 = rng.random(L*L) < .5
        n_full = Nm(xA, a, yB, bp, L, full, full); n_prod = Nm(xA, a, yB, bp, L, r1, r2)
        gen = rng.random((L*L, L*L)) < .5
        # adversarial non-product mask: keep (A',B) where Re of the kernel (phase to the block centre) is positive
        Ac, ap = cells(xA, a, L); Bc, b = cells(yB, bp, L); T = 3/(a*b)
        ph = T*(np.log(np.linalg.norm(Ac[:, None]-Bc[None], axis=2))-np.log(np.linalg.norm(Ac[:, None]-yB, axis=2))-np.log(np.linalg.norm(xA-Bc, axis=1))[None]+np.log(np.linalg.norm(xA-yB)))
        adv = np.cos(ph) > 0
        n_gen = Nm(xA, a, yB, bp, L, None, None, q=5, general=gen) if L <= 16 else float('nan')
        n_adv = Nm(xA, a, yB, bp, L, None, None, q=5, general=adv) if L <= 16 else float('nan')
        print(f"L={L:3d}  full {n_full:.3f}  random product {n_prod:.3f}  random non-product {n_gen:.3f}  adversarial non-product {n_adv:.3f}", flush=True)
