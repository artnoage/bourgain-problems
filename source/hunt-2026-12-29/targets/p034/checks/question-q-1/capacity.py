#!/usr/bin/env python3
"""Step 4 with the true suprema I_m(beta) (capacity of the channel x -> x+V, x in mT_0).  Own program of the first auditor.

Finite groups; floating point.  Blahut-Arimoto gives a lower bound (I of the current law) and an upper bound
(max_x D(Q(.-x)||R) for the current output law R) for the capacity.  Tested ("up" of the left side against "lo" of the right side):
 (R1)   I_m(b)  <= I_{m/2}(4b) + n(4b) + 2 log2 b m
 (R1')  I_m(b)  <= I_{m/2}(b') + (4b/b') n(b') + 2 log2 b m         for b' = 1.5 b   (my variant; then (R2) is not needed)
 (R1*)  the same with b * max_x E E(w) (the actual means) in place of 2 log2 b m
 (R2)   I_m(b1) <= I_m(b2) + L(b2) - L(b1) + n(b2)
 (B.9), and the pointwise form D(Q_2(.-x)||R_0) <= log|T_0| + sum (8/3) n(b_{k+1}) + 2 log2 sum b_k m_k with the recursive law R_0.
"""
import itertools, math, random
import numpy as np

class Group:
    def __init__(self, mod):
        self.mod = mod; self.el = list(itertools.product(*[range(n) for n in mod])); self.ix = {e: i for i, e in enumerate(self.el)}
        n = len(self.el); A = np.array(self.el); M = np.array(mod)
        w = np.array([int(np.prod(mod[i + 1:])) for i in range(len(mod))])
        self.n = n; self.w = w
        self.sub = (((A[:, None, :] - A[None, :, :]) % M) * w).sum(2)      # sub[i,j] = index of el i - el j
        self.add = (((A[:, None, :] + A[None, :, :]) % M) * w).sum(2)
        self.neg = self.sub[0]
        self.dbl = self.add[np.arange(n), np.arange(n)]

def theta_conv(G, f, t):
    g = np.zeros(G.n); cur = 0; g += f
    p = f.copy(); q = f.copy()
    for k in range(1, 9):
        p = p[G.sub[:, t]]; q = q[G.add[:, t]]
        g += 2.0 ** (-k * k) * (p + q)
    return g

def greedy(G, T, rng):
    f = np.zeros(G.n); f[0] = 1; Y = []
    while True:
        c = [t for t in T if f[t] / f[0] < 0.5 - 1e-12]
        if not c: return f / f[0], Y
        t = rng.choice(c); Y.append(t); f = theta_conv(G, f, t)

def capacity(G, Q, X, it=4000, tol=1e-7):
    P = Q[G.sub[:, X]].T                   # rows x: law of x+V
    LP = np.where(P > 0, np.log(np.maximum(P, 1e-300)), 0.0)
    h = (P * LP).sum(1)
    r = np.full(len(X), 1 / len(X))
    for _ in range(it):
        R = r @ P
        D = h - P @ np.log(np.maximum(R, 1e-300))
        lo = float(r @ D); up = float(D.max())
        if up - lo < tol: break
        r = r * np.exp(D - up); r /= r.sum()
    return lo, up

rng = random.Random(11)
mins = dict(R1=9e9, R1p=9e9, R1s=9e9, R2=9e9, B9=9e9, final=9e9)
count = 0; full = 0
groups = [((16,), None), ((64,), None), ((128,), None), ((2,) * 5, None), ((2,) * 7, None), ((3, 9), None), ((2, 4, 8), None), ((4, 4, 4), None), ((5, 5), None), ((101,), None), ((11, 11), "cube"), ((5, 5, 5), "cube")]
for mod, kind in groups:
    G = Group(mod)
    for rep in range(3):
        if kind == "cube":
            T = sorted({G.ix[tuple(c % n for c, n in zip(v, mod))] for v in itertools.product((-1, 0, 1), repeat=len(mod))} - {0})
        else:
            T = rng.sample(range(1, G.n), min(G.n - 1, rng.choice((2, 4, 6, 9))))
        rho, Y = greedy(G, T, rng)
        E = np.where(rho > 0, -np.log(np.maximum(rho, 1e-300)), np.inf)
        G1 = np.where(rho > 0)[0]
        T0 = sorted(set(T) | {int(G.neg[t]) for t in T} | {0})
        Z = lambda b: (rho ** b).sum(); L = lambda b: math.log(Z(b))
        Qf = lambda b: rho ** b / Z(b)
        n = lambda b: b * float((Qf(b)[G1] * E[G1]).sum())
        a = L(1)
        # sumsets with a representation
        rep_ = {1: {t: (t,) for t in T0}}
        for m in (2, 4, 8):
            d = {}
            for x, r1 in rep_[m // 2].items():
                for y, r2 in rep_[m // 2].items():
                    d.setdefault(int(G.add[x, y]), r1 + r2)
            rep_[m] = d
        cap = {}
        def C(m, b):
            if (m, b) not in cap: cap[(m, b)] = capacity(G, Qf(b), sorted(rep_[m]))
            return cap[(m, b)]
        for b in (2.0, 3.0, 4.5, 6.75):
            mins["B9"] = min(mins["B9"], 2 * (L(b / 2) - L(b)) - n(b))
            for m in (2, 4, 8):
                # mean of E(w) for the fixed representation, exact over the coins
                mx = 0.0
                for x, r in rep_[m].items():
                    law = {0: 1.0}
                    for j in range(m // 2):
                        dlt = int(G.sub[r[2 * j + 1], r[2 * j]]); ndl = int(G.neg[dlt]); nl = {}
                        for u, p in law.items():
                            for s in (dlt, ndl):
                                v = int(G.add[u, s]); nl[v] = nl.get(v, 0) + p / 2
                        law = nl
                    mx = max(mx, sum(p * E[u] for u, p in law.items()))
                assert mx <= 2 * math.log(2) * m + 1e-9
                up = C(m, b)[1]
                mins["R1"] = min(mins["R1"], C(m // 2, 4 * b)[0] + n(4 * b) + 2 * math.log(2) * b * m - up)
                bp = 1.5 * b
                mins["R1p"] = min(mins["R1p"], C(m // 2, bp)[0] + 4 * b / bp * n(bp) + 2 * math.log(2) * b * m - up)
                mins["R1s"] = min(mins["R1s"], C(m // 2, bp)[0] + 4 * b / bp * n(bp) + b * mx - up, C(m // 2, 4 * b)[0] + n(4 * b) + b * mx - up)
                b1 = 4 * b; b2 = 1.5 * b
                diff = C(m, b2)[0] + L(b2) - L(b1) + n(b2) - C(m, b1)[1]
                mins["R2"] = min(mins["R2"], diff)
                if len(rep_[m]) == len(G1):   # x uniform on the whole group Gamma_1: the difference in (R2) is exactly n(b1)
                    full += 1; assert abs(diff - n(b1)) < 1e-6, (diff, n(b1))
                count += 1
        # pointwise form with the recursive law
        K = 3; M = 2 ** K
        bk = [2 * 1.5 ** k for k in range(K + 1)]
        R = np.mean([Qf(bk[K])[G.sub[:, t]] for t in T0], axis=0)
        for k in range(K - 1, -1, -1):
            Qb = Qf(bk[k]); R = sum(R[y] * Qb[G.sub[:, G.dbl[y]]] for y in range(G.n) if R[y] > 0)
        Q2 = Qf(2.0); X = sorted(rep_[M])
        def rel(x):                           # D(Q_2(.-x)||R), with 0 log 0 = 0 ; underflow of rho is excluded below
            P = Q2[G.sub[:, x]]; s = P > 0
            assert (R[s] > 0).all()
            return float((P[s] * np.log(P[s] / R[s])).sum())
        D = max(rel(x) for x in X)
        assert math.isfinite(D) and abs(R.sum() - 1) < 1e-9
        bound = math.log(len(T0)) + sum(8 / 3 * n(bk[k + 1]) + 2 * math.log(2) * bk[k] * M / 2 ** k for k in range(K))
        mins["final"] = min(mins["final"], bound - D)
        assert math.log(len(X)) <= D + L(2) + n(2) + 1e-9
        assert len(T0) <= 2 * math.exp(a) + 1e-9
    print("group", mod, "done; smallest differences so far:", {k: float('%.3g' % v) for k, v in mins.items()}, flush=True)
print("cases with mT_0 = Gamma_1, where the difference in (R2) is n(b1) up to 1e-6:", full)
print("cases:", count, " smallest (right side - left side):", {k: float('%.3g' % v) for k, v in mins.items()})
