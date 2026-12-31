"""Complete list of critical points for the end-to-end tests: vectorised start values, Newton in double precision, then polishing;
Morse count (#extrema = #saddles) as a check of completeness."""
import sys, time
import numpy as np
from e2e_full import *
from endtoend import W


def starts(Cn, ng, thr=0.6):
    """start values (k1,k2,s): local minima of |grad E_j| on a grid + everything below thr/6"""
    g = (np.arange(ng) + 0.137) * 2 * np.pi / ng
    K1, K2 = np.meshgrid(g, g, indexing="ij")
    Z1, Z2 = np.array([1, -1, 0, 0.]), np.array([0, 0, 1, -1.])
    D = np.exp(1j * (K1[..., None] * Z1 + K2[..., None] * Z2))
    lam, U = np.linalg.eig(D[..., :, None] * Cn)
    U = U / np.linalg.norm(U, axis=-2, keepdims=True)
    g1 = (np.abs(U) ** 2 * Z1[:, None]).sum(-2)
    g2 = (np.abs(U) ** 2 * Z2[:, None]).sum(-2)
    G = np.hypot(g1, g2)
    E = -np.angle(lam)
    out = []
    idx = np.argwhere(G < thr)
    for i, j, b in idx:
        # local minimum among the neighbours, comparing bands by nearest energy
        ok = True
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                if di == dj == 0:
                    continue
                a, c = (i + di) % ng, (j + dj) % ng
                m = np.argmin(np.abs(np.exp(1j * E[a, c]) - np.exp(1j * E[i, j, b])))
                if G[a, c, m] < G[i, j, b]:
                    ok = False
        if ok:
            out.append((K1[i, j], K2[i, j], E[i, j, b]))
    return out


def allcrit(C, extra, ng=160):
    w = W(C)
    Cn = np.array([[complex(e) for e in r] for r in w.C])
    found = []

    def add(k1, k2, s):
        try:
            x, err = w.newton(k1, k2, s)
        except Exception:
            return
        if err > 1e-90 or max(abs(float(e.imag.mid())) for e in x) > 1e-60:
            return
        s = x[2].real.mid()
        n = int(math.floor(float(s) / math.pi + 1e-9))
        k = [float(e.real.mid()) % (2 * math.pi) for e in x[:2]]
        s = (s - PI * n).mid()
        if n % 2:
            k = [(q + math.pi) % (2 * math.pi) for q in k]
        for s2, k2_ in found:
            if abs(float((s - s2).mid())) < 1e-30 and all(min(abs(a - b), 2 * math.pi - abs(a - b)) < 1e-6 for a, b in zip(k, k2_)):
                return
        found.append((s, k))
    for e in extra:
        add(*e)
    for e in starts(Cn, ng):
        add(*e)
    found.sort(key=lambda q: float(q[0]))
    return found


def types(C, cr):
    """sign of det Hess E at every critical point: +1 extremum, -1 saddle (finite differences of the band)"""
    Cn = np.array([[complex(C[i, j]) for j in range(4)] for i in range(4)])
    Z1, Z2 = np.array([1, -1, 0, 0.]), np.array([0, 0, 1, -1.])

    def E(k1, k2, e0):
        D = np.exp(1j * (k1 * Z1 + k2 * Z2))
        lam = np.linalg.eigvals(D[:, None] * Cn)
        d = -np.angle(lam * np.exp(1j * e0))
        return d[np.argmin(abs(d))]
    h = 1e-3
    out = []
    for s, k in cr:
        e0 = float(s)
        f = lambda a, b: E(k[0] + a * h, k[1] + b * h, e0)
        h11 = (f(1, 0) + f(-1, 0) - 2 * f(0, 0)) / h ** 2
        h22 = (f(0, 1) + f(0, -1) - 2 * f(0, 0)) / h ** 2
        h12 = (f(1, 1) + f(-1, -1) - f(1, -1) - f(-1, 1)) / (4 * h ** 2)
        out.append(h11 * h22 - h12 ** 2)
    return out


if __name__ == "__main__":
    for name in sys.argv[1].split(","):
        t0 = arb(sys.argv[2])
        Ct = curveI(name) if name[0] != "C" else coin_curve(name)
        typ, d, Kf, C0 = build(name)
        v0 = d["v0"]
        k2s = 2 * (arb(v0.denominator) / arb(v0.numerator)).atan()
        k1s = 2 * (arb(d["X0"].denominator) / arb(d["X0"].numerator)).atan() if typ != "C0" else arb(0)
        for ng in [int(x) for x in sys.argv[3].split(",")]:
            for tau in (t0, -t0):
                T0 = time.time()
                C = midm(Ct(acb(tau)))
                cr = allcrit(C, [(acb(0), acb(0), acb(0)), (acb(k1s), acb(k2s), acb(tau))], ng)
                ty = types(C, cr)
                print("%-4s tau=%.1e grid %d: %d critical points mod iota, %d extrema, %d saddles, min |det Hess| %.3g; energies %s (%.0f s)" % (
                    name, float(tau), ng, len(cr), sum(x > 0 for x in ty), sum(x < 0 for x in ty), min(abs(x) for x in ty),
                    " ".join("%.7g" % float(s) for s, k in cr), time.time() - T0))
                sys.stdout.flush()
