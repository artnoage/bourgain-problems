"""Theorem 2 (1), sanity check on finite boxes (d=1, free ends): given E from (1.5) find V with spec(V + eps T) = E, labelled.
80 digits, because the gaps |E_i - E_{i+k}| are as small as 2^(-n^3)."""
import mpmath as mp, random
mp.mp.dps = 300
random.seed(4)

def makeE(N, nmax=6):
    g = {n: [mp.mpf(random.getrandbits(200)) / 2 ** 200 for _ in range(2 ** n)] for n in range(1, nmax + 1)}
    return [sum(mp.mpf(2) ** (-n ** 3) * g[n][x % 2 ** n] for n in g) for x in range(N)]

def eigs(V, eps):
    N = len(V)
    H = mp.matrix(N, N)
    for i in range(N):
        H[i, i] = V[i]
        if i + 1 < N: H[i, i + 1] = eps; H[i + 1, i] = eps
    ev, Q = mp.eigsy(H)
    lab = {}
    for c in range(N):
        i = max(range(N), key=lambda r: abs(Q[r, c]))
        assert i not in lab, "labels not unique"
        s = 1 if Q[i, c] > 0 else -1
        lab[i] = (ev[c], [s * Q[r, c] for r in range(N)])
    return [lab[i][0] for i in range(N)], [lab[i][1] for i in range(N)]

for N in (16, 32):
    E = makeE(N)
    gaps = {k: min(abs(E[i] - E[i + k]) for i in range(N - k)) for k in (1, 2, 4, 8) if k < N}
    for eps in ('1e-7', '-1e-7', '1e-9'):
        e = mp.mpf(eps); V = list(E)
        try:
            for it in range(200):
                lam, U = eigs(V, e)
                err = max(abs(a - b) for a, b in zip(lam, E))
                if err < mp.mpf(10) ** (-280): break
                V = [v - (l - t) for v, l, t in zip(V, lam, E)]
            C1 = max(abs(U[j][x] - (x == j)) * mp.e ** abs(x - j) for j in range(N) for x in range(N)) / abs(e)
            print(f"N={N} eps={eps}: iterations {it}, error {mp.nstr(err,3)}, |V-E|/eps^2 = {mp.nstr(max(abs(a-b) for a,b in zip(V,E))/e**2,5)}, "
                  f"sup|U-1|e^|x-j|/|eps| = {mp.nstr(C1,5)}, gaps {({k: mp.nstr(g,3) for k,g in gaps.items()})}", flush=True)
        except AssertionError as ex:
            print(N, eps, ex, {k: mp.nstr(g, 3) for k, g in gaps.items()}, flush=True)
