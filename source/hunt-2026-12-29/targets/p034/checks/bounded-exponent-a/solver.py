# Own solver for V(M) = max { int H dnu - D(nu||dx) : |nu^(chi)| <= delta, chi != 0 } on a finite abelian group.
# 1. primal log-barrier + Newton, 2. active set, 3. Newton for the dual optimality system on the active set.
# Every result carries a certificate: a feasible measure (primal value) and multipliers (dual value).
import itertools
import numpy as np


class Group:
    def __init__(self, *orders):
        self.orders = orders
        self.el = list(itertools.product(*[range(n) for n in orders]))
        self.idx = {e: i for i, e in enumerate(self.el)}
        self.n = len(self.el)
        E = np.array(self.el, dtype=float).reshape(self.n, len(orders))
        self.C = np.exp(2j * np.pi * (E / np.array(orders)) @ E.T)  # C[chi, x]
        self.neg = np.array([self.idx[tuple((-a) % m for a, m in zip(e, orders))] for e in self.el])
        self.zero = self.idx[tuple(0 for _ in orders)]
        self.reps = [i for i in range(self.n) if i != self.zero and i <= self.neg[i]]
        self.real = {i: self.neg[i] == i for i in range(self.n)}
        self.sub = np.array([[self.idx[tuple((a - b) % m for a, b, m in zip(x, y, orders))] for y in self.el]
                             for x in self.el])  # index of x - y
        self.exponent = int(np.lcm.reduce(orders))

    def add(self, i, j):
        return self.idx[tuple((a + b) % m for a, b, m in zip(self.el[i], self.el[j], self.orders))]

    def generated(self, S):
        U = {self.zero}
        frontier = [self.zero]
        gens = list(S) + [int(self.neg[s]) for s in S]
        while frontier:
            new = []
            for u in frontier:
                for g in gens:
                    v = self.add(u, g)
                    if v not in U:
                        U.add(v)
                        new.append(v)
            frontier = new
        return sorted(U)

    def quasi_independent(self, S):
        S = list(S)
        sums = {self.zero: 1}
        for s in S:
            new = {}
            for v, c in sums.items():
                for w in (v, self.add(v, s), self.add(v, int(self.neg[s]))):
                    new[w] = new.get(w, 0) + c
            sums = new
        return sums[self.zero] == 1

    def maximal_qi(self, S, rng=None):
        S = list(S)
        if rng is not None:
            rng.shuffle(S)
        Q = []
        for s in S:
            if self.quasi_independent(Q + [s]):
                Q.append(s)
        return Q


def entropy(w, n):
    v = w[w > 0]
    return float(np.sum(v * np.log(v * n)))


def solve(G, H, delta, tau_end=1e-9, tol_act=1e-5):
    n, C, reps = G.n, G.C, G.reps
    B = np.conj(C[reps])                       # nu^(chi) = B @ w
    Bre, Bim = B.real, B.imag
    w = np.full(n, 1.0 / n)
    H = np.asarray(H, float)

    def J(w, tau):
        c = B @ w
        s = delta ** 2 - np.abs(c) ** 2
        if np.any(s <= 0) or np.any(w <= 0):
            return -np.inf
        return w @ H - np.sum(w * np.log(w * n)) + tau * np.sum(np.log(s))

    tau = 1.0
    while True:
        for _ in range(60):
            c = B @ w
            s = delta ** 2 - np.abs(c) ** 2
            g = H - np.log(w * n) - 1 - tau * 2 * ((c.real / s) @ Bre + (c.imag / s) @ Bim)
            r = (c.real[:, None] * Bre + c.imag[:, None] * Bim)
            hess = np.diag(1 / w) + tau * (2 * (Bre.T / s) @ Bre + 2 * (Bim.T / s) @ Bim + 4 * (r.T / s ** 2) @ r)
            hi = np.linalg.solve(hess, np.column_stack([g, np.ones(n)]))
            step = hi[:, 0] - hi[:, 1] * (hi[:, 0].sum() / hi[:, 1].sum())
            dec = g @ step
            if dec < 1e-14:
                break
            a, J0 = 1.0, J(w, tau)
            while J(w + a * step, tau) < J0 + 0.1 * a * dec and a > 1e-14:
                a *= 0.5
            if a <= 1e-14:
                break
            w = w + a * step
            w = w / w.sum()
        if tau <= tau_end:
            break
        tau = max(tau * 0.2, tau_end)

    c = B @ w
    s = delta ** 2 - np.abs(c) ** 2
    mult = 2 * tau * np.abs(c) / s             # multiplier of |nu^(chi)| <= delta
    best = None
    for tol in (tol_act, 1e-3, 1e-7, 1e-2, 1e-8, 3e-2, 1e-1):
        act = [k for k in range(len(reps)) if mult[k] > tol]
        try:
            r = _polish(G, H, delta, B, act, {k: mult[k] * np.conj(c[k]) / abs(c[k]) for k in act})
        except (np.linalg.LinAlgError, FloatingPointError, ZeroDivisionError):
            continue
        if not np.isfinite(r['dual']):
            continue
        r['viol'] = max(0.0, r['maxcoef'] - delta)
        r['err'] = max(abs(r['dual'] - r['V']), r['viol'])
        if best is None or r['err'] < best['err']:
            best = r
        if best['err'] < 1e-11:
            break
    if best is None or best['err'] > 1e-10:
        best = _refine(G, H, delta, B, mult, c, best)
    if best is None or best['err'] > 1e-9:
        raise RuntimeError('no certificate: %s' % (best and best['err']))
    return best


def _refine(G, H, delta, B, mult, c, best):
    """active-set iteration for nearly degenerate multipliers: add violated constraints, drop the smallest multiplier"""
    reps = G.reps
    for tol in (1e-4, 1e-5, 1e-6, 1e-3):
        act = {k: mult[k] * np.conj(c[k]) / abs(c[k]) for k in range(len(reps)) if mult[k] > tol}
        seen = set()
        for _ in range(80):
            key = frozenset(act)
            if key in seen:
                break
            seen.add(key)
            try:
                r = _polish(G, H, delta, B, list(act), dict(act))
            except (np.linalg.LinAlgError, FloatingPointError, ZeroDivisionError):
                r = None
            ok = r is not None and np.isfinite(r['dual'])
            if ok:
                r['viol'] = max(0.0, r['maxcoef'] - delta)
                r['err'] = max(abs(r['dual'] - r['V']), r['viol'])
                if best is None or r['err'] < best['err']:
                    best = r
                if best['err'] < 1e-11:
                    return best
            # a consistent solution with violated constraints: add the worst one; otherwise drop the smallest multiplier
            if ok and max((abs(abs(r['coef'][k]) - delta) for k in act), default=0.0) < 1e-9:
                k = max((k for k in range(len(reps)) if k not in act), key=lambda k: abs(r['coef'][k]), default=None)
                if k is None or abs(r['coef'][k]) <= delta:
                    break
                act = {j: r['lam'][reps[j]] for j in act}
                act[k] = 1e-3 * np.conj(r['coef'][k]) / abs(r['coef'][k])
            elif act:
                act.pop(min(act, key=lambda j: abs(act[j])))
            else:
                break
    return best


def _polish(G, H, delta, B, act, lam):
    """Newton for: nu ~ exp(H - Re sum lam_k conj(chi_k)), nu^(chi_k) = delta conj(lam_k)/|lam_k| (k active)"""
    n, reps = G.n, G.reps
    act = list(act)
    for _ in range(60):
        if not act:
            break
        e = H - np.real(sum(lam[k] * B[k] for k in act))
        e -= e.max()
        w = np.exp(e) / np.exp(e).sum()
        rows, res = [], []
        for k in act:
            c_k = B[k] @ w
            u = np.conj(lam[k]) / abs(lam[k])
            rows.append(B[k].real)
            if G.real[reps[k]]:
                res.append(c_k.real - delta * np.sign(lam[k].real))
            else:
                res.append(c_k.real - delta * u.real)
                rows.append(-B[k].imag)
                res.append(-c_k.imag + delta * u.imag)
        R = np.array(rows)
        cov = (R * w) @ R.T - np.outer(R @ w, R @ w)
        P = np.zeros_like(cov)
        p = 0
        for k in act:
            if G.real[reps[k]]:
                p += 1
                continue
            a, b = lam[k].real, lam[k].imag
            P[p:p + 2, p:p + 2] = delta / abs(lam[k]) ** 3 * np.array([[b * b, -a * b], [-a * b, a * a]])
            p += 2
        dl = np.linalg.solve(cov + P, np.array(res))
        p = 0
        for k in act:
            if G.real[reps[k]]:
                lam[k] = complex(lam[k].real + dl[p], 0.0)
                p += 1
            else:
                lam[k] = lam[k] + complex(dl[p], dl[p + 1])
                p += 2
        if np.max(np.abs(dl)) < 1e-14 * (1 + max(abs(v) for v in lam.values())):
            break
    e = H - np.real(sum(lam[k] * B[k] for k in act)) if act else H
    m = e.max()
    w = np.exp(e - m) / np.exp(e - m).sum()
    dual = m + np.log(np.mean(np.exp(e - m))) + delta * sum(abs(v) for v in lam.values())
    c = B @ w
    active = sorted(set([reps[k] for k in act] + [int(G.neg[reps[k]]) for k in act]))
    return dict(w=w, V=w @ H - entropy(w, n), dual=dual, maxcoef=float(np.max(np.abs(c))), active=active,
                actreps=[reps[k] for k in act], lam={reps[k]: lam[k] for k in act}, coef=c,
                gap_inactive=min([delta - abs(c[k]) for k in range(len(reps)) if k not in act], default=delta))


def cond_exp(G, w, U, f):
    """conditional expectation of f (array over G, possibly complex) for the cosets of U^perp"""
    key = np.round(np.angle(G.C[U] + 1e-13j) / (2 * np.pi) * 1e6).astype(int) % 1000000
    lab = {}
    out = np.zeros(G.n, dtype=complex)
    for x in range(G.n):
        lab.setdefault(tuple(key[:, x]), []).append(x)
    for xs in lab.values():
        m = w[xs].sum()
        if m > 0:
            out[xs] = (w[xs] @ f[xs]) / m
    return out, list(lab.values())
