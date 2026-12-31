"""Periods of lambda_w on the unit circle and in the disc; pairings of omega_- and omega_+ with the classes of
Section 9.6; volume V(C).  Independent code (audit 3)."""
import numpy as np
from walk import *


def quartic_v(F, w):
    """vectorised: coefficient arrays of the quartic, ascending in X; shape (5, len(w))"""
    w = np.asarray(w, complex)
    G = F[:, :, 0][:, :, None] + F[:, :, 1][:, :, None] * w + F[:, :, 2][:, :, None] * w * w
    a, b, c = G[:, 2], G[:, 1], G[:, 0]
    out = np.zeros((5,) + w.shape, complex)
    for i in range(3):
        for j in range(3):
            out[i + j] += b[i] * b[j] - 4 * a[i] * c[j]
    return out


def agm(a, b):
    a = a.astype(complex); b = b.astype(complex)
    for _ in range(60):
        a1 = (a + b) / 2
        b1 = np.sqrt(a * b)
        sw = abs(a1 - b1) > abs(a1 + b1)
        b1 = np.where(sw, -b1, b1)
        if np.max(abs(a1 - b1) / abs(a1)) < 1e-15:
            return a1
        a, b = a1, b1
    return a


def lattice(F, w):
    """basis (w1, w2) of the period lattice of nu_w = dX/sqrt(f); vectorised"""
    w = np.atleast_1d(np.asarray(w, complex))
    f = quartic_v(F, w)
    g2, g3 = g23(f)
    # roots of 4t^3 - g2 t - g3
    n = len(w)
    M = np.zeros((n, 3, 3), complex)
    M[:, 1, 0] = 1; M[:, 2, 1] = 1
    M[:, 0, 2] = g3 / 4; M[:, 1, 2] = g2 / 4
    e = np.linalg.eigvals(M)
    # polish
    for _ in range(3):
        P = 4 * e ** 3 - g2[:, None] * e - g3[:, None]
        dP = 12 * e ** 2 - g2[:, None]
        with np.errstate(all='ignore'):
            st = P / dP
        st = np.where(np.isfinite(st) & (abs(st) < 1e-3 * (1e-300 + abs(e))), st, 0)
        e = e - st
    e1, e2, e3 = e[:, 0], e[:, 1], e[:, 2]
    a = np.sqrt(e1 - e3); b = np.sqrt(e1 - e2); c = np.sqrt(e2 - e3)
    b = np.where(abs(a - b) > abs(a + b), -b, b)
    c = np.where(abs(a - c) > abs(a + c), -c, c)
    w1 = np.pi / agm(a, b)
    w2 = 1j * np.pi / agm(a, c)
    # Gauss reduction
    for _ in range(200):
        sw = abs(w1) > abs(w2)
        w1, w2 = np.where(sw, w2, w1), np.where(sw, w1, w2)
        m = np.round((w2 / w1).real)
        if not np.any(m):
            break
        w2 = w2 - m * w1
    im = (np.conj(w1) * w2).imag
    w2 = np.where(im < 0, -w2, w2)
    return w1, w2


def area(F, w):
    w1, w2 = lattice(F, w)
    return abs((np.conj(w1) * w2).imag)


def real_imag(F, w):
    """for |w|=1, det C=1: primitive real period R>0 and imaginary period iVv, Vv>0, of lambda_w = w nu_w, and index"""
    w = np.atleast_1d(np.asarray(w, complex))
    w1, w2 = lattice(F, w)
    l1, l2 = w * w1, w * w2
    n = len(w)
    R = np.full(n, np.inf); V = np.full(n, np.inf); err = np.zeros(n)
    best_r = np.full(n, np.inf); best_v = np.full(n, np.inf)
    for i in range(-2, 3):
        for j in range(-2, 3):
            if (i, j) == (0, 0) or np.gcd(i, j) != 1:
                continue
            u = i * l1 + j * l2
            er = abs(u.imag) / abs(u); ev = abs(u.real) / abs(u)
            R = np.where(er < 3e-4, np.minimum(R, abs(u)), R)
            V = np.where(ev < 3e-4, np.minimum(V, abs(u)), V)
    A = abs((np.conj(w1) * w2).imag)
    # nodes closer than about 1e-12 to a critical value: rounding; use the nearest good node (weight < 1e-12)
    good = np.where(np.isfinite(R) & np.isfinite(V))[0]
    if len(good) < n and len(good):
        near = good[np.argmin(abs(np.arange(n)[:, None] - good[None, :]), axis=1)]
        R, V, A = R[near], V[near], A[near]
    return R, V, R * V / A


def ts_nodes(n=30, h=0.12):
    k = np.arange(-n, n + 1)
    t = k * h
    s = np.pi / 2 * np.sinh(t)
    x = np.tanh(s)
    dx = np.pi / 2 * np.cosh(t) / np.cosh(s) ** 2 * h
    om = 1 / (np.exp(2 * s) + 1) * 2     # 1-x, accurate
    op = 1 / (np.exp(-2 * s) + 1) * 2    # 1+x
    return x, dx, om, op


XN, DX, OM, OP = ts_nodes(28, 0.115)
