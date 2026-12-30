#!/usr/bin/env python3
"""Continuation of t8_light.py with many more scales (illustration of Lemma 6.1, not a proof).

Same model and same normalisation as in t8_light.py:
F(x,t) = sum_k a_k e(k x + k^2 t), sum |a_k|^2 = 1, u = |F|^2,
LHS(l_+) = sum_l exp(-(2^(l-l_+))^2) int Sigma_l^(q-2) |Psi_l * u|^2,
b(l_+) = largest mass in an interval of length 2*2^l_+.

The frequencies are the Cantor set with the digits 0, 1 in base 4 and with J digits; |a_k|^2 is the product
measure with the weights w0, 1-w0. The integral over (x,t) is a mean over random points; the error bar is the
standard error of the mean over 8 batches. Phases are reduced exactly (integer arithmetic modulo 2^64).

At depth j the pairs (A_+,A_-) of the tree have sum m(A_+) m(A_-) = w0 (1-w0) rho^j, rho = w0^2 + (1-w0)^2.
So the sum over the scales should behave like the geometric sum 1 - rho^J, that is, it should stay bounded.
The last number of each entry is the quotient by 1 - rho^J.
"""
import sys
import numpy as np

rng = np.random.default_rng(2026)


def psi(y):
    y = np.abs(y)
    out = np.zeros_like(y, dtype=np.float32)
    m = (y > 0.5) & (y < 2)
    out[m] = np.cos(np.pi * np.log2(y[m]) / 2) ** 2
    return out


def cantor(J, w0):
    k = np.zeros(1, dtype=np.int64)
    m = np.ones(1)
    for j in range(J):
        k = np.concatenate([k, k + 4 ** j])
        m = np.concatenate([m * w0, m * (1 - w0)])
    o = np.argsort(k)
    return k[o], m[o]


def run(k, m, ps, npts, nb=8):
    n = int(k.max() - k.min() + 1)
    L = int(np.ceil(np.log2(n)))
    kk = k - (k.max() + k.min()) // 2
    dk = (kk[:, None] - kk[None, :]).astype(np.float64)
    dq = dk * (kk[:, None] + kk[None, :]).astype(np.float64)
    a = np.sqrt(m / m.sum())
    x = rng.integers(0, 2 ** 64, size=npts, dtype=np.uint64)
    t = rng.integers(0, 2 ** 64, size=npts, dtype=np.uint64)
    ku = kk.astype(np.uint64)
    ph = (ku[:, None] * x[None, :] + (ku * ku)[:, None] * t[None, :]).astype(np.float64) / 2.0 ** 64
    V = (a[:, None] * np.exp(2j * np.pi * ph)).astype(np.complex64)
    Vr, Vi = V.real.copy(), V.imag.copy()

    def form(M):
        return ((M @ Vr) * Vr).sum(0) + ((M @ Vi) * Vi).sum(0)

    u = np.abs(V.sum(0)) ** 2
    levels = list(range(L + 1))
    val = {p: np.zeros((len(levels), npts)) for p in ps}
    for j, l in enumerate(levels):
        S = np.exp(-(dk / 2.0 ** l) ** 2 - (dq / (2.0 ** l * n)) ** 2).astype(np.float32)
        S[S < 1e-12] = 0  # avoids denormal numbers
        s = np.maximum(form(S), 1e-6)
        w = form(psi(dk / 2.0 ** l))
        for p in ps:
            val[p][j] = s ** (p / 2 - 2) * w ** 2
    c = np.concatenate([[0], np.cumsum(m)])
    out = {}
    for p in ps:
        q = p / 2
        best = (0, 0, None)
        for lp in levels:
            hi = np.searchsorted(k, k + 2 * 2 ** lp, side='right')
            b = (c[hi] - c[:-1]).max() / m.sum()
            f = sum(np.exp(-(2.0 ** (l - lp)) ** 2) * val[p][j] for j, l in enumerate(levels)) / b ** ((q - 1) / 2)
            bt = f.reshape(nb, -1).mean(1)
            if bt.mean() > best[0]:
                best = (bt.mean(), bt.std(ddof=1) / np.sqrt(nb), lp)
        out[p] = best
    return L, out


if __name__ == '__main__':
    ps = [2.5, 3.5, 3.9]
    w0 = float(sys.argv[1])
    rho = w0 ** 2 + (1 - w0) ** 2
    print('max over l_+ of LHS / b^((q-1)/2) +- standard error [quotient by 1-rho^J]', flush=True)
    for J in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        k, m = cantor(J, w0)
        L, out = run(k, m, ps, 8 * (1000 if J <= 9 else 400))
        print(f'weights {w0}/{1-w0:.2f} J={J:2d} scales={L+1:2d} ' + '  '.join(
            f'p={p}: {out[p][0]:.3f}+-{out[p][1]:.3f} [{out[p][0]/(1-rho**J):.3f}]' for p in ps), flush=True)
