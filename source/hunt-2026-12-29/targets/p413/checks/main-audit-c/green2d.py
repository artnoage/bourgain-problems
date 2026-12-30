"""Numerical test of Lemma 18.1 / Proposition 18.2 (evidence only).  lambda = 20, normalized v1 (odd, type II), v2 (odd).

A. g from the residue formula of 18.1(c), M = 40: residual |(H'-E)g - delta_0| in l^2(Z^2), |g|, boundary part; compared with e^{-4 g3 M}=e^{-M/5}.
   Energies: random, resonant |e_i+e'_j-E| = 1e-3, 1e-6, and E=0 with y=-x+z (exact antidiagonal resonance at distance z),
   and phases with a vanishing slope (x = critical phase of a mode).
B. J_{M,g3}(0;H_theta,E) itself (least squares), M = 14: ratio J/(e^{-2 g3 M}/4) as a function of the distance z to the exact resonance.
"""
import numpy as np
import scipy.linalg as sl

lam = 20.0
om = (np.sqrt(5)-1)/2
tp = 2*np.pi
g3 = 1/20
rng = np.random.default_rng(11)
s_ = np.sqrt(5/12)
A = {1: 2.5*s_-2*s_**3, 2: 3*np.sqrt(3)/4}


def v(kind, x):
    return (np.sin(tp*x)+0.5*np.sin((3 if kind == 1 else 2)*tp*x))/A[kind]


def h1(kind, x, M):
    n = np.arange(-M, M+1)
    return np.diag(v(kind, x+n*om))+(np.diag(np.ones(2*M), 1)+np.diag(np.ones(2*M), -1))/lam


def green(kind, x, y, E, M):
    e, u = np.linalg.eigh(h1(kind, x, M))
    f, p = np.linalg.eigh(h1(kind, y, M))
    c = M
    thr = np.exp(-M/4)
    I = np.abs(u[c]) >= thr
    J = np.abs(p[c]) >= thr
    s = E-f
    # intervals around e_i, i in I, that contain no E-e'_j, j in J
    D = np.abs(e[I][:, None]-s[J][None, :])
    delta = D.min()
    hw = delta/3
    ins = np.zeros_like(e, bool)
    jns = np.zeros_like(s, bool)
    for e0 in e[I]:
        ins |= np.abs(e-e0) < hw
        jns |= np.abs(s-e0) < hw
    num = ins[:, None].astype(float)-jns[None, :].astype(float)
    den = e[:, None]-s[None, :]
    kap = np.where(num == 0, 0, num/np.where(den == 0, 1, den))
    g = (u*u[c])@kap@(p*p[c]).T
    Hx, Hy = h1(kind, x, M), h1(kind, y, M)
    R = Hx@g+g@Hy.T-E*g
    R[c, c] -= 1
    bd = np.sqrt((g[0]**2).sum()+(g[-1]**2).sum()+(g[:, 0]**2).sum()+(g[:, -1]**2).sum())/lam
    return np.sqrt((R**2).sum()+bd**2), np.linalg.norm(g), bd, delta


M = 40
print("A. M=40, e^{-M/5} = %.2e, e^{M^b} = %.1e" % (np.exp(-M/5), np.exp(M**0.95)))
for kind in (1, 2):
    for name in ("random E", "resonant 1e-3", "resonant 1e-6", "E=0,y=-x+1e-3", "E=0,y=-x+1e-6", "critical phase", "E=z/3,y=-x+3om+1e-5"):
        w = []
        for tr in range(60):
            x, y = rng.random(2)
            E = rng.uniform(-2, 2)
            if name.startswith("resonant"):
                e, u = np.linalg.eigh(h1(kind, x, M))
                f, p = np.linalg.eigh(h1(kind, y, M))
                i, j = np.argmax(np.abs(u[M])), np.argmax(np.abs(p[M]))
                E = e[i]+f[j]+float(name.split()[1])
            if name.startswith("E=0"):
                y, E = -x+float(name.split("+")[1]), 0.0
            if name.startswith("critical"):
                # x at a critical point of v (slope of the mode at 0 nearly 0), E = sum of the two central energies + 1e-4
                x = 0.25 if kind == 1 else 1/6
                x = x+rng.uniform(-1e-6, 1e-6)
                e, u = np.linalg.eigh(h1(kind, x, M))
                f, p = np.linalg.eigh(h1(kind, y, M))
                E = e[np.argmax(np.abs(u[M]))]+f[np.argmax(np.abs(p[M]))]+1e-4
            if name.startswith("E=z"):
                y, E = -x+3*om+1e-5, 1e-5/3
            w.append(green(kind, x, y, E, M))
        w = np.array(w)
        print(f"  v{kind} {name:22s} max residual {w[:, 0].max():.2e}  median {np.median(w[:, 0]):.2e}  max|g| {w[:, 1].max():.2e}  max boundary {w[:, 2].max():.1e}  min dist {w[:, 3].min():.1e}")


def Jmin(kind, x, y, E, M):
    n = 2*M+1
    k0 = np.exp(-2*g3*M-2*M**0.95)
    Vx, Vy = v(kind, x+np.arange(-M, M+1)*om), v(kind, y+np.arange(-M, M+1)*om)
    # T maps functions on Q_M to functions on Q_{M+1}
    N = n+2
    T = np.zeros((N*N, n*n))
    idx = lambda a, b: (a+1)*N+(b+1)
    for a in range(n):
        for b in range(n):
            col = a*n+b
            T[idx(a, b), col] = Vx[a]+Vy[b]-E
            for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                T[idx(a+da, b+db), col] = 1/lam
    d = np.zeros(N*N)
    d[idx(M, M)] = 1
    TT = T.T@T+k0*np.eye(n*n)
    rhs = T.T@d
    g = sl.solve(TT, rhs, assume_a='pos')
    # refine once
    g += sl.solve(TT, rhs-TT@g, assume_a='pos')
    r = T@g-d
    return r@r+k0*g@g


M = 14
print("B. M=14: J/(e^{-2 g3 M}/4) for E=0, y=-x+z;   e^{-M^b} = %.1e, e^{-M^{1/5}} = %.2f" % (np.exp(-M**0.95), np.exp(-M**0.2)))
for kind in (1, 2):
    for z in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-9, 0.0):
        r = [Jmin(kind, x, -x+z, 0.0, M)/(np.exp(-2*g3*M)/4) for x in (0.0371, 0.1234, 0.2718, 0.4142, 0.8765)]
        print(f"  v{kind} z={z:.0e}: ", "  ".join(f"{a:.2e}" for a in r))
