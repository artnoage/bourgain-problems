"""Numerical attempt to break Theorem C (evidence only, floating point, NOT part of any proof).
Schottky groups on S^d (Lorentz model).  ||B_T|| on L^2(mu), kernel |x-y|^{iT} between cylinders with different first letter.
Theorem C predicts a power decay whose exponent depends only on d and alpha_m, m=floor((d-1)/2) (m=1 for d=3,4)."""
import numpy as np, sys, time
rng = np.random.default_rng(402)

def lox(a, b, l, rot=None):
    a = np.asarray(a, float) / np.linalg.norm(a)
    b = np.asarray(b, float) / np.linalg.norm(b)
    D = len(a)
    eta = np.diag([-1.] + [1.] * D)
    Xa, Xb = np.r_[1, a], np.r_[1, b]
    c = Xa @ eta @ Xb
    Pa, Pb = np.outer(Xa, Xb @ eta) / c, np.outer(Xb, Xa @ eta) / c
    PW = np.eye(D + 1) - Pa - Pb
    G = PW if rot is None else rotW(PW, eta, rot)
    return np.exp(l) * Pb + np.exp(-l) * Pa + G

def rotW(PW, eta, gen):
    """exp of the eta-skew part of gen restricted to W"""
    from scipy.linalg import expm
    K = PW @ gen @ PW                       # maps W to W
    Kad = eta @ K.T @ eta                   # eta-adjoint
    return expm((K - Kad) / 2) @ PW

def skew(D, pairs):
    K = np.zeros((D + 1, D + 1))
    for (i, j, t) in pairs:
        K[i, j] += 2 * t
    return K

class Group:
    def __init__(s, gens, L0=3):
        s.g = []
        for g in gens:
            s.g += [g, np.linalg.inv(g)]
        s.n = len(s.g)
        s.D = s.g[0].shape[0] - 1
        s.G = np.array(s.g)
        s.fix = []
        for g in s.g:
            v = np.ones(s.D + 1) + 0.01 * np.arange(s.D + 1)
            for _ in range(400):
                v = g @ v
                v /= v[0]
            s.fix.append(v)
        s.fix = np.array(s.fix)
        s.base(L0)

    def inv(s, i):
        return i ^ 1

    def base(s, L0):
        words = [(i,) for i in range(s.n)]
        for _ in range(L0 - 1):
            words = [w + (j,) for w in words for j in range(s.n) if j != s.inv(w[-1])]
        idx = {w: k for k, w in enumerate(words)}
        X = []
        for w in words:
            v = s.fix[w[-1]]
            for i in reversed(w[:-1]):
                v = s.g[i] @ v
                v = v / v[0]
            X.append(v)
        X = np.array(X)
        rows, cols, der = [], [], []
        for w, k in idx.items():
            for j in range(s.n):
                if j != s.inv(w[-1]):
                    k2 = idx[w[1:] + (j,)]
                    rows.append(k); cols.append(k2)
                    der.append(1 / (s.g[w[0]] @ X[k2])[0])
        rows, cols, der = map(np.array, (rows, cols, der))
        def ev(dl):
            m = np.ones(len(words)) / len(words)
            lam = 1
            for _ in range(80):
                m2 = np.bincount(rows, weights=der ** dl * m[cols], minlength=len(words))
                lam = m2.sum()
                m = m2 / lam
            return lam, m
        lo, hi = 0.01, float(s.D - 1)
        for _ in range(50):
            mid = (lo + hi) / 2
            if ev(mid)[0] > 1:
                lo = mid
            else:
                hi = mid
        s.delta = (lo + hi) / 2
        s.m = ev(s.delta)[1]
        s.X = X
        s.first = np.array([w[0] for w in words])
        s.diam = np.array([max(1e-9, np.sqrt(np.maximum(0, -2 * (-1 + X[s.first == i][:, 1:] @ X[s.first == i][:, 1:].T))).max())
                           if (s.first == i).sum() > 1 else 0.1 for i in range(s.n)])

    def partition(s, eps, nmax=9000):
        out_x, out_m, out_w = [], [], []
        mats = np.array([np.eye(s.D + 1)] * s.n)
        last = np.arange(s.n)
        firsts = np.arange(s.n)
        tot = 0
        while len(last):
            pts = np.einsum('nij,nj->ni', mats, s.fix[last])
            size = s.diam[last] / pts[:, 0]
            stop = size <= eps
            if stop.any():
                for i in range(s.n):
                    sel = np.where(stop & (last == i))[0]
                    if len(sel):
                        q = s.first == i
                        y0 = mats[sel][:, 0, :] @ s.X[q].T
                        out_m.append((y0 ** (-s.delta)) @ s.m[q])
                        p = pts[sel]
                        out_x.append(p[:, 1:] / p[:, :1])
                        out_w.append(firsts[sel])
                        tot += len(sel)
            go = ~stop
            if tot + go.sum() > nmax:
                return None
            nm, nl, nf = [], [], []
            for i in range(s.n):
                sel = np.where(go & (last == i))[0]
                if len(sel):
                    M = mats[sel] @ s.g[i]
                    for j in range(s.n):
                        if j != s.inv(i):
                            nm.append(M); nl.append(np.full(len(sel), j)); nf.append(firsts[sel])
            if not nl:
                break
            mats, last, firsts = np.concatenate(nm), np.concatenate(nl), np.concatenate(nf)
        return np.concatenate(out_x), np.concatenate(out_m), np.concatenate(out_w)

def norm(x, m, w, T, y=None, my=None, wy=None, it=60):
    if y is None:
        y, my, wy = x, m, w
    ip = np.minimum(x @ y.T, 1 - 1e-15)
    mask = (w[:, None] != wy[None, :])
    K = np.exp(0.5j * T * np.log(2 - 2 * ip)) * mask * np.sqrt(m)[:, None] * np.sqrt(my)[None, :]
    K = K.astype(np.complex64)
    v = rng.normal(size=K.shape[1]) + 1j * rng.normal(size=K.shape[1])
    v = (v / np.linalg.norm(v)).astype(np.complex64)
    s = 0
    for _ in range(it):
        u = K @ v
        v2 = K.conj().T @ u
        s2 = np.linalg.norm(v2)
        v = v2 / s2
        if abs(np.sqrt(s2) - s) < 1e-5 * s:
            break
        s = np.sqrt(s2)
    return float(np.sqrt(s2))

def heavy(x, m, dist, eps):
    return m[dist(x) <= eps].sum()

def run(name, G, Ts, reps=4, sph=None, res=0.15):
    print(f"\n== {name}: delta={G.delta:.4f}, total mass {G.m.sum():.3f}", flush=True)
    rows = []
    for T in Ts:
        part = G.partition(res / T)
        if part is None:
            print(f"  T={T:.0e}: too many cylinders, stopped"); break
        x, m, w = part
        m = m / m.sum()
        if len(rows) == 0:
            n0 = norm(x, m, w, 0.0)
        vals = [norm(x, m, w, T * f) for f in np.linspace(0.6, 1.0, reps)]
        extra = ""
        if sph:
            a, b = (heavy(x, m, s, 1 / T) for s in sph)
            extra = f"  mu(S1^(1/T))={a:.3f} mu(S2^(1/T))={b:.3f} sqrt(prod)={np.sqrt(a*b):.4f}"
        rows.append((T, max(vals)))
        print(f"  T={T:8.1e} N={len(m):5d} max||B_T||={max(vals):.4f} (||B_0||={n0:.3f}){extra}", flush=True)
    if len(rows) > 2:
        lt = np.log([r[0] for r in rows]); lv = np.log([r[1] for r in rows])
        print(f"  slope of log||B_T|| (all / last half): {np.polyfit(lt, lv, 1)[0]:.3f} / {np.polyfit(lt[len(lt)//2:], lv[len(lv)//2:], 1)[0]:.3f};  -delta/2={-G.delta/2:.3f}")
    return rows

if __name__ == "__main__":
    Ts = [10 ** (1.5 + 0.5 * k) for k in range(9)]
    l = 4.0
    e = np.eye(6)
    # ---- d=3: S^3 in R^4
    c, s = np.cos, np.sin
    def circ(i, j, t, D):
        v = np.zeros(D); v[i], v[j] = c(t), s(t); return v
    D = 4
    r1 = skew(D, [(3, 4, .7)]); r2 = skew(D, [(3, 4, 1.1)]); r3 = skew(D, [(1, 2, .8)]); r4 = skew(D, [(1, 2, -1.3)])
    linked = [lox(circ(0, 1, 0, D), circ(0, 1, 2.9, D), l, r1), lox(circ(0, 1, 1.5, D), circ(0, 1, 4.6, D), l, r2),
              lox(circ(2, 3, 0, D), circ(2, 3, 2.9, D), l, r3), lox(circ(2, 3, 1.5, D), circ(2, 3, 4.6, D), l, r4)]
    dK1 = lambda x: np.sqrt(x[:, 2] ** 2 + x[:, 3] ** 2)
    dK2 = lambda x: np.sqrt(x[:, 0] ** 2 + x[:, 1] ** 2)
    run("d=3, two linked circles at constant distance (alpha_1 small: excluded class)", Group(linked), Ts, sph=(dK1, dK2))
    def pert(v, h):
        return np.asarray(v) + h
    H = [np.array(z) for z in [(0, 0, .5, .1), (0, 0, -.4, .3), (0, 0, .2, -.6), (0, 0, -.3, -.4), (.5, -.2, 0, 0), (-.3, .5, 0, 0), (.4, .4, 0, 0), (-.6, -.1, 0, 0)]]
    gen3 = [lox(pert(circ(0, 1, 0, D), H[0]), pert(circ(0, 1, 2.9, D), H[1]), l, r1 + r3), lox(pert(circ(0, 1, 1.5, D), H[2]), pert(circ(0, 1, 4.6, D), H[3]), l, r2),
            lox(pert(circ(2, 3, 0, D), H[4]), pert(circ(2, 3, 2.9, D), H[5]), l, r3 + r2), lox(pert(circ(2, 3, 1.5, D), H[6]), pert(circ(2, 3, 4.6, D), H[7]), l, r4)]
    run("d=3, same lengths, generic position (alpha_1 not small)", Group(gen3), Ts)
    # ---- d=4: S^4 in R^5; Sigma_1={x3=x4=0}, Sigma_2={x1=x2=0} (0-based: coords 0,1,4 and 2,3,4), orthogonal 2-spheres
    D = 5
    def P1(t, h):
        v = np.zeros(D); v[0], v[1], v[4] = np.sqrt(1 - h * h) * c(t), np.sqrt(1 - h * h) * s(t), h; return v
    def P2(t, h):
        v = np.zeros(D); v[2], v[3], v[4] = np.sqrt(1 - h * h) * c(t), np.sqrt(1 - h * h) * s(t), h; return v
    q1 = skew(D, [(3, 4, .7), (1, 5, .5)]); q2 = skew(D, [(3, 4, 1.1), (2, 5, -.8)])
    q3 = skew(D, [(1, 2, .8), (3, 5, .6)]); q4 = skew(D, [(1, 2, -1.3), (4, 5, .9)])
    dS1 = lambda x: np.sqrt(x[:, 2] ** 2 + x[:, 3] ** 2)
    dS2 = lambda x: np.sqrt(x[:, 0] ** 2 + x[:, 1] ** 2)
    orth = [lox(P1(0, .5), P1(2.9, -.3), l, q1), lox(P1(1.5, -.5), P1(4.6, .35), l, q2),
            lox(P2(0, -.45), P2(2.9, .4), l, q3), lox(P2(1.5, .3), P2(4.6, -.55), l, q4)]
    run("d=4, orthogonal 2-spheres, generic inside them (alpha_2 small, alpha_1 not small: covered by Theorem C)", Group(orth), Ts, sph=(dS1, dS2))
    p1 = skew(D, [(3, 4, .7)]); p2 = skew(D, [(3, 4, 1.1)])
    degen = [lox(P1(0, 0), P1(2.9, 0), l, p1), lox(P1(1.5, 0), P1(4.6, 0), l, p2),
             lox(P2(0, -.45), P2(2.9, .4), l, q3), lox(P2(1.5, .3), P2(4.6, -.55), l, q4)]
    dC1 = lambda x: np.sqrt(x[:, 2] ** 2 + x[:, 3] ** 2 + x[:, 4] ** 2)
    run("d=4, circle {h=0} in Sigma_1 and generic set in Sigma_2 (distance constant; alpha_1 small: excluded class)", Group(degen), Ts, sph=(dC1, dS2))
