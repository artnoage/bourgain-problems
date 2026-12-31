#!/usr/bin/env python3
"""Attempts to break Proposition 4 (2.8) and Lemmas 2, 3 of NOTE-FIRST-PART-IN-ALL-GROUPS.md in structured examples.

Own program of the second auditor; it does not use the author's programs.

Theta(S') is computed in two ways which are independent of each other:
  lower bound: J of the limit space which is built from a chain of subsets of G and weights inside the pieces
      (chain: level sets of the lexicographically optimal base for the weight nu, found by the Fujishige-Wolfe algorithm;
      weights inside a piece: Newton's method for the convex function log det(sum e^{l_x} s_x s_x^*) - sum tau_x l_x);
  upper bound: a certificate.  Let {} = X_0 < X_1 < ... < X_k = G, r(X) = dim span(S')|_X,
      rho_i = (r(X_i)-r(X_{i-1})) / nu(X_i \\ X_{i-1}).  If rho_1 <= rho_2 <= ..., then
      Theta(S') <= sum_i nu(X_i \\ X_{i-1}) log rho_i        (proof in Section 8 of the report).
The limit spaces W' and W of Lemma 2 are built exactly from the chain (direct sum over the pieces of the functions
which vanish on X_{i-1}), so no weight is truncated.  Then (2.5), (2.6), the entropy bound in (2.7) and (2.8) are
tested, (2.8) in the stronger form with 2*int min(r,1) dnu, and the functions a are found by an ascent
(adversarial, not only random).  Floating point; no proof.
"""
import numpy as np, itertools, math, sys
rng = np.random.default_rng(20261231)
TOL = 1e-9

def group(ms):
    return np.array(list(itertools.product(*[range(m) for m in ms])), dtype=int)

def chars(ms, pts, S):
    ph = np.zeros((len(pts), len(S)))
    for j, m in enumerate(ms):
        ph += np.outer(pts[:, j], [s[j] for s in S]) / m
    return np.exp(2j * np.pi * ph)

def add(S, T, ms):
    return sorted({tuple((a + b) % m for a, b, m in zip(s, t, ms)) for s in S for t in T})

def rank(M):
    if M.size == 0: return 0
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > TOL * max(1, s[0])).sum())

def null_on(C, idx):
    """basis (columns) of the coefficient vectors c with (C c)|_idx = 0"""
    if len(idx) == 0: return np.eye(C.shape[1], dtype=complex)
    U, s, Vh = np.linalg.svd(C[idx], full_matrices=True)
    r = int((s > TOL * max(1, s[0])).sum())
    return Vh[r:].conj().T

def onb(V):
    U, s, _ = np.linalg.svd(V, full_matrices=False)
    r = int((s > TOL * s[0]).sum()) if s.size else 0
    return U[:, :r]

def prefix_ranks(M):
    """ranks of the first m rows of M, m = 1..n (Gram-Schmidt with a second pass)"""
    B = np.zeros((0, M.shape[1]), complex); out = []; sc = np.linalg.norm(M, axis=1).max()
    for row in M:
        v = row - (row @ B.conj().T) @ B; v = v - (v @ B.conj().T) @ B
        if np.linalg.norm(v) > 1e-7 * sc: B = np.vstack([B, v / np.linalg.norm(v)])
        out.append(len(B))
    return np.array(out)

def greedy(M, order):
    """vertex of the base polytope for this order (Edmonds)"""
    pr = prefix_ranks(M[order]); t = np.zeros(len(order)); t[order] = np.diff(np.concatenate([[0], pr])); return t

def lexbase(M, nu, maxit=3000):
    """Fujishige-Wolfe: the base tau with minimal sum tau^2/nu, i.e. the lexicographically optimal base for the weight nu"""
    sc = 1 / np.sqrt(nu); P = [greedy(M, np.arange(len(nu))) * sc]; lam = np.array([1.0]); x = P[0].copy()
    for _ in range(maxit):
        q = greedy(M, np.argsort(x * sc, kind='stable')) * sc
        if x @ x - x @ q <= 1e-13 * max(1.0, x @ x): break
        if any(np.abs(q - p).max() < 1e-12 for p in P): break
        P.append(q); lam = np.append(lam, 0.0)
        while True:
            Q = np.array(P); m = len(P)
            be = np.linalg.lstsq((Q[1:] - Q[0]).T, -Q[0], rcond=1e-14)[0] if m > 1 else np.zeros(0)
            al = np.concatenate([[1 - be.sum()], be])
            if al.min() > 1e-12: lam = al; break
            neg = al <= 1e-12; d = lam - al
            th = min(1.0, float(np.min(lam[neg] / np.where(d[neg] > 0, d[neg], np.inf)))) if np.any(d[neg] > 0) else 1.0
            lam = lam + th * (al - lam); keep = lam > 1e-12
            if keep.all(): keep[int(np.argmin(lam))] = False
            if not keep.any(): keep[int(np.argmax(lam))] = True
            P = [p for p, k in zip(P, keep) if k]; lam = lam[keep]; lam = lam / lam.sum()
        x = lam @ np.array(P)
    return x / sc

def newton(M, tau, maxit=200):
    """minimise log det(sum exp(l_x) s_x s_x^*) - sum tau_x l_x (convex); gradient = leverage scores - tau"""
    n = len(tau); l = np.zeros(n)
    def val(l):
        V = M * np.exp((l - l.max()) / 2)[:, None]; Q, R = np.linalg.qr(V)
        return 2 * np.log(np.abs(np.diag(R)) + 1e-300).sum() + M.shape[1] * l.max() - tau @ l, Q
    f, Q = val(l)
    for _ in range(maxit):
        P = np.abs(Q @ Q.conj().T) ** 2; lev = np.real(np.einsum('ij,ij->i', Q, Q.conj())); g = lev - tau
        if np.abs(g / tau).max() < 1e-12: break
        H = np.diag(lev) - P; H = (H + H.T) / 2
        D = 1 / np.sqrt(np.maximum(lev, 1e-300)); d1 = 1 / D; HH = D[:, None] * H * D[None, :] + np.outer(d1, d1) / (d1 @ d1)   # H 1 = 0
        step = -D * np.linalg.solve(HH + 1e-15 * np.eye(n), D * g)
        step -= step.mean(); mx = np.abs(step).max(); step *= min(1, 6 / mx) if mx > 0 else 1; t = 1.0
        while t > 1e-10:
            fn, Qn = val(l + t * step)
            if fn <= f + 1e-4 * t * (g @ step) + 1e-14 * abs(f): break
            t /= 2
        if t <= 1e-10: break
        l = l + t * step; f, Q = fn, Qn
    lev = np.real(np.einsum('ij,ij->i', Q, Q.conj()))
    return l, float(np.abs(lev / tau - 1).max())

def solve_piece(C, nu, X, g):
    """a piece on which tau = lam nu is optimal: weights with constant kernel; splits along tight sets if there are any"""
    g = np.array(g); N = null_on(C, X); M = onb(C[g] @ N) if N.shape[1] else np.zeros((len(g), 0)); r = M.shape[1]; lam = r / nu[g].sum()
    if len(g) == 1 or r == len(g): return [([int(v) for v in g], lam, None, np.zeros(len(g)))]
    l, err = newton(M, lam * nu[g])
    o = np.argsort(-l, kind='stable'); f = prefix_ranks(M[o]) - lam * np.cumsum(nu[g][o]); i = int(np.argmin(f[:-1]))
    if (err > 1e-7 or l.max() - l.min() > 40) and abs(f[i]) < 1e-8:
        Y = [int(v) for v in g[o[:i + 1]]]; Z = [int(v) for v in g[o[i + 1:]]]
        return solve_piece(C, nu, X, Y) + solve_piece(C, nu, X + Y, Z)
    return [([int(v) for v in g], lam, None, l / 2 - np.log(nu[g]) / 2)]

def decompose(C, nu):
    tau = lexbase(onb(C), nu); rho = tau / nu; o = np.argsort(rho, kind='stable'); gr = [[int(o[0])]]
    for a, b in zip(o[:-1], o[1:]):
        if rho[b] > rho[a] * (1 + 1e-6): gr.append([int(b)])
        else: gr[-1].append(int(b))
    out = []; X = []
    for g in gr: out += solve_piece(C, nu, X, g); X = X + g
    return out, float(nu @ np.log(rho)), len(gr)

def limit_space(C, nu, pieces):
    """orthonormal basis in L^2(nu) (vectors f*sqrt(nu)) of the limit space along the weights of the pieces"""
    out = []; X = []
    for g, _, _, lw in pieces:
        N = null_on(C, X)
        if N.shape[1]:
            V = np.zeros((len(nu), N.shape[1]), complex)
            V[g] = (C[g] @ N) * (np.exp(lw - lw.max()) * np.sqrt(nu[g]))[:, None]
            B = onb(V)
            if B.shape[1]: out.append(B)
        X = X + list(g)
    return np.concatenate(out, axis=1)

def ascend(A, nu, a, steps=60):
    """maximise <A a, a> over |a| <= 1 by phase alignment; A hermitian w.r.t. L^2(nu), given as matrix for vectors a*sqrt(nu)"""
    s = np.sqrt(nu); mu = max(0.0, -np.linalg.eigvalsh(A)[0])
    B = A + mu * np.eye(len(nu))
    for _ in range(steps):
        g = (B @ (a * s)) / s
        a = np.where(np.abs(g) > 1e-14, g / np.maximum(np.abs(g), 1e-300), a)
    return a

def dyadic_T(ms):
    return [tuple([0] * (len(ms) - 1) + [2 ** k]) for k in range(int(math.log2(ms[-1])))]

def unit_T(ms):
    return [tuple(int(i == j) for j in range(len(ms))) for i in range(len(ms))]

def measures(ms, pts):
    n = len(pts); base = rng.exponential(size=n) + .05; base /= base.sum()
    wt = np.array([sum(min(c, m - c) for c, m in zip(p, ms)) for p in pts])
    H = np.array([all(c % 2 == 0 for c in p) if max(ms) > 2 else p[0] == 0 for p in pts])
    yield 'atom .5', .5 * (np.arange(n) == 0) + .5 * base
    yield 'atom .9', .9 * (np.arange(n) == 0) + .1 * base
    yield 'atom .999', .999 * (np.arange(n) == 0) + .001 * base
    yield 'near subgroup .99', .99 * H / H.sum() + .01 * base
    yield 'near subgroup .9999', .9999 * H / H.sum() + .0001 * base
    v = np.exp(-min(2.0, 14 / wt.max()) * wt); yield 'multiscale', v / v.sum()
    v = rng.exponential(size=n) ** 6 + 1e-4; yield 'random^6', v / v.sum()
    v = np.ones(n)
    for t in unit_T(ms): v = v * (1 + .7 * np.cos(2 * np.pi * pts @ (np.array(t) / np.array(ms))))
    yield 'Riesz', v / v.sum()
    yield 'uniform', np.ones(n) / n

cases = []
for n in (3, 4, 5, 6): cases.append(((2,) * n, unit_T((2,) * n), f'(Z/2)^{n}, basis'))
for n in (3, 4, 5): cases.append(((2,) * n, unit_T((2,) * n) + [tuple([1] * n), tuple([1, 1] + [0] * (n - 2))], f'(Z/2)^{n}, basis+2 sums'))
for n in (2, 3): cases.append(((4,) * n, unit_T((4,) * n), f'(Z/4)^{n}, basis'))
cases.append(((4, 4, 4), [(2, 0, 0), (0, 2, 0), (1, 1, 1)], '(Z/4)^3, order 2 and 4'))
for n in (4, 5, 6): cases.append(((2 ** n,), dyadic_T((2 ** n,)), f'Z/{2**n}, dyadic'))
for n in (5, 6): cases.append(((2 ** n,), [(1,)], f'Z/{2**n}, T={{1}}'))
cases.append(((64,), [(1,), (9,)], 'Z/64, T={1,9}'))

print('%-26s %-20s %2s %4s %4s  %9s %9s %8s | %8s %8s %8s | %9s %7s' % ('group, T', 'measure', 'j', "|S'|", '|S|', 'Theta low', 'Theta up', "log|S'|", 'err 2.5', 'err 2.6', 'entropy', 'gam-term', 'max q'))
worst = 0; nbad = 0; nconv = 0; lexerr = 0.0; nall = 0; ntest = 0; maxgap = 0; atoms = 0; maxq_all = 0; npieces = 0
for ms, T, name in cases:
    pts = group(ms); T0 = sorted({tuple([0] * len(ms))} | set(T) | {tuple((-c) % m for c, m in zip(t, ms)) for t in T})
    for mname, nu in measures(ms, pts):
        S1 = [tuple([0] * len(ms))]
        for j in range(0, 4):
            if j > 0: S1 = add(S1, T0, ms)
            S2 = add(S1, T0, ms)
            if len(S1) == len(pts): break
            C1 = chars(ms, pts, S1); C2 = chars(ms, pts, S2)
            pieces, lexval, ngr = decompose(C1, nu)
            rr = [p[1] for p in pieces]
            mono = all(x <= y * (1 + 1e-7) for x, y in zip(rr[:-1], rr[1:])) and min(rr) > 0
            up = sum(nu[p[0]].sum() * math.log(p[1]) for p in pieces) if mono else float('nan')
            B1 = limit_space(C1, nu, pieces)
            t1 = np.real(np.einsum('ij,ij->i', B1, B1.conj())); low = float(np.log(np.maximum(t1 / nu, 1e-300)) @ nu)
            lexerr = max(lexerr, abs(lexval - up)) if mono else lexerr
            B2 = limit_space(C2, nu, pieces)
            s = np.sqrt(nu)
            t1 = np.real(np.einsum('ij,ij->i', B1, B1.conj())); t2 = np.real(np.einsum('ij,ij->i', B2, B2.conj()))
            r1 = t1 / nu; r2 = t2 / nu; J1 = float(np.log(r1) @ nu)
            K = np.abs(B1 @ B1.conj().T) ** 2                                   # |K'|^2 nu nu
            k = K / np.outer(s, s) / np.sqrt(np.outer(t1, t1)) * np.outer(s, s) # matrix k*sqrt(nu nu)
            e25 = np.abs((K / t1[:, None] * nu[:, None]).sum(0) / nu - 1)
            e25 = float(e25 @ nu)
            e26 = float(np.sqrt((K * np.log(r1[:, None] / r1[None, :]) ** 2).sum()))
            conv = abs(up - low) < 1e-6 and e25 < 1e-4
            nconv += conv
            dens = k / np.outer(s, s)
            ent = float((np.outer(nu, nu) * dens * np.log(np.maximum(dens, 1e-300))).sum())
            r = np.maximum(r2 / r1 - 1, 0); gam = 2 * float(np.minimum(r, 1) @ nu)
            CT = chars(ms, pts, T0) * s[:, None]; Q, _ = np.linalg.qr(CT); PT = Q @ Q.conj().T
            A = PT - k; A = (A + A.conj().T) / 2
            top = -9
            starts = [np.exp(2j * np.pi * rng.random(len(nu))) for _ in range(4)] + [np.sign(rng.normal(size=len(nu))) + 0j]
            starts += [chars(ms, pts, [t])[:, 0] for t in T0[:4]]
            ev, U = np.linalg.eigh(A)
            for i in (-1, -2, -3): starts.append(U[:, i] / np.maximum(np.abs(U[:, i]), 1e-12))
            for a in starts:
                a = ascend(A, nu, a); val = float(np.real((a * s).conj() @ A @ (a * s))); top = max(top, val); ntest += 1
            nall += 1
            q = top / gam if gam > 1e-6 else (0 if top < 1e-6 else 99)
            maxgap = max(maxgap, abs(up - low)) if conv else maxgap; atoms += nu.max() > 1 / len(S1); npieces += ngr > 1
            bad = (not conv) or top > gam + 1e-5 or ent > J1 + 1e-6 or J1 > math.log(len(S1)) + 1e-9
            nbad += bad; maxq_all = max(maxq_all, q) if conv else maxq_all
            if j in (1, 2) or bad:
                print('%-26s %-20s %2d %4d %4d  %9.5f %9.5f %8.4f | %8.1e %8.1e %8.4f | %9.5f %7.4f %s' % (name, mname, j, len(S1), len(S2), low, up, math.log(len(S1)), e25, e26, ent, gam, q, ('BAD' if conv else 'not converged') if bad else ''))
            worst = max(worst, top - gam)
            sys.stdout.flush()
print('cases', nall, '; converged', nconv, '; functions a tested', ntest, '; not converged or violated', nbad, '; max (lhs-int int k)/(2 int min(r,1))', round(maxq_all, 4), '; max |upper - lower bound for Theta|', maxgap,
      '; cases with an atom > 1/|S\'|', atoms, '; cases with more than one value of rho', npieces, '; max |sum nu log(tau*/nu) - Theta|, tau* = lexicographically optimal base:', lexerr)
