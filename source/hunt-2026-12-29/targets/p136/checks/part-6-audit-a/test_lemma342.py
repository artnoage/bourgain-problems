#!/usr/bin/env python3
"""Lemma 34.2 for a Hamiltonian with V depending on P (not even in P => non-reversible Finsler metric), m = 1, 2.
H = |P|^2/2 + a(P) - sum U_j(P)(1-cos e_j) - sum W_j(P)(1-cos A_j)(1-cos B_j).
1. integrate an orbit on {H=1/2}; 2. compute L(X,X') by maximising P.v over D_X, compare with P.X';
3. compare the length with that of perturbed curves with the same end points: first variation 0, second variation > 0 (short arc)."""
import numpy as np
from scipy.integrate import solve_ivp
from test_lemma344_forms import forms
rng = np.random.default_rng(5)
for m in (1, 2):
    n, E, A, B = forms(m)
    qa = rng.normal(size=(3, n)); qa /= np.linalg.norm(qa, axis=1)[:, None]; fa = rng.uniform(0, 6, 3)
    ku = rng.normal(size=(m + 1, n)); ku /= np.linalg.norm(ku, axis=1)[:, None]
    kw = rng.normal(size=(m + 1, n)); kw /= np.linalg.norm(kw, axis=1)[:, None]
    ca = 0.05; u = 0.05; w = 0.05; al = 0.4            # much stronger dependence on P than (A2), (A3) allow
    a = lambda P: ca * np.sum(np.sin(qa @ P + fa)); da = lambda P: ca * np.cos(qa @ P + fa) @ qa
    d2a = lambda P: -ca * (qa.T * np.sin(qa @ P + fa)) @ qa
    U = lambda P: u * (1 + al * np.sin(ku @ P)); W = lambda P: w * (1 + al * np.sin(kw @ P))
    def H(P, X): return 0.5 * P @ P + a(P) - U(P) @ (1 - np.cos(E @ X)) - W(P) @ ((1 - np.cos(A @ X)) * (1 - np.cos(B @ X)))
    def HP(P, X): return P + da(P) - u * al * (np.cos(ku @ P) * (1 - np.cos(E @ X))) @ ku - w * al * (np.cos(kw @ P) * (1 - np.cos(A @ X)) * (1 - np.cos(B @ X))) @ kw
    def HPP(P, X): return np.eye(n) + d2a(P) + u * al * (ku.T * (np.sin(ku @ P) * (1 - np.cos(E @ X)))) @ ku + w * al * (kw.T * (np.sin(kw @ P) * (1 - np.cos(A @ X)) * (1 - np.cos(B @ X)))) @ kw
    def HX(P, X):
        pa, pb = A @ X, B @ X
        return -(U(P) * np.sin(E @ X)) @ E - (W(P) * np.sin(pa) * (1 - np.cos(pb))) @ A - (W(P) * (1 - np.cos(pa)) * np.sin(pb)) @ B
    def Lsup(X, v):
        P = v / np.linalg.norm(v); mu = np.linalg.norm(v) ** -1
        for _ in range(50):
            r = np.concatenate([HP(P, X) - mu * v, [H(P, X) - 0.5]])
            J = np.zeros((n + 1, n + 1)); J[:n, :n] = HPP(P, X); J[:n, n] = -v; J[n, :n] = HP(P, X)
            s = np.linalg.solve(J, -r); P = P + s[:n]; mu += s[n]
            if np.linalg.norm(s) < 1e-15: break
        return P @ v, P
    worst = [0, 0, 9e9]
    for trial in range(6):
        X0 = rng.uniform(0, 2 * np.pi, n); d = rng.normal(size=n); _, P0 = Lsup(X0, d)
        S = 1.5
        sol = solve_ivp(lambda s, z: np.concatenate([-HX(z[:n], z[n:]), HP(z[:n], z[n:])]), (0, S), np.concatenate([P0, X0]), rtol=1e-12, atol=1e-13, dense_output=True)
        xg, wg = np.polynomial.legendre.leggauss(40); sg = 0.5 * S * (xg + 1); wg = 0.5 * S * wg
        Z = sol.sol(sg).T
        PX = np.array([z[:n] @ HP(z[:n], z[n:]) for z in Z]); LL = np.array([Lsup(z[n:], HP(z[:n], z[n:]))[0] for z in Z])
        worst[0] = max(worst[0], np.max(np.abs(PX - LL)), abs(H(Z[-1][:n], Z[-1][n:]) - 0.5))
        L0 = wg @ LL
        for q in range(4):
            c = rng.normal(size=(3, n)); fr = np.arange(1, 4) * np.pi / S
            eta = np.sin(np.outer(sg, fr)) @ c; deta = (np.cos(np.outer(sg, fr)) * fr) @ c
            def Lp(ep): return wg @ np.array([Lsup(z[n:] + ep * eta[k], HP(z[:n], z[n:]) + ep * deta[k])[0] for k, z in enumerate(Z)])
            ep = 1e-3; lp, lm = Lp(ep), Lp(-ep)
            worst[1] = max(worst[1], abs(lp - lm) / (2 * ep)); worst[2] = min(worst[2], (lp + lm - 2 * L0) / ep**2)
    print(f"m={m}: max |P.X' - L(X,X')| = {worst[0]:.2e};  max |first variation| = {worst[1]:.2e};  min second variation = {worst[2]:.3f}")
