r"""Tests of the proof of Theorem 1 (Section 4) and of formula (3.8), on finite groups.

Gamma = Z_{M1} x ... ; A, X small, X quasi-independent modulo 2A-2A.  All functions of w, W, t that occur are
trigonometric polynomials with at most two factors of degree <= 1 in each variable; so the integrals over the circle
can be replaced by means over the 4th roots of unity without any error.  Double precision otherwise.
"""
import itertools
import math
from fractions import Fraction

import numpy as np

from test_lemma1 import Grp, multi, sumset

rng = np.random.default_rng(7)
R4 = np.array([1, 1j, -1, -1j])


def quasi_mod(G, X, V):
    """is X quasi-independent modulo the set V?"""
    for n in itertools.product((-1, 0, 1), repeat=len(X)):
        if any(n):
            s = tuple(sum(c * x[i] for c, x in zip(n, X)) % m for i, m in enumerate(G.mods))
            if s in V:
                return False
    return True


def psi(z):
    return z / np.maximum(1.0, np.abs(z))


def one(G, A, X, d, check_law=True):
    """X as a list of elements; returns the largest deviations"""
    V2 = multi(G, A, 2, 2)
    AmA = sorted(multi(G, A, 1, 1))
    E = sorted(sumset(G, A, A))
    allg = [tuple(int(v) for v in p) for p in G.pts]
    idx = {g: i for i, g in enumerate(allg)}
    XE, XX, Xall = G.chars(E), G.chars(X), G.chars(allg)          # Xall[g, chi]
    J = np.abs(XE.sum(1)) ** 2 / len(E)                           # density of J
    Jh = (np.conj(Xall).T @ J / G.size).real
    D = Fraction(len(E), len(A))
    # support of J^, (4.1)
    supp = {allg[i] for i in range(G.size) if abs(Jh[i]) > 1e-9}
    assert supp == V2
    for h in AmA:
        assert Jh[idx[h]] >= 1 / float(D) - 1e-9
    nX = len(X)
    ws = list(itertools.product(range(4), repeat=nX))
    Tw = {}
    for w in ws:
        dens = J.copy()
        for x in range(nX):
            dens = dens * (1 + (np.conj(R4[w[x]]) * XX[:, x]).real)
        assert dens.min() > -1e-12
        Tw[w] = dens
    mass = np.array([Tw[w].mean() for w in ws])
    if not quasi_mod(G, X, V2):
        return ("control", np.abs(mass - 1).max())
    assert np.abs(mass - 1).max() < 1e-10
    Th = {w: np.conj(Xall).T @ Tw[w] / G.size for w in ws}        # T_w^(chi)
    # Fourier coefficients a(chi, n)
    a = {}
    for n in itertools.product((-1, 0, 1), repeat=nX):
        a[n] = sum(np.prod([R4[w[x]] ** n[x] for x in range(nX)]) * Th[w] for w in ws) / len(ws)
        shift = [idx[tuple((c[i] - sum(n[x] * X[x][i] for x in range(nX))) % m for i, m in enumerate(G.mods))] for c in allg]
        assert np.abs(a[n] - 2.0 ** (-sum(map(abs, n))) * Jh[shift]).max() < 1e-9       # (4.2)
    beta = 1 / (2 * float(D))
    for x in range(nX):
        e = tuple(1 if y == x else 0 for y in range(nX))
        for h in AmA:
            assert abs(a[e][idx[G.add(X[x], h)]]) >= beta - 1e-9
    # conditional expectation of w_x given g equals x(g)/2 (second derivation of the influences)
    for x in range(nX):
        cond = sum(R4[w[x]] * Tw[w] for w in ws) / len(ws)
        assert np.abs(cond - 0.5 * XX[:, x] * J).max() < 1e-9
    # Step 4: N^t for sets A''_x in x + (A-A) with d elements and random unimodular eps
    Sx, Aset, eps = [], [], []
    for x in range(nX):
        el = [G.add(X[x], AmA[i]) for i in rng.choice(len(AmA), size=min(d, len(AmA)), replace=False)]
        ep = np.exp(2j * np.pi * rng.random(len(el)))
        Aset.append(el)
        eps.append(ep)
        Sx.append(G.chars(el) @ ep / math.sqrt(len(el)))
    dev38 = devlaw = devmean = 0.0
    ts = list(itertools.product(range(4), repeat=nX))
    mean = {(x, i): 0 for x in range(nX) for i in range(len(Aset[x]))}
    maxratio = 0.0
    for t in ts:
        # N^t^(chi, n)
        Nh = {}
        for n in itertools.product((-1, 0, 1), repeat=nX):
            f = np.ones(G.size, complex)
            tn = 1
            for x in range(nX):
                if n[x]:
                    p = psi(Sx[x])
                    f = f * (p if n[x] == 1 else np.conj(p))
                    tn = tn * R4[t[x]] ** n[x]
            Nh[n] = 4.0 ** (-sum(map(abs, n))) * tn * (np.conj(Xall).T @ f) / G.size
        nuh = sum(np.abs(a[n]) ** 2 * Nh[n] for n in Nh)                                 # (3.8)
        z = tuple(0 for _ in range(nX))
        zero = idx[tuple(0 for _ in G.mods)]
        B = max(np.abs(Nh[n][[i for i in range(G.size) if not (n == z and i == zero)]]).max() for n in Nh)
        assert abs(nuh[zero] - 1) < 1e-9
        off = np.abs(np.delete(nuh, zero)).max()
        assert off <= B + 1e-9
        maxratio = max(maxratio, off / B)
        if check_law and t in (ts[0], ts[5 % len(ts)]):
            # direct law of y + s - s' (convolutions on G, no Fourier transform)
            law = np.zeros(G.size)
            addt = getattr(G, "addt", None)
            if addt is None:
                P = G.pts
                mult = np.array([int(np.prod(G.mods[i + 1:])) for i in range(len(G.mods))])
                G.subt = ((P[:, None, :] - P[None, :, :]) % np.array(G.mods)) @ mult       # index of g - h
                G.addt = True
            for w in ws:
                N = np.ones(G.size)
                for x in range(nX):
                    N = N * (1 + 0.5 * (R4[t[x]] * R4[w[x]] * psi(Sx[x])).real)
                for W in ws:
                    wW = tuple((p + q) % 4 for p, q in zip(w, W))
                    # law of s - s': sum_{s'} T_wW(u + s') T_W(s')
                    diff = np.zeros(G.size)
                    for sp in range(G.size):
                        # u = s - s' ; index table subt[s, s'] = u
                        diff[G.subt[:, sp]] += Tw[wW] * Tw[W][sp]
                    diff /= G.size
                    # law of y + v: sum_y N(y) diff(u - y)
                    law += (diff[G.subt] @ N) / G.size
            law /= len(ws) ** 2
            assert law.min() > -1e-9 and abs(law.mean() - 1) < 1e-9
            lawh = np.conj(Xall).T @ law / G.size
            devlaw = max(devlaw, np.abs(lawh - nuh).max())
        for x in range(nX):
            for i, b in enumerate(Aset[x]):
                mean[x, i] += R4[t[x]] * nuh[idx[G.neg(b)]] / len(ts)
    for x in range(nX):
        e = tuple(1 if y == x else 0 for y in range(nX))
        for i, b in enumerate(Aset[x]):
            val = abs(a[e][idx[b]]) ** 2 / 4 * (Xall[:, idx[b]] * np.conj(psi(Sx[x]))).mean()
            devmean = max(devmean, abs(mean[x, i] - val))
    return ("ok", devlaw, devmean, maxratio)


def main():
    stats, controls = [], []
    for mods, nX, sizes in (((97,), 2, (2, 3)), ((4, 27), 2, (2, 3)), ((2,) * 7, 2, (2, 3)), ((3,) * 4, 2, (2,)), ((6, 20), 2, (2, 3))):
        G = Grp(mods)
        for nA in sizes:
            done = 0
            tries = 0
            while done < 3 and tries < 3000:
                tries += 1
                A = [tuple(int(v) for v in G.pts[i]) for i in rng.choice(G.size, size=nA, replace=False)]
                X = [tuple(int(v) for v in G.pts[i]) for i in rng.choice(G.size, size=nX, replace=False)]
                V2 = multi(G, A, 2, 2)
                if quasi_mod(G, X, V2):
                    stats.append(one(G, A, X, 3, check_law=True))
                    done += 1
                elif len(controls) < 6 and quasi_mod(G, X, {tuple(0 for _ in mods)}):
                    r = one(G, A, X, 3)
                    controls.append(r[1])
    # |X| = 3 without the direct law (4^3 * 4^3 pairs are not needed again)
    G = Grp((199,))
    done = 0
    while done < 4:
        A = [(0,), (1,)] if done % 2 else [(0,), (5,)]
        X = [tuple(int(v) for v in G.pts[i]) for i in rng.choice(G.size, size=3, replace=False)]
        if quasi_mod(G, X, multi(G, A, 2, 2)):
            stats.append(one(G, A, X, 3, check_law=False))
            done += 1
    assert all(s[0] == "ok" for s in stats)
    print(f"{len(stats)} examples (|X| = 2, 3): supp J^ = 2A-2A, (4.1), (4.2), T_w probability measures, influences >= 1/(2D), E[w_x|g] = x(g)/2: hold")
    print(f"(3.8) against the direct law of y+s-s': largest deviation {max(s[1] for s in stats):.2e}")
    print(f"mean over t of t_x int b dnu^t against |a(b,x)|^2/4 int b conj(psi(S_x)): largest deviation {max(s[2] for s in stats):.2e}")
    print(f"max |nu^t^(chi)| / max |N^t^(chi,n)| over nonzero arguments: at most {max(s[3] for s in stats):.4f} (must be <= 1)")
    print("control: X quasi-independent but NOT modulo 2A-2A: max_w |T_w(G) - 1| =", [round(float(c), 4) for c in controls])
    assert min(controls) > 0.01


if __name__ == "__main__":
    main()
