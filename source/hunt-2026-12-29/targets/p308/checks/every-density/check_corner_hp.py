"""Numerical checks for the corner estimate in an arbitrary passive exterior (a search for errors, not a proof).

Geometry: V = [-L,L]^2 minus the four corner sites, Z = sites of V with outer neighbours, B = outer neighbours of V.
Exterior: random complex symmetric T on B with Im T <= 0, several adversarial families. Ball arithmetic (python-flint, 300 bits),
because the resonances of the missing corner mode are far narrower than double precision.

 (I1a) K_eta = K'_eta + D^eta D^eta^T/(u - zeta^eta)
 (I1b) ||Theta|| > 1/eta  =>  max_z Im K_eta(z,z) >= 1/(4|Z| eta)
 (I2)  Im zeta^1 >= |d|^2
 (I3)  narrow case, on the test event at z1:  |u - zeta^eta| <= 16 |Z| eta |d_{z1}|^2
 (I5)  weight of the test event at z1, integrated over u = v_{e3}, v = v_{e1} in K' x K' (K' an interval or a fat Cantor set)
"""
import sys
import numpy as np
import flint
from flint import acb, arb, acb_mat

flint.ctx.prec = 300
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def geometry(L):
    V = [(i, j) for i in range(-L, L + 1) for j in range(-L, L + 1) if not (abs(i) == L and abs(j) == L)]
    Vs = set(V)
    nb = lambda x: [(x[0] + 1, x[1]), (x[0] - 1, x[1]), (x[0], x[1] + 1), (x[0], x[1] - 1)]
    B = sorted({y for x in V for y in nb(x) if y not in Vs})
    Z = [x for x in V if any(y not in Vs for y in nb(x))]
    M = np.zeros((len(Z), len(B)))
    bi = {b: i for i, b in enumerate(B)}
    for i, z in enumerate(Z):
        for y in nb(z):
            if y in bi:
                M[i, bi[y]] = 1
    return V, Z, B, M, nb


KINDS = ["real", "weak", "absorb", "force", "force+abs"]


def exterior(nB, kind, idx):
    A = rng.normal(size=(nB, nB))
    T = (A + A.T) / 2 * rng.choice([0.1, 1, 10])
    X = np.zeros((nB, nB))
    if kind == "weak":
        R = rng.normal(size=(nB, 3))
        X = 10.0 ** rng.uniform(-12, -2) * R @ R.T
    elif kind == "absorb":
        R = rng.normal(size=(nB, nB))
        X = R @ R.T / nB
    elif kind.startswith("force"):
        e1, e2, e3 = idx
        n = np.zeros(nB)
        n[[e1, e2, e3]] = np.array([-1, -1, 1]) / np.sqrt(3)
        P = np.zeros((nB, nB))
        for e in idx:
            P[e, e] = 1
        Q = P - np.outer(n, n)
        s = 10.0 ** rng.uniform(0, 6)
        keep = np.setdiff1d(np.arange(nB), idx)
        T[np.ix_(idx, keep)] *= 10.0 ** rng.uniform(-4, 0)
        T[np.ix_(keep, idx)] = T[np.ix_(idx, keep)].T
        T[np.ix_(idx, idx)] *= 0.2
        T += s * Q
        if kind == "force+abs":
            R = rng.normal(size=(nB, 3)) * 10.0 ** rng.uniform(-4, 0)
            X = R @ R.T
    return T - 1j * X


def F(A):
    A = np.atleast_2d(A)
    return acb_mat(A.shape[0], A.shape[1], [acb(complex(x).real, complex(x).imag) for x in A.ravel()])


def sub(A, r, c):
    return acb_mat(len(r), len(c), [A[int(i), int(j)] for i in r for j in c])


def absq(z):
    return z.real * z.real + z.imag * z.imag


def flo(x):
    return float(x.mid()) if isinstance(x, arb) else float(x)


def identities(L, trials):
    V, Z, B, M, nb = geometry(L)
    nZ, nB = len(Z), len(B)
    bi, zi = {b: i for i, b in enumerate(B)}, {z: i for i, z in enumerate(Z)}
    idx = [bi[(L + 1, L - 1)], bi[(L - 1, L + 1)], bi[(L, L)]]
    e3, z1 = idx[2], zi[(L, L - 1)]
    MF, GF = F(M), F(M.T @ M)
    oth = [i for i in range(nB) if i != e3]
    w = dict(I1a=0.0, I1b=np.inf, I2=np.inf, I3=0.0)
    cnt = dict(bad=0, test=0, narrow=0)
    for tr in range(trials):
        T = F(exterior(nB, KINDS[tr % 5], idx) + np.diag(rng.uniform(-1, 1, nB)))
        eta = 10.0 ** rng.uniform(-7, -2.5)

        def sol(et):
            Te = T - GF * acb(0, et)
            Ri = sub(Te, oth, oth).inv()
            zz = Ri * sub(Te, oth, [e3]) * acb(-1)
            zeta = -(Te[e3, e3] + (sub(Te, [e3], oth) * zz)[0, 0])
            Mo = sub(MF, range(nZ), oth)
            D = Mo * zz + sub(MF, range(nZ), [e3])
            return zeta, D, Mo * Ri * Mo.transpose()

        zeta1, d, Kp1 = sol(1.0)
        zetae, De, Kpe = sol(eta)
        d2 = sum((absq(d[i, 0]) for i in range(nZ)), arb(0))
        w["I2"] = min(w["I2"], flo((zeta1.imag - d2) / zeta1.imag))
        k1 = np.sqrt(sum(flo(absq(Kp1[i, z1])) for i in range(nZ)))
        width = absq(De[z1, 0]) * arb(eta)
        for x in [0.003, 0.5, -2.0, 30.0, float(rng.normal() * 10 ** rng.uniform(0, 5))]:
            u = zetae.real + width * arb(x)
            Tu = acb_mat(T)
            Tu[e3, e3] = Tu[e3, e3] + acb(u)
            Ke = MF * (Tu - GF * acb(0, eta)).inv() * MF.transpose()
            Th = MF * Tu.inv() * MF.transpose()
            q = acb(u) - zetae
            err = max(flo(abs(Ke[i, j] - Kpe[i, j] - De[i, 0] * De[j, 0] / q).upper()) for i in range(nZ) for j in range(nZ))
            w["I1a"] = max(w["I1a"], err)
            hs = np.array([[complex(flo(Th[i, j].real), flo(Th[i, j].imag)) for j in range(nZ)] for i in range(nZ)])
            if np.linalg.norm(hs, 2) > 1 / eta:
                cnt["bad"] += 1
                w["I1b"] = min(w["I1b"], max(flo(Ke[i, i].imag) for i in range(nZ)) * 4 * nZ * eta)
            if flo(Ke[z1, z1].imag) >= 1 / (4 * nZ * eta):
                cnt["test"] += 1
                if k1 <= 1 / (16 * np.sqrt(nZ)):
                    cnt["narrow"] += 1
                    w["I3"] = max(w["I3"], flo(abs(q) / (arb(16 * nZ * eta) * absq(d[z1, 0]))))
    print(f"L={L} |Z|={nZ} |B|={nB}  counts {cnt}")
    print("  I1a max abs. error of the rank one formula  %.2e" % w["I1a"])
    print("  I1b min of max_z Im K_eta(z,z) * 4|Z|eta     %.3f  (claim >= 1)" % w["I1b"])
    print("  I2  min (Im zeta - |d|^2)/Im zeta            %.2e (claim >= 0)" % w["I2"])
    print("  I3  max |u-zeta^eta|/(16|Z|eta|d_z1|^2)      %.3f  (claim <= 1)" % w["I3"], flush=True)


def cantor(level, ratio=0.12):
    iv = [(-1.0, 1.0)]
    for m in range(level):
        g = ratio / 1.6 ** m
        iv = [p for a, b in iv for p in ((a, (a + b) / 2 - g * (b - a) / 2), ((a + b) / 2 + g * (b - a) / 2, b))]
    return iv


class Pair:
    """exact reduction to the two sites e1 (variable v) and e3 (variable u)"""
    z1 = None

    def __init__(self, T, k, eta, M, idx, z1):
        nZ, nB = M.shape
        self.nZ, self.eta = nZ, eta
        MF, GF, TF = F(M), F(M.T @ M), F(T)
        e1, _, e3 = idx
        pr = [e1, e3]
        rs = [i for i in range(nB) if i not in pr]
        kk = F(k.reshape(-1, 1))
        for name, et in (("one", 1.0), ("eta", eta)):
            Te = TF - GF * acb(0, et)
            R = sub(Te, rs, rs).inv()
            C = R * sub(Te, rs, pr)
            S = sub(Te, pr, pr) - sub(Te, pr, rs) * C
            Mr = sub(MF, range(nZ), rs)
            Mx = sub(MF, range(nZ), pr) - Mr * C
            if name == "one":
                Rk = R * sub(kk, rs, [0])
                self.S, self.Mx, self.a0 = S, Mx, Mr * Rk
                self.ks = sub(kk, pr, [0]) - sub(Te, pr, rs) * Rk
            else:
                self.Se = S
                m = sub(MF, [z1], rs)
                self.Ke0 = (m * R * m.transpose())[0, 0]
                self.me = [Mx[z1, 0], Mx[z1, 1]]

    def u_integrals(self, v, K):
        S, Se = self.S, self.Se
        v = acb(v)
        p, pe = v + S[0, 0], v + Se[0, 0]
        zeta = S[0, 1] * S[0, 1] / p - S[1, 1]
        beta = self.ks[1, 0] - S[0, 1] * self.ks[0, 0] / p
        al = [self.a0[i, 0] + self.Mx[i, 0] * self.ks[0, 0] / p for i in range(self.nZ)]
        db = [(self.Mx[i, 1] - self.Mx[i, 0] * S[0, 1] / p) * beta for i in range(self.nZ)]
        a2 = sum((absq(x) for x in al), arb(0))
        b2 = sum((absq(x) for x in db), arb(0))
        ab = sum((x * y.conjugate() for x, y in zip(al, db)), acb(0))
        ze = Se[0, 1] * Se[0, 1] / pe - Se[1, 1]
        D2 = (self.me[1] - self.me[0] * Se[0, 1] / pe) ** 2
        k0 = arb(1 / (4 * self.nZ * self.eta)) - (self.Ke0 + self.me[0] ** 2 / pe).imag
        s = ze.imag
        disc = D2.imag * D2.imag - 4 * k0 * (k0 * s * s - D2.real * s)
        lo, hi = arb(-1), arb(1)
        if flo(k0) > 0:
            test = []
            if flo(disc) > 0:
                r = disc.sqrt()
                test = [(ze.real + (D2.imag - r) / (2 * k0), ze.real + (D2.imag + r) / (2 * k0))]
        else:
            test = [(lo, hi)]  # upper bound: count everything

        def prim(x):  # primitive of |al + db/(x - zeta)|^2
            y = x - zeta.real
            t = zeta.imag
            at = (y / t).atan()
            lg = (y * y + t * t).log() / 2
            return a2 * x + 2 * (ab * acb(lg, -at)).real + b2 / t * at

        tot = bad = arb(0)
        for a, b in K:
            a, b = arb(a), arb(b)
            tot += prim(b) - prim(a)
            for x, y in test:
                l, h = (x if flo(x - a) > 0 else a), (y if flo(b - y) > 0 else b)
                if flo(h - l) > 0:
                    bad += prim(h) - prim(l)
        return flo(tot), flo(bad)

    def ratio(self, K, nv=60):
        """quadrature in v with points refined near the special values of v"""
        S, Se = self.S, self.Se
        spec = [flo((-S[0, 0]).real), flo((-Se[0, 0]).real)]
        z = self.zero_d()
        if z is not None:
            spec.append(z.real)
        pts = [np.linspace(-1, 1, nv + 1)]
        off = np.concatenate([[0], np.logspace(-9, 0, 28)])
        for c in spec:
            if abs(c) < 2:
                pts += [c + off, c - off]
        g = np.unique(np.clip(np.concatenate(pts), -1, 1))
        tot = bad = 0.0
        for a, b in K:
            h = np.unique(np.concatenate([[a, b], g[(g > a) & (g < b)]]))
            for x, w in zip((h[1:] + h[:-1]) / 2, np.diff(h)):
                if w < 1e-13:
                    continue
                t, q = self.u_integrals(x, K)
                tot += w * t
                bad += w * q
        return bad / tot

    def zero_d(self):
        a, b = self.Mx[self.z1, 1], self.Mx[self.z1, 0] * self.S[0, 1]
        if flo(abs(a)) == 0:
            return None
        r = b / a - self.S[0, 0]
        return complex(flo(r.real), flo(r.imag))


def weighted(L, exteriors, climb):
    V, Z, B, M, nb = geometry(L)
    nZ, nB = len(Z), len(B)
    bi, zi = {b: i for i, b in enumerate(B)}, {z: i for i, z in enumerate(Z)}
    idx = [bi[(L + 1, L - 1)], bi[(L - 1, L + 1)], bi[(L, L)]]
    z1 = zi[(L, L - 1)]
    Pair.z1 = z1
    sets = {"interval": [(-1.0, 1.0)], "Cantor(4)": cantor(4)}
    for name, K in sets.items():
        for eta in (1e-3, 1e-5, 1e-7):
            best, res = None, []
            for tr in range(exteriors):
                kind = KINDS[tr % 5]
                T = exterior(nB, kind, idx) + np.diag(rng.uniform(-1, 1, nB))
                k = rng.normal(size=nB)
                r = Pair(T, k, eta, M, idx, z1).ratio(K, 30)
                res.append(r)
                if best is None or r > best[0]:
                    best = (r, T, k, kind)
            r0 = best[0]
            for it in range(climb):  # hill climbing over exteriors and sources; Im T <= 0 is kept
                sc = 10.0 ** rng.uniform(-4, 0)
                A = rng.normal(size=(nB, nB)) * (rng.random((nB, nB)) < 0.1)
                f = 1 + sc * rng.normal()
                T = best[1].real * (1 if rng.random() < 0.5 else f) + sc * (A + A.T) + 1j * best[1].imag * abs(f) ** rng.integers(0, 4)
                k = best[2] + sc * rng.normal(size=nB) * (rng.random(nB) < 0.3)
                r = Pair(T, k, eta, M, idx, z1).ratio(K, 30)
                if r > best[0]:
                    best = (r, T, k, best[3])
            per = " ".join(f"{q}:{max(res[i::5]):.1e}" for i, q in enumerate(KINDS))
            print(f"  I5 {name:10s} eta={eta:.0e}  random max {r0:.2e} ({per})  after climbing {best[0]:.2e}"
                  f"  compare |Z|eta={nZ*eta:.1e} eta^(1/5)={eta**0.2:.1e}", flush=True)


if __name__ == "__main__":
    identities(3, 60)
    identities(4, 30)
    weighted(2, 25, 60)
