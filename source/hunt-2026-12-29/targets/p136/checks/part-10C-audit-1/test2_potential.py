"""Test 2 (special points (b), (d)): from an explicit potential to H_S, its first and its second derivative.

u_s(x) = sum_j a_j(s) exp(2 pi i j x) with finitely many modes.  The spectrum of L(u_s) = diag(i,-i) d/dx + (0 u; conj(u) 0)
with periodic and antiperiodic conditions on [0,1] comes from a truncated Fourier matrix; the gaps with |n| <= m are kept.
Checked (no use of the author's programs):
   sum I_n = int |u|^2,   sum_n n I_n against (1/(2 pi i)) int conj(u) u_x,   4 sum J_(n,3) = H_S,   -8 c_3 = H_S,
   d H_S/ds = sum 4 e_n I_n',     d^2 H_S/ds^2 = sum 4 e_n I_n'' + (right side of (60.5) with h = I').
"""
import sys
import time
import mpmath as mp
from fg import Curve

mp.mp.dps = 40


def modes(s):
    s = mp.mpf(s)
    return {0: mp.mpc('0.9') + mp.mpf('0.3') * s,
            1: mp.mpc('0.7', '0') - mp.mpf('0.2') * s + mp.mpc(0, '0.35') * s,
            -2: mp.mpc('0.3', '0.2') + mp.mpc(0, '0.5') * s}


def exact(a):
    ks = sorted(a)
    M0 = mp.fsum(abs(a[k]) ** 2 for k in ks)
    M1 = mp.fsum(k * abs(a[k]) ** 2 for k in ks)
    H = mp.fsum((2 * mp.pi * k) ** 2 * abs(a[k]) ** 2 for k in ks)
    V = {}
    for i in ks:
        for j in ks:
            V[i - j] = V.get(i - j, 0) + a[i] * mp.conj(a[j])
    H += mp.fsum(abs(v) ** 2 for v in V.values())
    return M0, M1, H


def spectrum(a, m, K):
    """lambda_n^-, lambda_n^+ for |n| <= m, from the Hermitian Fourier matrix with modes |j| <= K"""
    out = {}
    for par in (0, 1):
        js = list(range(-K, K + 1)) if par == 0 else list(range(-K, K))
        n = len(js)
        kap = [2 * mp.pi * j + par * mp.pi for j in js]
        A = mp.matrix(2 * n, 2 * n)
        for i in range(n):
            A[i, i] = -kap[i]
            A[n + i, n + i] = kap[i]
            for l in range(n):
                d = js[i] - js[l]
                if d in a:                      # u f2: coefficient u_(i-l)
                    A[i, n + l] = a[d]
                    A[n + l, i] = mp.conj(a[d])
        ev = mp.eighe(A, eigvals_only=True)
        ev = sorted(ev[i] for i in range(2 * n))
        # pairs belong to n = -2K, ..., 2K (step 2) for par = 0 and n = -2K+1, ..., 2K-1 for par = 1
        first = -2 * K if par == 0 else -2 * K + 1
        for i in range(n):
            nn = first + 2 * i
            if abs(nn) <= m:
                out[nn] = (ev[2 * i], ev[2 * i + 1])
    return out


def curve(a, m, K, thr, M, ML):
    sp = spectrum(a, m, K)
    ns = [n for n in sorted(sp) if sp[n][1] - sp[n][0] > thr]
    beta = []
    for n in ns:
        beta += [sp[n][0], sp[n][1]]
    return ns, Curve(beta, M, ML), sp


if __name__ == '__main__':
    t = time.time()
    m, K = int(sys.argv[1]), int(sys.argv[2])
    a0 = modes(0)
    ns, c, sp = curve(a0, m, K, mp.mpf(10) ** (-30), 50, 36)
    M0, M1, H = exact(a0)
    print('open gaps kept', ns, 'time', round(time.time() - t, 1))
    print('gap lengths', [mp.nstr(sp[n][1] - sp[n][0], 5) for n in ns])
    I = c.actions()
    w, E = c.values()
    print('w(G_n) - pi n', [mp.nstr(w[i] - mp.pi * n, 3) for i, n in enumerate(ns)])
    print('sum I =', mp.nstr(mp.fsum(I), 18), ' int |u|^2 =', mp.nstr(M0, 18))
    print('sum n I =', mp.nstr(mp.fsum(n * x for n, x in zip(ns, I)), 18), ' sum j |u_j|^2 =', mp.nstr(M1, 18))
    a1, c1, c2, c3 = c.c123()
    print('4 sum J_3 =', mp.nstr(4 * mp.fsum(c.third()), 18), '  -8 c3 =', mp.nstr(-8 * c3, 18), '  H_S(u) =', mp.nstr(H, 18))
    print('I =', [mp.nstr(x, 8) for x in I], flush=True)
    d = mp.mpf(10) ** (-5)
    Is, Hs = {0: I}, {0: H}
    for j in (-2, -1, 1, 2):
        aj = modes(j * d)
        n2, cj, _ = curve(aj, m, K, mp.mpf(10) ** (-30), 50, 36)
        assert n2 == ns
        Is[j] = cj.actions()
        Hs[j] = exact(aj)[2]
        print('  step', j, 'time', round(time.time() - t, 1), flush=True)

    def d1(f):
        return (8 * (f(1) - f(-1)) - (f(2) - f(-2))) / (12 * d)

    def d2(f):
        return (-f(2) - f(-2) + 16 * (f(1) + f(-1)) - 30 * f(0)) / (12 * d * d)
    N = len(ns)
    I1 = [d1(lambda j: Is[j][i]) for i in range(N)]
    I2 = [d2(lambda j: Is[j][i]) for i in range(N)]
    print("I'  =", [mp.nstr(x, 8) for x in I1])
    print("I'' =", [mp.nstr(x, 8) for x in I2])
    print("H'  by differences of H_S(u_s):", mp.nstr(d1(lambda j: Hs[j]), 18), '   sum 4 e_n I_n\' =',
          mp.nstr(4 * mp.fsum(E[i] * I1[i] for i in range(N)), 18))
    q = c.hess(I1)
    print("H'' by differences of H_S(u_s):", mp.nstr(d2(lambda j: Hs[j]), 18), '   sum 4 e_n I_n\'\' + (60.5) =',
          mp.nstr(4 * mp.fsum(E[i] * I2[i] for i in range(N)) + q, 18), '   (60.5) alone =', mp.nstr(q, 12))
    print('time', round(time.time() - t, 1))
