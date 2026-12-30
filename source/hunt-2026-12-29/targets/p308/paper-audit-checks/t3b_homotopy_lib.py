"""Adversarial search for the two-variable lemma with continuation in lambda (each optimum is the start for the next lambda)."""
import sys, time
import numpy as np
from t3_twovar import *

rng = np.random.default_rng(0)


def step(Q, E, M):
    eps = 10 ** rng.uniform(-6, 0.3)
    K = rng.normal(size=(M, M)) + 1j * rng.normal(size=(M, M))
    r = rng.random()
    if r < 0.4:
        K = K * (rng.random((M, M)) < 0.2)
    elif r < 0.6:
        i = rng.integers(1, M)
        X = np.zeros_like(K); X[i] = K[i]; K = X
    K = (K - K.conj().T) / 2
    E2 = np.clip(E + (rng.normal() * eps if rng.random() < 0.3 else 0), -1, 1)
    w_, U_ = np.linalg.eigh(1j * K)
    X = Q @ (U_ * np.exp(-1j * eps * w_)) @ U_.conj().T
    xi = xi_vec(M, E2)
    X[:, 0] = xi / np.linalg.norm(xi)
    QQ, RR = np.linalg.qr(X)
    d = np.diag(RR)
    return QQ * (d / np.abs(d)), E2


def optimise(Q, E, M, lam, iters, patience):
    best = ratio(make_S(Q), lam)
    fail = 0
    for it in range(iters):
        try:
            Q2, E2 = step(Q, E, M)
            r = ratio(make_S(Q2), lam)
        except Exception:
            continue
        if np.isfinite(r) and r > best * (1 + 1e-9):
            if r > best * 1.001:
                fail = 0
            best, Q, E = r, Q2, E2
        else:
            fail += 1
            if fail > patience:
                break
    return best, Q, E


