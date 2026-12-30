"""High precision continuation of wave_first_order.py: only the monomials with p = 0 (the others are damped by exp(-T|D|)),
and the lower-angle part low(k)/mu (relative to I_k^{1/2}).  lambda_j from the Galerkin matrix with 60 digits.
overlaps: int phi_a phi_b phi_c phi_k dx (zeroth order in v).  Illustration, not a proof."""
import mpmath as mp, random, sys
mp.mp.dps = 60
def lams(case, N, a, c0, Vbar, seed):
    rng = random.Random(seed); n = N + 30
    v = [mp.mpf(0)] + [c0 * mp.exp(-a * i) * mp.mpf(rng.uniform(-1, 1)) for i in range(1, 2 * n + 2)]
    if case == 'F':
        return [mp.sqrt(j * j + v[j]) for j in range(1, N + 1)]
    A = mp.matrix(n, n)
    for i in range(1, n + 1):
        A[i - 1, i - 1] = mp.mpf(i * i) + Vbar + v[i]
        for j in range(1, n + 1):
            if i != j and (i + j) % 2 == 0:
                A[i - 1, j - 1] = v[(i + j) // 2] - v[abs(i - j) // 2]
    ev = mp.eigsy(A, eigvals_only=True)
    return [mp.sqrt(e) for e in sorted(ev)][:N]
def S0(a, b, c, k):
    # int_0^pi of (2/pi)^2 sin ax sin bx sin cx sin kx
    s = 0
    for e1 in (1, -1):
        for e2 in (1, -1):
            for e3 in (1, -1):
                if a + e1 * b + e2 * c + e3 * k == 0: s += e1 * e2 * e3
    return mp.mpf(4) / mp.pi ** 2 * mp.pi * s / 8
def low(N, lam, a, r, M):
    lI = [None] + [-mp.mpf(M) / 2 * mp.log(j) - r * a * j for j in range(1, N + 1)]
    L = [None] + lam; out = {}
    for k in range(3, N + 1):
        t = mp.mpf(0)
        for x in range(1, k):
            for y in range(1, k):
                z = k - x - y      # q_x q_y q_z  (z>0)  or q_x q_y qbar_{-z}
                if z == 0 or abs(z) >= k: continue
                if z < 0 and (x == -z or y == -z): continue   # frequency shift
                D = L[k] - L[x] - L[y] - (L[z] if z > 0 else -L[-z]); w = abs(z)
                mult = 1 if z > 0 else 3
                amp = abs(S0(x, y, w, k)) / mp.sqrt(16 * L[x] * L[y] * L[w] * L[k])
                t += mult * amp * mp.exp(lI[x] + lI[y] + lI[w] - lI[k]) / abs(D)
        out[k] = t
    return out
if __name__ == '__main__':
    N = 48
    for (a, r, M, c0) in ((mp.mpf(3) / 2, 3, 4, mp.mpf('0.02')), (mp.mpf(3) / 2, 3, 12, mp.mpf('0.02'))):
        cols = {}
        for name, case, Vb in (('mean 0', 'P', 0), ('mean .005', 'P', mp.mpf('0.005')), ('multiplier', 'F', 0)):
            cols[name] = low(N, lams(case, N, a, c0, Vb, 3), a, r, M)
        print(f'a={a}, r={r}, M={M}, c0={c0}');  print('   k ' + ''.join(f'{c:>14s}' for c in cols))
        for k in (3, 6, 9, 12, 15, 18, 21, 24, 30, 36, 42, 48):
            print(f'  {k:2d} ' + ''.join(f'{mp.nstr(cols[c][k], 4):>14s}' for c in cols), flush=True)
