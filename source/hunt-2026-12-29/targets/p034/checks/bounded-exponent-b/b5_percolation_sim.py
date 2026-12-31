"""Simulation of the whole step 3.3-3.4 of [M] on planted examples in F_p-spaces (one layer), with a general density constant lam in (3.5):
     #{b in E : bbar in U} <= lam K dim U,     s = 1/(16 lam),   u in [2s,4s],   H = 8 lam/rho,   r = ceil(8H/rho)
(the text has lam = 4 Omega log N, which gives exactly its constants).
D = log|W_{j-1}| = dim Q log p + log|W_j|,  K = |E|/D (so |E| <= KD holds with equality).
Every structural statement is verified by independent linear algebra; expectations are Monte Carlo means.
"""
import math
import sys
import numpy as np

rng = np.random.default_rng(5)


def matmul(A, B, p):
    """exact: all partial sums are integers below 2^24"""
    assert A.shape[1] * (p - 1) ** 2 < 2 ** 24
    X = A.astype(np.float32, copy=False) @ B.astype(np.float32, copy=False)
    X -= p * np.floor(X / p)
    return np.rint(X).astype(np.int16)


def echelon(M, p):
    """row echelon form with transformation: returns (rank, list of pivots, reduced matrix, transformation T with T M = reduced)"""
    M = (M % p).astype(np.int16)
    k, n = M.shape
    T = np.eye(k, dtype=np.int16)
    r = 0
    piv = []
    # only columns which are not identically zero
    for c in np.flatnonzero(M.any(axis=0)):
        if r == k:
            break
        nz = np.flatnonzero(M[r:, c])
        if len(nz) == 0:
            continue
        i = r + nz[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
            T[[r, i]] = T[[i, r]]
        inv = pow(int(M[r, c]), -1, p)
        M[r] = M[r] * inv % p
        T[r] = T[r] * inv % p
        rows = np.flatnonzero(M[:, c])
        rows = rows[rows != r]
        if len(rows):
            f = M[rows, c][:, None]
            M[rows] = (M[rows] - f * M[r]) % p
            T[rows] = (T[rows] - f * T[r]) % p
        piv.append(c)
        r += 1
    return r, piv, M, T


def rank(M, p):
    return echelon(M, p)[0] if len(M) else 0


class Coord:
    """coordinates with respect to a basis (rows of Bas)"""

    def __init__(self, Bas, p):
        self.p = p
        self.Bas = Bas
        if len(Bas):
            r, piv, _, _ = echelon(Bas, p)
            assert r == len(Bas)
            sub = Bas[:, piv]
            r2, _, red, T = echelon(sub, p)
            assert r2 == len(Bas)
            # red is a permutation-free identity because sub is invertible
            assert np.array_equal(red, np.eye(len(Bas), dtype=np.int16))
            self.piv = piv
            self.inv = T

    def __call__(self, E):
        if not len(self.Bas):
            return np.zeros((len(E), 0), dtype=np.int16), ~E.any(axis=1)
        co = matmul(E[:, self.piv], self.inv, self.p)
        cols = self.Bas.any(axis=0)
        ok = (matmul(co, self.Bas[:, cols], self.p) == E[:, cols]).all(axis=1) & ~E[:, ~cols].any(axis=1)
        return co, ok


def letters(Svec, p):
    """L = coloops: rows which occur in no relation"""
    k = len(Svec)
    r, piv, M, T = echelon(Svec, p)
    rel = T[r:]
    inrel = rel.any(axis=0) if len(rel) else np.zeros(k, bool)
    return np.flatnonzero(~inrel), np.flatnonzero(inrel), r


def decompose(E, S, p):
    Sv = E[S]
    Li, Bi, rk = letters(Sv, p)
    L, B = S[Li], S[Bi]
    if len(B):
        rB, pivB, red, _ = echelon(E[B], p)
        B0 = red[:rB]
    else:
        rB, B0 = 0, np.zeros((0, E.shape[1]), dtype=np.int16)
    assert rk == rB + len(L)
    co, ok = Coord(np.vstack([B0, E[L]]), p)(E)
    coef = co[:, rB:]
    return L, B, B0, ok, coef


def in_span(E, gens, p):
    r, piv, red, _ = echelon(gens, p) if len(gens) else (0, None, None, None)
    if r == 0:
        return ~E.any(axis=1)
    return Coord(red[:r], p)(E)[1]


def simulate(name, E, p, D, lam, nmc=60, ngrid=9, Hs=None, checks=4):
    nE, dimamb = E.shape
    dQ = rank(E, p) if nE < 4000 else in_dim(E, p)
    K = nE / D
    s = 1 / (16 * lam)
    print(f"--- {name}: p={p} |E|={nE} dim Q={dQ} D={D:.2f} K={K:.2f} lam={lam:.3f} 2s={2*s:.4f} 4s={4*s:.4f}", flush=True)
    assert 2 * s / K <= 1 and 4 * s <= K
    # psi(2s)
    T = None
    ps, EB = [], []
    for _ in range(nmc):
        S = np.flatnonzero(rng.random(nE) * K <= 2 * s)
        L, B, B0, ok, coef = decompose(E, S, p)
        ps.append(ok.sum() - len(L))
        EB.append(len(B))
    psi2s = np.mean(ps)
    err = np.std(ps) / math.sqrt(nmc)
    print(f"    psi(2s)={psi2s:.1f}+-{err:.1f}; (K/2s) E|B|={np.mean(EB)*K/(2*s):.1f}  (identity E|B|=(u/K)psi(u))")
    rho = 0.95 * psi2s / (K * D)
    if rho <= 0:
        print("    no relations")
        return
    for Hfac in (Hs or [1.0]):
        H = 8 * lam / rho * Hfac
        r = math.ceil(8 * H / rho)
        # E|L^H| over the grid
        grid = np.linspace(2 * s, 4 * s, ngrid)
        res = []
        for u in grid:
            a = []
            for _ in range(nmc):
                S = np.flatnonzero(rng.random(nE) * K <= u)
                L, B, B0, ok, coef = decompose(E, S, p)
                g = (coef[ok] != 0).sum(axis=0)
                heavy = g > H * K
                n1 = ok.sum()
                Lb = coef[ok] != 0
                n2 = (~(Lb & ~heavy[None, :]).any(axis=1)).sum() if len(L) else n1
                a.append((heavy.sum(), n1, n2, len(L), len(B), n1 - n2, S))
            res.append((u, np.mean([x[0] for x in a]), np.mean([x[1] for x in a]), np.mean([x[2] for x in a]), np.mean([x[1] - x[3] for x in a]), np.mean([x[4] for x in a]), max(a, key=lambda x: x[5])))
        integral = np.trapezoid([x[1] for x in res], grid) if hasattr(np, "trapezoid") else np.trapz([x[1] for x in res], grid)
        ubest = min(res, key=lambda x: x[1])
        u, EL, En1, En2, psi, EBu, best = ubest
        print(f"    rho={rho:.4f} H={H:.2f} (factor {Hfac}) r={r}: int E|L^H| du={integral:.4f} <= 4sD/H={4*s*D/H:.4f}; chosen u={u:.4f}: E|L^H|={EL:.3f} (2D/H={2*D/H:.3f}), psi={psi:.1f}, E n1={En1:.1f}, E n2={En2:.1f} (bound lam K(E|B|+E|L^H|)={lam*K*(EBu+EL):.1f}), max over grid of E|L^H|={max(x[1] for x in res):.3f}")
        S = best[6]
        L, B, B0, ok, coef = decompose(E, S, p)
        W = np.flatnonzero(ok)
        co = coef[ok]
        g = (co != 0).sum(axis=0)
        # independent check of g_u(l) and of the letters by linear algebra without l
        for l in rng.choice(len(L), size=min(checks, len(L)), replace=False) if len(L) else []:
            wo = in_span(E, E[S[S != L[l]]], p)
            assert not wo[L[l]]
            assert (ok & ~wo).sum() == g[l]
            assert np.array_equal(np.flatnonzero(ok & ~wo), W[co[:, l] != 0])
        for b in rng.choice(B, size=min(checks, len(B)), replace=False) if len(B) else []:
            assert in_span(E, E[S[S != b]], p)[b]
        heavy = g > H * K
        Lp = ~heavy
        LbLp = (co != 0) & Lp[None, :]
        length = LbLp.sum(axis=1)
        A1 = length > 0
        ok1 = A1.sum() >= rho * K * D / 2
        # smallest r' for which at most rho K D/4 words of A1 are longer than r'
        rr = 1
        while (length > rr).sum() > rho * K * D / 4:
            rr += 1
        A2 = A1 & (length <= rr)
        hist = np.bincount(length)[:12]
        besty = None
        for _ in range(60):
            Y = Lp & (rng.random(len(L)) * rr <= 1)
            cnt = (LbLp & Y[None, :]).sum(axis=1)
            A3 = A2 & (cnt == 1)
            if besty is None or A3.sum() > besty[0]:
                besty = (A3.sum(), Y, A3)
        A3n, Y, A3 = besty
        exp3 = sum((length[A2] == i).sum() * i / rr * (1 - 1 / rr) ** (i - 1) for i in range(1, rr + 1))
        assert exp3 >= A2.sum() / (math.e * rr) - 1e-9
        c = rho / (16 * math.e * rr * p)
        gensV = np.vstack([B0, E[L[~Y]]])
        dimV = rank(gensV, p)
        assert dimV == len(B0) + (~Y).sum()
        Yidx = np.flatnonzero(Y)
        rows, good = [], []
        for l in Yidx:
            sel = A3 & (co[:, l] != 0)
            if sel.sum() == 0:
                rows.append(0)
                continue
            vals = np.bincount(co[sel, l], minlength=p)
            k = int(vals[1:].argmax()) + 1
            assert vals[k] * (p - 1) >= sel.sum() and vals[k] <= g[l]
            rows.append(vals[k])
            if vals[k] >= c * K:
                good.append((l, k, vals[k]))
        m = len(good)
        assert sum(rows) * (p - 1) >= A3n
        # the x_l = k_l l are independent modulo Vbar, and the cosets contain what is claimed
        X = np.array([(k * E[L[l]]) % p for l, k, v in good])
        assert rank(np.vstack([gensV, X]), p) == dimV + m
        sizes = []
        for x, (l, k, v) in list(zip(X, good))[:10]:
            cs = in_span((E - x) % p, gensV, p).sum()
            assert cs >= v
            sizes.append(int(cs))
        print(f"      S: |S|={len(S)} |L|={len(L)} |B|={len(B)} heavy={heavy.sum()} |A1|={A1.sum()} (>= rho KD/2={rho*K*D/2:.0f}: {ok1}) length histogram {hist.tolist()} r'={rr} |A2|={A2.sum()} |A3|={A3n} (mean {exp3:.0f})")
        print(f"      V: dim={dimV}; m={m}; claimed m >= 2cD/H={2*c*D/H:.4f}; log|V|<=D; cosets (first 10) {sizes}; cK={c*K:.4f}, K={K:.1f}", flush=True)
        assert m >= 2 * c * D / H


def in_dim(E, p):
    idx = rng.permutation(len(E))
    r = 0
    red = np.zeros((0, E.shape[1]), dtype=np.int16)
    for i in range(0, len(E), 1500):
        M = np.vstack([red, E[idx[i:i + 1500]]])
        r, piv, R, _ = echelon(M, p)
        red = R[:r]
    return r


def unit(n, i):
    v = np.zeros(n, dtype=np.int16)
    v[i] = 1
    return v


def two_level(p, m, q):
    V = np.array(np.meshgrid(*[np.arange(p)] * q, indexing="ij")).reshape(q, -1).T
    out = np.zeros((m * len(V), m + q), dtype=np.int16)
    for i in range(m):
        out[i * len(V):(i + 1) * len(V), i] = 1
        out[i * len(V):(i + 1) * len(V), m:] = V
    return out


def grid(p, I, J, coeffs):
    out = np.zeros((I * J * len(coeffs), I + J), dtype=np.int16)
    t = 0
    for c in coeffs:
        for i in range(I):
            for j in range(J):
                out[t, i] = 1
                out[t, I + j] = c
                t += 1
    return out


def triple(p, I, J, L):
    out = np.zeros((I * J * L, I + J + L), dtype=np.int16)
    t = 0
    for i in range(I):
        for j in range(J):
            for l in range(L):
                out[t, i] = out[t, I + j] = out[t, I + J + l] = 1
                t += 1
    return out


if __name__ == "__main__":
    which = sys.argv[1:]
    def want(x):
        return not which or x in which
    if want("two2"):
        E = two_level(2, 400, 5)
        simulate("two levels", E, 2, 405 * math.log(2), math.log(2))
    if want("two3"):
        E = two_level(3, 250, 3)
        simulate("two levels", E, 3, 253 * math.log(3), math.log(3))
    if want("grid2"):
        E = grid(2, 1200, 12, [1])
        simulate("bipartite grid", E, 2, 1211 * math.log(2), math.log(2), nmc=30, ngrid=5, Hs=[1.0, 0.1, 0.02])
    if want("grid3"):
        E = grid(3, 900, 8, [1, 2])
        simulate("bipartite grid with coefficients", E, 3, 908 * math.log(3), math.log(3), nmc=30, ngrid=5, Hs=[1.0, 0.02])
    if want("grid5"):
        E = grid(5, 700, 5, [1, 2, 3, 4])
        simulate("bipartite grid with coefficients", E, 5, 705 * math.log(5), math.log(5), nmc=20, ngrid=5, Hs=[1.0, 0.02])
    if want("triple2"):
        E = triple(2, 900, 5, 5)
        simulate("triple sums", E, 2, 908 * math.log(2), math.log(2), nmc=20, ngrid=5, Hs=[1.0, 0.02])
    if want("mult2"):
        # every vector of a grid 4 times; W_j has order 2^300 (it contributes to D only); (3.5) with K=|E|/D: lam = |E|/(K dim Q) = D/dim Q
        E = np.repeat(grid(2, 900, 8, [1]), 4, axis=0)
        D = (907 + 300) * math.log(2)
        simulate("bipartite grid with multiplicity 4", E, 2, D, D / 907, nmc=20, ngrid=5, Hs=[1.0, 0.02])
