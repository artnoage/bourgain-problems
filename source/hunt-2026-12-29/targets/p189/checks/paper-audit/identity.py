"""Independent test of the exact identity (3.15), the parity (3.7)/(3.11), the reality of J_j, U_j,
the bounds (3.6), (3.9), (3.10), (3.13) of the paper p189 (floating point; not a proof).

The identity is algebraic, so it is tested at random complex states u on a finite chain that contains the
box; no time integration is needed: d/dt F = sum dF/da_i a_i' + dF/dabar_i conj(a_i') with the exact a_i'.
The index sets are (i) the sets I_j of the paper for given (b, R, r) and (ii) arbitrary nested sets.
Polynomials are dictionaries {(alpha, beta): coefficient}.
"""
import itertools
import sys
from collections import defaultdict

import numpy as np

rng = np.random.default_rng(20261230)


def add(F, G, s=1.0):
    H = defaultdict(complex, F)
    for k, v in G.items():
        H[k] += s * v
    return H


def mul(F, G):
    H = defaultdict(complex)
    for (a1, b1), v1 in F.items():
        for (a2, b2), v2 in G.items():
            H[(tuple(map(sum, zip(a1, a2))), tuple(map(sum, zip(b1, b2))))] += v1 * v2
    return H


def scal(F, c):
    return {k: c * v for k, v in F.items()}


def swap(F):
    return {(b, a): v for (a, b), v in F.items()}


def d_a(F, i):
    H = defaultdict(complex)
    for (a, b), v in F.items():
        if a[i]:
            aa = list(a)
            aa[i] -= 1
            H[(tuple(aa), b)] += v * a[i]
    return H


def d_ab(F, i):
    return swap(d_a(swap(F), i))


def norm(F):
    return sum(abs(v) for v in F.values())


def evaluate(F, a):
    ab = a.conj()
    s = 0
    for (al, be), v in F.items():
        s += v * np.prod(a ** np.array(al)) * np.prod(ab ** np.array(be))
    return s


def unit(n, i):
    e = [0] * n
    e[i] = 1
    return tuple(e)


def run(p, K, R, r, B, eps_chain, lam, sets=None, verbose=True):
    """box = [-R, R] (b = 0) inside the chain [-Lc, Lc]."""
    Lc = R + 4
    xs = np.arange(-Lc, Lc + 1)
    V = rng.uniform(-B, B, xs.size)
    H = np.diag(V) + np.diag(np.ones(xs.size - 1), 1) + np.diag(np.ones(xs.size - 1), -1)
    box = np.where(np.abs(xs) <= R)[0]
    n = box.size
    E, phi = np.linalg.eigh(H[np.ix_(box, box)])  # phi[x, i]
    cent = np.array([xs[box][np.argmax(np.abs(phi[:, i]) > np.abs(phi[:, i]).max() - 1e-14)] for i in range(n)])
    b = 0
    zero = (0,) * n
    if sets is None:
        I = [None] + [set(np.where(np.abs(cent - b) < 2 * j * r)[0]) for j in range(1, K + 2)]
    else:
        I = [None] + sets
    right = set(np.where(cent > b)[0])

    def lin(x, idx, bar=False):
        F = {}
        for i in idx:
            F[(zero, unit(n, i)) if bar else (unit(n, i), zero)] = phi[x, i]
        return F

    allidx = set(range(n))

    def powmod(x, idx):
        F = {(zero, zero): 1.0}
        for _ in range(p):
            F = mul(F, mul(lin(x, idx), lin(x, idx, True)))
        return F

    def Gpoly(i, idx):
        F = defaultdict(complex)
        for x in range(n):
            F = add(F, mul(powmod(x, idx), lin(x, idx)), phi[x, i])
        return F

    def Jpoly(idx):
        F = defaultdict(complex)
        for x in range(n):
            w = powmod(x, idx)
            gt, le = idx & right, idx - right
            F = add(F, mul(w, mul(lin(x, gt, True), lin(x, le))), -1j * lam)
            F = add(F, mul(w, mul(lin(x, gt), lin(x, le, True))), 1j * lam)
        return F

    J = Jpoly(allidx)
    J1 = Jpoly(I[1])
    G = [Gpoly(i, allidx) for i in range(n)]
    f = lambda al, be: float(np.dot(np.array(al) - np.array(be), E))

    par = [norm(add(swap(J), J)), norm(add(swap(J1), J1))]
    Js, Us = [None, J1], [None]
    kap_used = np.inf
    maxdiag = 0.0
    for j in range(1, K + 1):
        Jj = Js[j]
        U = {}
        for (al, be), v in Jj.items():
            if al == be:
                maxdiag = max(maxdiag, abs(v))
                continue
            den = f(al, be)
            if abs(v) > 0:
                kap_used = min(kap_used, abs(den))
            U[(al, be)] = -1j * v / den
        Gj = {i: Gpoly(i, I[j + 1]) for i in I[j]}
        Jn = defaultdict(complex)
        for i in I[j]:
            Jn = add(Jn, mul(d_a(U, i), Gj[i]), -1j * lam)
            Jn = add(Jn, mul(d_ab(U, i), swap(Gj[i])), 1j * lam)
        par.append(norm(add(swap(U), U, -1)) / max(norm(U), 1e-300) if U else 0)
        par.append(norm(add(swap(Jn), Jn)) / max(norm(Jn), 1e-300) if Jn else 0)
        Us.append(U)
        Js.append(Jn)

    # random state
    u = (rng.normal(size=xs.size) + 1j * rng.normal(size=xs.size)) * 0.5
    du = -1j * (H @ u + lam * np.abs(u) ** (2 * p) * u)
    a = phi.T @ u[box]
    da = phi.T @ du[box]

    def ddt(F):
        s = 0
        for i in range(n):
            s += evaluate(d_a(F, i), a) * da[i] + evaluate(d_ab(F, i), a) * np.conj(da[i])
        return s

    out = np.where(xs > R)[0]
    dN = 2 * np.real(np.vdot(u[out], du[out])) + 2 * sum(np.real(np.conj(a[i]) * da[i]) for i in right)
    lhs = dN + sum(ddt(Us[j]) for j in range(1, K + 1))

    iR, iL = box[-1], box[0]
    e = phi[-1, :] * u[iR + 1] + phi[0, :] * u[iL - 1]
    ule = sum(a[i] * phi[:, i] for i in allidx - right) if allidx - right else np.zeros(n)
    ugt = sum(a[i] * phi[:, i] for i in right) if right else np.zeros(n)
    E0 = 2 * np.imag(np.conj(u[iR + 1]) * ule[-1]) + 2 * np.imag(np.conj(ugt[0]) * u[iL - 1])
    rhs = evaluate(Js[K + 1], a) + (evaluate(J, a) - evaluate(J1, a)) + E0
    for j in range(1, K + 1):
        for i in I[j]:
            Gf = add(G[i], Gpoly(i, I[j + 1]), -1)
            rhs += -1j * lam * (evaluate(d_a(Us[j], i), a) * evaluate(Gf, a) - evaluate(d_ab(Us[j], i), a) * np.conj(evaluate(Gf, a)))
            rhs += -1j * (evaluate(d_a(Us[j], i), a) * e[i] - evaluate(d_ab(Us[j], i), a) * np.conj(e[i]))
    imag = max([abs(evaluate(Us[j], a).imag) / (1 + abs(evaluate(Us[j], a))) for j in range(1, K + 1)])
    Gam = 2 * (p * K + 1) * abs(lam) * n ** (p + 1) / kap_used if np.isfinite(kap_used) else 0
    ratio = [norm(Js[j + 1]) / (Gam * norm(Js[j])) if Js[j] and Gam else 0 for j in range(1, K + 1)]
    okG = max(norm(g) for g in G) <= n ** (p + 1) and norm(J) <= 2 * abs(lam) * n ** (p + 2)
    if verbose:
        print(f"p={p} K={K} n={n} sets={[len(s) for s in I[1:]]} |J_j|={[f'{norm(F):.3g}' for F in Js[1:]]} "
              f"min|f|={kap_used:.2e} lhs={lhs.real:+.10e} rel.err={abs(lhs - rhs) / (abs(lhs) + 1):.1e} "
              f"parity={max(par[:2]):.1e},{max(par[2:]):.1e} diag={maxdiag:.1e} Im U={imag:.1e} "
              f"norm bounds ok={okG} |J_(j+1)|/(Gamma|J_j|)<= {max(ratio):.2e}")
    return abs(lhs - rhs) / (abs(lhs) + 1)


if __name__ == "__main__":
    worst = 0
    print("sets of the paper (b=0)")
    for (p, K, R, r) in [(1, 1, 2, 1), (1, 2, 2, 1), (2, 1, 2, 1), (1, 1, 4, 1), (1, 2, 3, 1)]:
        worst = max(worst, run(p, K, R, r, 3.0, None, 0.7))
    print("arbitrary nested sets")
    for (p, K, R) in [(1, 1, 2), (1, 2, 2), (1, 3, 2), (2, 1, 2), (2, 2, 1), (3, 1, 1)]:
        n = 2 * R + 1
        perm = list(rng.permutation(n))
        sizes = sorted(rng.integers(max(2, n - 3), n + 1, size=K + 1))
        sets = [set(perm[:s]) for s in sizes]
        worst = max(worst, run(p, K, R, 1, 3.0, None, -0.9, sets))
    print("worst relative error", worst)
