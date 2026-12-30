"""Numerical test of (P)_M near the exact resonance (evidence only).

lambda = 20, omega = golden mean, normalized potentials v1 (odd, type II), v2 (odd).
A. global: x = t, y = T x + j omega + z*(a+b t), E = Ehat*z.  M-modes are computed as eigenpairs on [-M/4,M/4] with boundary residual
   <= exp(-M^0.65).  Statistic: fraction of t with  min |e + s e' - E| < eps * o_{s,M}(x,y,E).   It should not depend on z as z -> 0.
B. critical regime: a pair of sites with a tiny gap; z = (0.01 ... 100)*gap; t in a window around the avoided crossing;
   ratio  min_{i,j} |e_i(x) - e_j(x+z dhat) - z Ehat| / z.
"""
import numpy as np

lam = 20.0
om = (np.sqrt(5)-1)/2
tp = 2*np.pi
rng = np.random.default_rng(7)
s_ = np.sqrt(5/12)
A = {1: 2.5*s_-2*s_**3, 2: 3*np.sqrt(3)/4}


def v(kind, x):
    return (np.sin(tp*x)+0.5*np.sin((3 if kind == 1 else 2)*tp*x))/A[kind]


def ham(kind, x, lo, hi):
    n = np.arange(lo, hi+1)
    x = np.atleast_1d(x)
    m = np.zeros((len(x), len(n), len(n)))
    i = np.arange(len(n))
    m[:, i, i] = v(kind, x[:, None]+n*om)
    m[:, i[:-1], i[1:]] = 1/lam
    m[:, i[1:], i[:-1]] = 1/lam
    return m


def dist(a):
    return np.abs(a-np.round(a))


G = {1: [(1, 0.0, 1), (1, 0.5, -1), (-1, 0.0, -1), (-1, 0.5, 1)],
     2: [(1, 0.0, 1), (-1, 0.0, -1)]}


def offs(kind, s, M, x, y, E):
    J = int(np.floor(3*M/4))
    j = np.arange(-J, J+1)
    best = np.full(x.shape, np.inf)
    for (e, c, chi) in G[kind]:
        if chi == -s:
            best = np.minimum(best, dist((y-e*x-c)[:, None]-j*om).min(axis=1))
    return np.minimum(1, np.maximum(np.abs(E), best))


def modes(kind, x, M):
    K = M//4
    E, V = np.linalg.eigh(ham(kind, x, -K, K))
    res = np.sqrt(V[:, 0, :]**2+V[:, -1, :]**2)/lam
    return E, res <= np.exp(-M**0.65)


print("A. fraction of t with min|e+s e'-E| < eps*o   (columns eps = 1, 0.1, 0.018=exp(-M^0.4), 1e-3)")
M = 32
nt = 40000
t = (np.arange(nt)+rng.random(nt))/nt
for kind in (1, 2):
    for (e, c, chi) in G[kind]:
        s = -chi
        for j in ((0, 7) if not (e == 1 and c == 0.0) else (3, 7)):
            for z in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10):
                a, b, Eh = 0.6, -0.9, 0.35
                x = 0.123+1.0*t
                y = e*x+c+j*om+z*(a+b*t)
                E = Eh*z
                Ex, gx = modes(kind, x, M)
                Ey, gy = modes(kind, y, M)
                diff = np.abs(Ex[:, :, None]+s*Ey[:, None, :]-E)
                diff[~(gx[:, :, None] & gy[:, None, :])] = np.inf
                mn = diff.min(axis=(1, 2))
                o = offs(kind, s, M, x, y, E)
                r = mn/o
                print(f"  v{kind} T=({e:+d}x+{c}) s={s:+d} j={j} z={z:.0e}: ",
                      "  ".join(f"{np.mean(r < ep):.4f}" for ep in (1, 0.1, 0.018, 1e-3)), f"  min ratio {r.min():.1e}")

print("B. critical regime: z comparable with the gap of an avoided crossing")
for kind in (1, 2):
    lo, hi = -10, 10
    for (n1, n2) in ((-1, 1), (-1, 2), (-2, 2)):
        # crossing v(x+n1 om) = v(x+n2 om) with a reflection: search on a grid, refine by minimizing the gap
        xs = np.linspace(0, 1, 20001)
        E = np.linalg.eigvalsh(ham(kind, xs, lo, hi))
        f = v(kind, xs+n1*om)-v(kind, xs+n2*om)
        cr = np.where(f[:-1]*f[1:] < 0)[0]
        for c0 in cr[:2]:
            xc = xs[c0]-f[c0]*(xs[c0+1]-xs[c0])/(f[c0+1]-f[c0])
            width = 1e-3
            for _ in range(12):
                xx = xc+width*np.linspace(-1, 1, 201)
                E, V = np.linalg.eigh(ham(kind, xx, lo, hi))
                w = V[:, n1-lo, :]**2+V[:, n2-lo, :]**2
                idx = np.argsort(-w, axis=1)[:, :2]
                g = np.abs(E[np.arange(201), idx[:, 0]]-E[np.arange(201), idx[:, 1]])
                k = np.argmin(g)
                xc, gap = xx[k], g[k]
                width /= 5
            slope = abs((v(kind, xc+1e-6+n1*om)-v(kind, xc-1e-6+n1*om)-v(kind, xc+1e-6+n2*om)+v(kind, xc-1e-6+n2*om))/2e-6)
            wid = gap/slope
            if gap < 1e-9:
                continue
            print(f"  v{kind} sites ({n1},{n2}) crossing x={xc:.6f} gap={gap:.3e} width={wid:.2e}")
            for q in (0.01, 0.1, 0.5, 1, 2, 10, 100):
                z = q*gap
                worst = []
                for trial in range(6):
                    w3 = rng.uniform(-1, 1, 3)
                    w3 /= np.abs(w3).max()
                    tt = xc+wid*np.linspace(-20, 20, 20001)
                    dh = w3[0]+w3[1]*(tt-xc)/(20*wid)
                    Eh = w3[2]
                    E1 = np.linalg.eigvalsh(ham(kind, tt, lo, hi))
                    E2 = np.linalg.eigvalsh(ham(kind, tt+z*dh, lo, hi))
                    D = np.abs(E1[:, :, None]-E2[:, None, :]-z*Eh).min(axis=(1, 2))/z
                    worst.append([np.mean(D < ep) for ep in (0.3, 0.1, 0.03, 0.01, 0.003)])
                print(f"    z/gap={q:<6g} max over 6 random (dhat,Ehat) of the fraction of the window with ratio < 0.3,0.1,0.03,0.01,0.003: ",
                      "  ".join(f"{x:.3f}" for x in np.max(worst, axis=0)))
