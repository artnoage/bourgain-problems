#!/usr/bin/env python3
"""Numerical illustration of Lemma 6.1 in a two-dimensional model (not a proof).

F(x,t) = sum_k a_k e(k x + k^2 t) on the torus, sum |a_k|^2 = 1, so mass = energy = 1.
In the coordinates of the paper the label of k is k/D_0, a scale R corresponds to 2^l = R D_0,
and all frequency differences point almost in the direction x.

LHS(l_+) = sum_l exp(-(2^(l-l_+))^2) * int Sigma_l^(q-2) |Psi_l * u|^2,   u = |F|^2,
Sigma_l  = average of u with a positive Gaussian kernel at the scale 2^-l in x and 2^-l/n in t
           (smaller than C W_R * u of the paper, so this is the harder case since q < 2),
b(l_+)   = largest mass in an interval of length 2*2^l_+ in k.
Lemma 6.1 predicts LHS <= C b^((q-1)/2) K.

The integral over t is a mean over random t, the integral over x a mean over a grid.
"""
import numpy as np

rng = np.random.default_rng(12345)


def psi(y):
    y = np.abs(y)
    out = np.zeros_like(y, dtype=float)
    m = (y > 0.5) & (y < 2)
    s = np.log2(y[m])
    out[m] = np.cos(np.pi * s / 2) ** 2
    return out


def run(ks, a, ps, nt=400):
    ks = np.asarray(ks)
    a = np.asarray(a, dtype=complex)
    a = a / np.sqrt(np.sum(np.abs(a) ** 2))
    n = int(ks.max() - ks.min() + 1)
    L = int(np.ceil(np.log2(n)))
    M = 4 * 2 ** L
    dk = ks[:, None] - ks[None, :]
    dq = ks[:, None] ** 2 - ks[None, :] ** 2
    # move the origin of k to the middle of the set: only a change of variables in x
    mid = (ks.max() + ks.min()) // 2
    kk = ks - mid
    dq = kk[:, None] ** 2 - kk[None, :] ** 2
    levels = list(range(0, L + 1))
    lhs = {p: np.zeros(len(levels)) for p in ps}
    Kp = {p: 0.0 for p in ps}
    idx = (dk % M).ravel()
    for _ in range(nt):
        t = rng.random()
        ph = np.exp(2j * np.pi * kk ** 2 * t)
        A = (a * ph)[:, None] * np.conj(a * ph)[None, :]
        c = np.bincount(idx, weights=A.real.ravel(), minlength=M) + 1j * np.bincount(idx, weights=A.imag.ravel(), minlength=M)
        u = np.maximum(np.real(np.fft.ifft(c) * M), 0)
        for p in ps:
            Kp[p] += np.mean(u ** (p / 2)) / nt
        for j, l in enumerate(levels):
            g = np.exp(-(dk / 2.0 ** l) ** 2 - (dq / (2.0 ** l * n)) ** 2)
            B = A * g
            c1 = np.bincount(idx, weights=B.real.ravel(), minlength=M) + 1j * np.bincount(idx, weights=B.imag.ravel(), minlength=M)
            s = np.maximum(np.real(np.fft.ifft(c1) * M), 1e-12)
            B = A * psi(dk / 2.0 ** l)
            c2 = np.bincount(idx, weights=B.real.ravel(), minlength=M) + 1j * np.bincount(idx, weights=B.imag.ravel(), minlength=M)
            w = np.real(np.fft.ifft(c2) * M)
            for p in ps:
                lhs[p][j] += np.mean(s ** (p / 2 - 2) * w ** 2) / nt
    mass = np.abs(a) ** 2
    res = []
    for lp in levels:
        r = 2 ** lp
        b = max(mass[(ks >= y) & (ks <= y + 2 * r)].sum() for y in ks)
        row = {'l+': lp, 'b': b}
        for p in ps:
            q = p / 2
            tot = sum(np.exp(-(2.0 ** (l - lp)) ** 2) * lhs[p][j] for j, l in enumerate(levels))
            row[p] = tot / b ** ((q - 1) / 2)
        res.append(row)
    return n, L, res, Kp, lhs


def cantor(J, digits, base):
    s = [0]
    for _ in range(J):
        s = [base * x + d for x in s for d in digits]
    return np.array(sorted(s))


if __name__ == '__main__':
    ps = [2.5, 3.5, 3.9]
    tests = []
    for J in [4, 5, 6, 7]:
        tests.append((f'full n=2^{J}', np.arange(2 ** J), np.ones(2 ** J)))
    for J in [3, 4, 5, 6]:
        k = cantor(J, [0, 1], 4)
        tests.append((f'Cantor {{0,1}} base 4, J={J}', k, np.ones(len(k))))
    for J in [3, 4, 5, 6]:
        k = cantor(J, [0, 3], 4)
        tests.append((f'Cantor {{0,3}} base 4, J={J}', k, np.ones(len(k))))
    for J in [3, 4, 5]:
        k = cantor(J, [0, 1, 2], 4)
        tests.append((f'Cantor {{0,1,2}} base 4, J={J}', k, np.ones(len(k))))
    for J in [4, 5, 6]:
        k = cantor(J, [0, 1], 4)
        # unequal masses in the two children of each cube: 0.9 and 0.1
        w = np.ones(1)
        for _ in range(J):
            w = np.concatenate([w * np.sqrt(0.9), w * np.sqrt(0.1)])
        # order of digits: most significant digit last in this construction; sort accordingly
        kk = np.zeros(1, dtype=int)
        for j in range(J):
            kk = np.concatenate([kk, kk + 4 ** j])
        o = np.argsort(kk)
        tests.append((f'Cantor {{0,1}} base 4, weights .9/.1, J={J}', kk[o], w[o]))
    for J in [5, 6, 7]:
        k = np.arange(2 ** J)
        tests.append((f'random signs n=2^{J}', k, rng.choice([-1.0, 1.0], len(k))))
    print('max over l_+ of LHS / b^((q-1)/2), and int |F|^p as a lower bound for K')
    for name, k, a in tests:
        nt = 300 if len(k) <= 64 else 120
        n, L, res, Kp, lhs = run(k, a, ps, nt)
        line = f'{name:42s} #k={len(k):4d} scales={L+1:2d} '
        for p in ps:
            m = max(r[p] for r in res)
            line += f' p={p}: {m:6.3f} (K>={Kp[p]:5.2f})'
        print(line, flush=True)
    print()
    print('dependence on b, full set n=2^7, and Cantor {0,1} base 4, J=6: l_+, b, LHS/b^((q-1)/2)')
    for name, k in [('full', np.arange(128)), ('cantor', cantor(6, [0, 1], 4))]:
        n, L, res, Kp, lhs = run(k, np.ones(len(k)), ps, 200)
        for r in res:
            print(name, r['l+'], '%.4f' % r['b'], ' '.join('%.3f' % r[p] for p in ps))
