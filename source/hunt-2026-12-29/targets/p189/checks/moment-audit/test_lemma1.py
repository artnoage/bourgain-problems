"""Independent numerical test of Lemma 1 (identity (2.10), norms (2.8),(2.9), bounds (2.2)).
Polynomials are dictionaries {(alpha sorted tuple, beta sorted tuple): coefficient}."""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)


def add(F, key, c):
    F[key] = F.get(key, 0) + c


def norm(F):
    return sum(abs(c) for c in F.values())


def ev(F, a):
    s = 0
    for (al, be), c in F.items():
        t = c
        for i in al:
            t = t * a[i]
        for i in be:
            t = t * np.conj(a[i])
        s += t
    return s


def d_a(F, i):
    G = {}
    for (al, be), c in F.items():
        k = al.count(i)
        if k:
            l = list(al); l.remove(i)
            add(G, (tuple(l), be), c * k)
    return G


def d_ab(F, i):
    G = {}
    for (al, be), c in F.items():
        k = be.count(i)
        if k:
            l = list(be); l.remove(i)
            add(G, (al, tuple(l)), c * k)
    return G


def mul(F, G):
    H = {}
    for (a1, b1), c1 in F.items():
        for (a2, b2), c2 in G.items():
            add(H, (tuple(sorted(a1 + a2)), tuple(sorted(b1 + b2))), c1 * c2)
    return H


def swap(F):
    return {(be, al): c for (al, be), c in F.items()}


def lin(F, s, G):
    for k, c in G.items():
        add(F, k, s * c)
    return F


def sites(D, L):
    return [p for p in itertools.product(range(-L, L + 1), repeat=D)]


def run(D, K, p, r, W, lam, amp):
    R = (2 * K + 2) * r
    big = R + 3
    S = sites(D, big)
    idx = {s: i for i, s in enumerate(S)}
    V = rng.uniform(-W, W, len(S))
    b = (0,) * D
    nb = lambda s: [tuple(s[k] + (e if k == l else 0) for k in range(D)) for l in range(D) for e in (1, -1)]
    Lam = [s for s in S if max(abs(c) for c in s) <= R]
    n = len(Lam)
    li = {s: i for i, s in enumerate(Lam)}
    H = np.diag([V[idx[s]] for s in Lam]).astype(float)
    for s in Lam:
        for t in nb(s):
            if t in li:
                H[li[s], li[t]] = 1
    E, phi = np.linalg.eigh(H)          # phi[y,i]
    cen = []
    for i in range(n):
        m = np.max(np.abs(phi[:, i]))
        cen.append(min(Lam[y] for y in range(n) if abs(phi[y, i]) >= m * (1 - 1e-12)))
    dist = lambda s, t: max(abs(x - y) for x, y in zip(s, t))
    theta = max(abs(phi[li[y], i]) for i in range(n) for y in Lam if dist(y, cen[i]) >= r)
    N = lambda j: [i for i in range(n) if dist(cen[i], b) <= (2 * j + 1) * r]
    x = nb(b)[int(rng.integers(0, 2 * D))]
    u = (rng.normal(size=len(S)) + 1j * rng.normal(size=len(S)))
    u *= amp / np.max(np.abs(u))
    m_b = sum(abs(u[idx[s]]) ** 2 for s in S if dist(s, b) <= R + 1)
    n1 = (2 * R + 3) ** D
    mu = max(abs(u[idx[s]]) ** 2 for s in S if dist(s, b) <= R + 1)
    a = np.array([sum(phi[li[y], i] * u[idx[y]] for y in Lam) for i in range(n)])
    # time derivative of a from the full lattice equation
    udot = np.zeros(len(S), complex)
    for s in Lam:
        Hu = V[idx[s]] * u[idx[s]] + sum(u[idx[t]] for t in nb(s))
        udot[idx[s]] = -1j * (Hu + lam * abs(u[idx[s]]) ** (2 * p) * u[idx[s]])
    adot = np.array([sum(phi[li[y], i] * udot[idx[y]] for y in Lam) for i in range(n)])
    e = np.array([sum(phi[li[y], i] * u[idx[t]] for y in Lam for t in nb(y) if t not in li) for i in range(n)])
    # h_i^{(j)} polynomials
    def hpoly(i, modes):
        P = {}
        for y in range(n):
            lin1 = {((l,), ()): phi[y, l] for l in modes}
            lin2 = {((), (l,)): phi[y, l] for l in modes}
            Q = {((), ()): phi[y, i]}
            for _ in range(p + 1):
                Q = mul(Q, lin1)
            for _ in range(p):
                Q = mul(Q, lin2)
            lin(P, 1, Q)
        return P
    hval = np.array([sum(phi[y, i] * abs(u[idx[Lam[y]]]) ** (2 * p) * u[idx[Lam[y]]] for y in range(n)) for i in range(n)])
    f = lambda al, be: sum(E[i] for i in al) - sum(E[i] for i in be)
    J = {}
    N0 = N(0)
    for i in N0:
        for l in N0:
            add(J, ((l,), (i,)), -1j * (phi[li[b], i] * phi[li[x], l] - phi[li[b], l] * phi[li[x], i]))
    j_val = 2 * (np.conj(u[idx[b]]) * u[idx[x]]).imag
    err0 = j_val - ev(J, a)
    assert abs(err0) <= 4 * n ** 1.5 * theta * m_b
    total_U = 0; dU = 0; rest = 0; U_norms = []
    gam0 = min(abs(E[i] - E[j]) for i in range(n) for j in range(i))
    kap = np.inf
    # kappa: smallest denominator that is used at steps >= 1
    hist = []
    normsJ = [norm(J)]
    chk = 0
    for j in range(K + 1):
        A = swap(J)
        anti = max((abs(A.get(k, 0) + c) for k, c in J.items()), default=0)
        res = max((abs(c) for (al, be), c in J.items() if al == be), default=0)
        U = {}
        for (al, be), c in J.items():
            if al != be:
                d = f(al, be)
                if j >= 1:
                    kap = min(kap, abs(d))
                U[(al, be)] = -1j * c / d
        us = swap(U)
        sym = max((abs(us.get(k, 0) - c) for k, c in U.items()), default=0)
        Nj = N(j); Nj1 = N(j + 1)
        Uval = ev(U, a)
        dUval = 0; Fj = 0; Gj = 0
        Jnext = {}; Jnext_val = 0
        for i in Nj:
            da = d_a(U, i); dab = d_ab(U, i)
            va = ev(da, a); vab = ev(dab, a)
            dUval += va * adot[i] + vab * np.conj(adot[i])
            hj = hpoly(i, Nj1)
            hjv = ev(hj, a)
            full = hpoly(i, range(n)) if n <= 9 and p == 1 else None
            if full is not None:
                diff = lin(dict(full), -1, hj)
                assert norm(diff) <= (2 * p + 2) * n ** (p + 1.5) * theta + 1e-9
                assert norm(full) <= n ** (p + 1) + 1e-9
            Fj += -1j * lam * (va * (hval[i] - hjv) - vab * np.conj(hval[i] - hjv))
            Gj += -1j * (va * e[i] - vab * np.conj(e[i]))
            assert abs(e[i]) <= theta * math.sqrt(2 * D * n * m_b) + 1e-12
            Jnext_val += -1j * lam * (va * hjv - vab * np.conj(hjv))
            if j < K:
                lin(Jnext, -1j * lam, mul(da, hj))
                lin(Jnext, 1j * lam, mul(dab, swap(hj)))
        chk = max(chk, abs(dUval - (-ev(J, a) + Jnext_val + Fj + Gj)))
        assert norm(U) <= norm(J) / (gam0 if j == 0 else kap) * (1 + 1e-9)
        total_U += Uval; dU += dUval; rest += Fj + Gj
        hist.append((j, len(Nj), len(J), anti, res, sym, norm(U)))
        if j < K:
            qj = p * j + 1
            assert norm(Jnext) <= 2 * qj * abs(lam) * n ** (p + 1) * norm(U) * (1 + 1e-9)
            J = Jnext
        else:
            JK1 = Jnext_val
    ident = (j_val + dU) - (err0 + JK1 + rest)
    if not np.isfinite(kap):
        kap = 1.0
    kap = min(kap, 1.0)
    g0 = min(gam0, 1.0)
    Gam = 2 * (p * K + 1) * n ** (p + 1) * abs(lam) * (n1 * mu) ** p / kap
    C2 = 4 + 4 * (p + 1) + 8 * (p + 1) * math.sqrt(2 * D)
    CU = 4 * n / g0
    delta = 2 * n / g0 * Gam ** (K + 1) + C2 * K * n ** 1.5 / g0 * theta
    print(f"D={D} K={K} p={p} n={n} theta={theta:.3f} gap={gam0:.2e} kappa={kap:.2e} Gamma={Gam:.2e}")
    for h in hist:
        print("   step j=%d: #N_j=%d, monomials %d, antisym err %.1e, resonant coeff %.1e, sym err %.1e, |U|=%.3g" % h)
    print("   identity (2.10) residual %.2e (one-step residual %.2e), scale |j|=%.2e |dU|=%.2e" % (abs(ident), chk, abs(j_val), abs(dU)))
    ok = Gam <= .5
    print("   (2.2): |U|/m_b=%.3g <= C_U=%.3g ; |j+dU|/m_b=%.3g <= delta=%.3g ; hypothesis Gamma<=1/2: %s; imag U %.1e" % (
        abs(total_U) / m_b, CU, abs(j_val + dU) / m_b, delta, ok, abs(np.imag(total_U))))
    assert abs(ident) < 1e-9 * (1 + abs(dU) + abs(j_val))
    if ok:
        assert abs(total_U) <= CU * m_b and abs(j_val + dU) <= delta * m_b


for rep in range(4):
    run(1, 1, 1, 1, 15, 0.7, 0.5)
    run(1, 1, 1, 1, 15, 1e-5, 0.02)
run(1, 1, 2, 1, 15, 0.7, 0.5)
run(1, 2, 1, 1, 15, 0.7, 0.5)
run(1, 2, 1, 1, 15, 1e-6, 0.02)
