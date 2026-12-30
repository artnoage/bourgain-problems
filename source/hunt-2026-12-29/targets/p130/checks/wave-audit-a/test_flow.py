"""
Lemma 4.4 and Lemma 4.5: flows as power series in t, truncated at t^qmax, exact coefficients.
Partial sums over the powers of t must obey the majorants.
Also: identity {x, G o phi^t} = ({x,G}+{u^-_x,G}) o phi^t, tangency, {N,F} = -Y.
"""
import test_algebra as T
from test_algebra import *


def flow_series(X, N, vs, qmax):
    """u = sum_{q>=1} t^q u[q], d/dt u = X o (id+u).  returns list u[1..qmax] of families"""
    keys = list(X.keys())
    u = {q: {x: {} for x in keys} for q in range(1, qmax + 1)}
    for q in range(0, qmax):
        # coefficient of t^q of X o (id + u)
        for x in keys:
            c = compose_coeff(X[x], u, N, vs, q)
            u[q + 1][x] = scal(c, Fr(1, q + 1))
    return u


def tmul(A, B, vs, qmax):
    """multiply lists of series (index = power of t)"""
    C = [dict() for _ in range(qmax + 1)]
    for i, a in enumerate(A):
        if not a:
            continue
        for j, b in enumerate(B):
            if i + j > qmax or not b:
                continue
            C[i + j] = add(C[i + j], mul(a, b, vs))
    return C


def compose_t(F, u, N, vs, qmax):
    """F o (id + sum t^q u[q]) as list in t"""
    out = [dict() for _ in range(qmax + 1)]
    cache = {}
    for (l, m), a in F.items():
        P = [{((0,) * N, (0,) * N): a}] + [dict() for _ in range(qmax)]
        for x in factors(l, m):
            t, k = x
            base = zk(N, k) if t == "z" else zbk(N, k) if t == "zb" else yk(N, k)
            B = [base] + [u[q][x] if q in u else {} for q in range(1, qmax + 1)]
            P = tmul(P, B, vs, qmax)
        for q in range(qmax + 1):
            out[q] = add(out[q], P[q])
    return out


def compose_coeff(F, u, N, vs, q):
    uu = {p: u[p] for p in u if p <= q}
    return compose_t(F, uu, N, vs, q)[q]


def Vdelta(f, s, delta, S, nmax):
    zero = S.cls((0,) * S.N)
    out = {}
    pw = {zero: mp.mpf(1)}
    for n in range(1, nmax + 1):
        pw = conv(pw, f)
        c = mp.binomial(2 * n - 2, n - 1) / n / (mp.mpf(s) * delta) ** (n - 1)
        for k, v in pw.items():
            out[k] = out.get(k, 0) + c * v
    return out


def run(trials, qmax, seed):
    T.rng.seed(seed)
    rng = T.rng
    w4 = w5 = 0
    n5 = 0
    for tr in range(trials):
        N = rng.choice([1, 2])
        s = rng.choice([0.001, 0.05, 0.3, 0.7])
        S = Setup(N, s, rng)
        delta = rng.choice([0.05, 0.1])
        sig = 0.5
        F = randseries(N, rng, rng.randint(1, 2), 2, 1, 1, real=True)
        if not F:
            continue
        # scale F so that ||[[F]]_{sig+4delta}|| <= s delta^2/8 ( g = 1 )
        h = S.hamnorm(F, sig + 4 * delta)
        tot = sum(h.values())
        fac = (mp.mpf(s) * delta ** 2 / 8 / tot) ** (1 / mp.mpf(s)) if tot > 0 else mp.mpf(1)
        e = int(mp.floor(mp.log(fac, 2)))
        F = scal(F, Fr(2) ** e if e >= 0 else Fr(1, 2 ** (-e)))
        f = S.hamnorm(F, sig + 4 * delta)
        assert sum(f.values()) <= mp.mpf(s) * delta ** 2 / 8 * (1 + 1e-12)
        X = XF(F, S.I, S.vs)
        # tangency: vs * X_y = zb X_z + z X_zb
        for k in range(N):
            lhs = scal(X[("y", k)], S.vs)
            rhs = add(mul(zbk(N, k), X[("z", k)], S.vs), mul(zk(N, k), X[("zb", k)], S.vs))
            assert not add(lhs, rhs, -1), "tangency"
        u = flow_series(X, N, S.vs, qmax)
        # Lemma 4.4 with sigma + 2 delta: [X]_{sig+3delta} <= 2/delta f
        ff = {c: 2 / mp.mpf(delta) * v for c, v in f.items()}
        ub = {}
        for q in range(1, qmax + 1):
            for c, v in S.famnorm(u[q], sig + 2 * delta).items():
                ub[c] = ub.get(c, 0) + v
        V = Vdelta(ff, s, delta, S, 7)
        ok, r = leq(ub, V)
        assert ok, ("4.4", r)
        w4 = max(w4, r)
        # Lemma 4.5
        G = randseries(N, rng, rng.randint(1, 2), 2, 1)
        if not G:
            continue
        Gt = compose_t(G, u, N, S.vs, qmax)
        # check: d/dt (G o phi^t) = {G,F} o phi^t as power series (consistency of the flow)
        GF = pb(G, F, S.I, S.vs)
        GFt = compose_t(GF, u, N, S.vs, qmax - 1)
        for q in range(1, qmax + 1):
            assert not add(scal(Gt[q], Fr(q)), GFt[q - 1], -1), "Lie series"
        lhs = {}
        for q in range(1, qmax + 1):
            for c, v in S.hamnorm(Gt[q], sig).items():
                lhs[c] = lhs.get(c, 0) + v
        gn = S.hamnorm(G, sig + 4 * delta)
        P = {}
        pw = V
        for q in range(1, 7):
            for c, v in pw.items():
                P[c] = P.get(c, 0) + 16 / mp.mpf(delta) * v / (mp.mpf(s) * delta) ** q
            pw = conv(pw, V)
        ok, r = leq(lhs, conv(P, gn))
        assert ok, ("4.5", r)
        w5 = max(w5, r)
        n5 += 1
        # identity for {x, G o phi^t}
        um = {q: {x: scal(u[q][x], Fr((-1) ** q)) for x in u[q]} for q in u}
        XG = XF(G, S.I, S.vs)
        for x in list(XG.keys()):
            # left side
            L = [XF(Gt[q], S.I, S.vs)[x] if Gt[q] else {} for q in range(qmax + 1)]
            # right side: (X_G,x + sum_q t^q (u^-[q] |> X_G)_x) o phi^t
            R = compose_t(XG[x], u, N, S.vs, qmax) if XG[x] else [dict() for _ in range(qmax + 1)]
            for q in range(1, qmax + 1):
                A = trir(um[q][x], XG, S.vs) if um[q][x] else {}
                if A:
                    B = compose_t(A, u, N, S.vs, qmax - q)
                    for p in range(qmax - q + 1):
                        R[p + q] = add(R[p + q], B[p])
            for q in range(qmax + 1):
                assert not add(L[q], R[q], -1), ("identity", x, q)
    print("Lemma 4.4, 4.5 and identities ok; worst ratios", mp.nstr(w4, 5), mp.nstr(w5, 5), "cases", n5, flush=True)


if __name__ == "__main__":
    import sys, time
    t = time.time()
    run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
    print(time.time() - t)
