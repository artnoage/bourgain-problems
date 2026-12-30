"""Random/adversarial tests of Lemmas 1-4 of RESULT.md (complex symmetric tridiagonal matrices).
A violation of a conclusion while all hypotheses hold would be printed."""
import numpy as np, itertools, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
log = np.log


def tri(d):
    n = len(d)
    return np.diag(np.asarray(d, complex)) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)


def inv(d):
    return np.linalg.inv(tri(d))


def opn(M):
    return np.linalg.norm(M, 2)


# ---------------- Lemma 1 -----------------
def lemma1(trials=3000):
    used = 0
    worst = -np.inf
    for _ in range(trials):
        D = int(rng.integers(4, 30))
        lam = float(max(np.e, 8 ** (16 / D)) * rng.uniform(1.0, 3.0))
        if lam ** (D / 16) < 8:
            continue
        L = int(rng.integers(D, 4 * D + 1))
        beta = rng.uniform(0.3, 0.98)
        gam = 0.25
        # diagonal (v-e)*lam with some small entries
        size = lam ** rng.uniform(0.2, 1.0)
        d = size * np.exp(2j * np.pi * rng.random(L)) * rng.uniform(1, 2, L)
        for _k in range(int(rng.integers(0, 3))):
            d[rng.integers(0, L)] *= 10 ** rng.uniform(-4, 0)
        if rng.random() < 0.5:
            d = d.real.astype(complex)
        ok = True
        for a in range(L - D + 1):
            G = inv(d[a:a + D])
            if opn(G) > 2 * lam ** (D ** beta):
                ok = False
                break
            m, n = np.indices((D, D))
            far = np.abs(m - n) >= D / 10
            if np.any(np.abs(G[far]) > 2 * lam ** (-gam * np.abs(m - n)[far])):
                ok = False
                break
        if not ok:
            continue
        used += 1
        G = inv(d)
        r = log(opn(G)) - log(4 * L * lam ** (D ** beta))
        worst = max(worst, r)
        if r > 0:
            print("LEMMA 1 VIOLATED", D, lam, L, beta)
    print("Lemma 1: instances satisfying the hypotheses:", used, " max log(lhs/rhs) =", worst)


# ---------------- Lemma 2 -----------------
def comps(idx):
    idx = sorted(idx)
    out = []
    for i in idx:
        if out and i == out[-1][-1] + 1:
            out[-1].append(i)
        else:
            out.append([i])
    return out


def lemma2(trials=4000):
    used = 0
    worst = -np.inf
    for _ in range(trials):
        L = int(rng.integers(20, 90))
        lam = float(rng.uniform(4, 60))
        d = lam * np.exp(2j * np.pi * rng.random(L)) * rng.uniform(0.5, 2, L)
        if rng.random() < 0.5:
            d = lam * rng.choice([-1, 1], L) * rng.uniform(0.5, 2, L) + 0j
        p = int(rng.integers(0, 4))
        Vint = []
        for _k in range(p):
            a = int(rng.integers(0, L))
            b = min(L - 1, a + int(rng.integers(0, 3)))
            Vint.append((a, b))
            for k in range(a, b + 1):
                d[k] = rng.normal() * 10 ** rng.uniform(-3, 0)
        V = sorted(set(k for a, b in Vint for k in range(a, b + 1)))
        D = int(rng.integers(1, 6))
        ell = int(rng.integers(D + 1, 30))
        # condition (i): choose the interval Q of length <= D (central) and compute the best gamma'
        dist = np.array([min([abs(m - k) for k in V], default=10 ** 9) for m in range(L)])
        gp = 1.0
        bad = False
        for m in range(L):
            if dist[m] >= D:
                best = -1.0
                for ln in range(1, D + 1):
                    for a in range(max(0, m - ln + 1), min(m, L - ln) + 1):
                        b = a + ln - 1
                        G = np.linalg.inv(tri(d[a:b + 1]))
                        g = 1.0
                        if a > 0:
                            g = min(g, -log(2 * abs(G[m - a, 0])) / log(lam) / (m - a + 1))
                        if b < L - 1:
                            g = min(g, -log(2 * abs(G[m - a, b - a])) / log(lam) / (b + 1 - m))
                        best = max(best, g)
                gp = min(gp, best)
        if gp <= 0:
            continue
        Vp = [m for m in range(L) if dist[m] <= ell]
        nrm = [opn(inv(d))]
        for U in comps(Vp):
            nrm.append(opn(inv(d[U[0]:U[-1] + 1])))
        T = max(1.0, log(max(nrm)) / log(lam))
        tau = (T + 1) / (ell - D)
        if tau >= gp:
            continue
        used += 1
        G = np.abs(inv(d))
        m, n = np.indices((L, L))
        bound = -(gp - tau) * np.abs(m - n) + 2 * len(Vp) + D + p + 2 * T + 1
        with np.errstate(divide='ignore'):
            r = np.max(np.where(G > 1e-13 * G.max(), log(G) / log(lam), -np.inf) - bound)
        worst = max(worst, r)
        if r > 1e-9:
            print("LEMMA 2 VIOLATED", L, lam, V, D, ell, gp, T, r)
    print("Lemma 2: instances satisfying the hypotheses:", used, " max(log_lam lhs - rhs exponent) =", worst)


# ---------------- Lemma 3 -----------------
def lemma3(trials=4000):
    worst_b = worst_c = worst_d = -np.inf
    err_a = 0
    nd = 0
    for _ in range(trials):
        L = int(rng.integers(1, 9))
        lam = float(rng.uniform(np.e, 30))
        Cv, e0 = 1.5, 1.5
        vme = (rng.uniform(-3, 3, L) + (1j * rng.uniform(-0.5, 0.5, L) if rng.random() < 0.5 else 0)).astype(complex)
        if rng.random() < 0.6:
            vme[rng.integers(0, L)] *= 10 ** rng.uniform(-6, 0)
        d = lam * vme
        k = int(rng.integers(1, L + 1))
        V = sorted(rng.choice(L, k, replace=False).tolist())
        W = [i for i in range(L) if i not in V]
        A = tri(d)
        # tune one diagonal entry in V so that A is almost singular
        if rng.random() < 0.7:
            i = V[0]
            ei = np.zeros(L)
            ei[i] = 1
            try:
                Gii = np.linalg.solve(A, ei)[i]
                A[i, i] = A[i, i] - 1 / Gii * (1 - 10 ** rng.uniform(-9, -1))
                if abs(A[i, i]) > lam * (Cv + e0):
                    continue
            except np.linalg.LinAlgError:
                continue
        if W:
            Hw = A[np.ix_(W, W)]
            if np.linalg.cond(Hw) > 1e9:
                continue
            Gp = np.linalg.inv(Hw)
            g = max(1.0, opn(Gp))
            B = A[np.ix_(V, W)]
            S = A[np.ix_(V, V)] - B @ Gp @ B.T
            detW = np.linalg.det(Hw)
        else:
            g = 1.0
            S = A[np.ix_(V, V)]
            detW = 1.0
        phi = np.linalg.det(S)
        s0 = lam * (Cv + e0) + 2 + 4 * g
        dA = np.linalg.det(A)
        err_a = max(err_a, abs(dA - detW * phi) / max(1e-30, np.prod(np.linalg.norm(A, axis=1))))
        worst_b = max(worst_b, opn(S) / s0)
        if np.linalg.cond(A) > 1e13:
            continue
        nG = opn(np.linalg.inv(A))
        worst_c = max(worst_c, log(nG ** (-len(V)) / abs(phi)))
        if nG >= 18 * g * g:
            nd += 1
            worst_d = max(worst_d, log(abs(phi) / (18 * g * g * len(V) * s0 ** (len(V) - 1) / nG)))
    print("Lemma 3: (a) relative error %.1e; (b) max ||S||/s0 = %.3f; (c) max log = %.2e; (d) %d instances, max log = %.3f"
          % (err_a, worst_b, worst_c, nd, worst_d))


# ---------------- Lemma 4 -----------------
def lemma4(trials=2000):
    w1 = w2 = -np.inf
    for _ in range(trials):
        n = int(rng.integers(1, 8))
        M = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        Mi = np.linalg.inv(M)
        P = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        P *= rng.uniform(0.01, 0.5) / (opn(P) * opn(Mi))
        N = np.linalg.inv(M + P)
        w1 = max(w1, opn(N) / (2 * opn(Mi)))
        w2 = max(w2, np.linalg.norm(N - Mi) / (2 * opn(Mi) * np.linalg.norm(Mi) * opn(P)))
    print("Lemma 4: max ratios", w1, w2)


import time; t0=time.time(); lemma1(6000); print("t",time.time()-t0, flush=True)
lemma2(4000); print("t",time.time()-t0, flush=True)
lemma3(60000); print("t",time.time()-t0, flush=True)
lemma4(20000); print("t",time.time()-t0, flush=True)
