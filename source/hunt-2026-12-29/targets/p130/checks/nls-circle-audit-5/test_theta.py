#!/usr/bin/env python3
"""Numerical test of the identities in the proof of Lemma 10.1 for small N.

f(y) = f1*y + f2*y^2 ; first step of the normal form only (F_(1): all quartic monomials with k != 0),
coefficients depend on the mass m (through the quintic term, Lemma 2.1).
Theta(u) = Xi^{-1}(u; m(u)), Xi = time-one flow of F_(1)(.;m).

Checked: det D Theta = 1 with the derivative through m(u); without that derivative the determinant of
D Xi^{-1}_m is 1, too; Jacobi's identity for complementary minors; the weighted row sums in (10.1).
"""
import itertools, sys
import numpy as np
from math import factorial
from scipy.integrate import solve_ivp


def monomials(N, f1, f2):
    modes = list(range(-N, N + 1))
    out = []
    for a, b in itertools.combinations_with_replacement(modes, 2):
        for c, d in itertools.combinations_with_replacement(modes, 2):
            if a + b != c + d or {a, b} & {c, d}:
                continue
            D = c * c + d * d - a * a - b * b  # D(lambda)=sum n^2 k_n, k_n = #(n,-)-#(n,+)
            al = 2 if a == b else 1
            be = 2 if c == d else 1
            c0 = f1 / 2 * 4 / (al * be)
            c1 = f2 / 3 * 36 / (al * be)
            out.append((a + N, b + N, c + N, d + N, D, c0, c1))
    return out


class Sys:
    def __init__(self, N, f1=1.0, f2=1.0):
        self.N = N
        self.n = 2 * N + 1
        mm = monomials(N, f1, f2)
        self.idx = np.array([m[:4] for m in mm])
        self.D = np.array([m[4] for m in mm], float)
        self.c0 = np.array([m[5] for m in mm])
        self.c1 = np.array([m[6] for m in mm])

    def grad_hess(self, X, m):
        """X = (u, ubar) complex 2n vector. returns gradient, Hessian and d/dm gradient of F."""
        n = self.n
        a, b, c, d = self.idx.T
        c, d = c + n, d + n
        L = np.stack([a, b, c, d])
        V = X[L]
        cf = (self.c0 + self.c1 * m) / (1j * self.D)
        cfm = self.c1 / (1j * self.D)
        G = np.zeros(2 * n, complex)
        Gm = np.zeros(2 * n, complex)
        H = np.zeros((2 * n, 2 * n), complex)
        for i in range(4):
            oth = [j for j in range(4) if j != i]
            p = V[oth[0]] * V[oth[1]] * V[oth[2]]
            np.add.at(G, L[i], cf * p)
            np.add.at(Gm, L[i], cfm * p)
            for j in oth:
                r = [k for k in oth if k != j]
                np.add.at(H, (L[i], L[j]), cf * V[r[0]] * V[r[1]])
        return G, H, Gm

    def flow(self, X0, m, t1):
        """flow of i du/dt = dF/dubar, -i dubar/dt = dF/du, with D_X and d/dm."""
        n = self.n
        J = np.zeros((2 * n, 2 * n), complex)
        J[:n, n:] = -1j * np.eye(n)
        J[n:, :n] = 1j * np.eye(n)

        def rhs(t, z):
            X = z[:2 * n]
            M = z[2 * n:2 * n + 4 * n * n].reshape(2 * n, 2 * n)
            w = z[2 * n + 4 * n * n:]
            G, H, Gm = self.grad_hess(X, m)
            return np.concatenate([J @ G, (J @ H @ M).ravel(), J @ (H @ w + Gm)])

        z0 = np.concatenate([X0, np.eye(2 * n).ravel(), np.zeros(2 * n)]).astype(complex)
        sol = solve_ivp(rhs, (0, t1), z0, method="DOP853", rtol=1e-13, atol=1e-16)
        z = sol.y[:, -1]
        return z[:2 * n], z[2 * n:2 * n + 4 * n * n].reshape(2 * n, 2 * n), z[2 * n + 4 * n * n:]

    def theta(self, X0, sign=-1.0):
        """Theta (sign=-1) or its inverse (sign=+1), with the full derivative (through m(u))"""
        n = self.n
        m = np.sum(X0[:n] * X0[n:])
        Y, M, w = self.flow(X0, m, sign)
        dm = np.concatenate([X0[n:], X0[:n]])
        return Y, M + np.outer(w, dm), M


def run(N, A, Mexp, Y, seed, f2=1.0):
    rng = np.random.default_rng(seed)
    S = Sys(N, 1.0, f2)
    n = S.n
    modes = np.arange(-N, N + 1)
    br = np.maximum(1, abs(modes))
    a = A * br.astype(float) ** (-Mexp)
    zeta = np.sqrt(rng.uniform(0.5, 1, n)) * np.exp(1j * rng.uniform(0, 2 * np.pi, n))
    u = np.sqrt(a) * zeta
    X0 = np.concatenate([u, u.conj()])
    q, DT, DX = S.theta(X0, -1.0)
    back, DTi, _ = S.theta(q, +1.0)
    J1 = np.where(br <= Y)[0]
    J2 = np.where(br > Y)[0]
    I1 = np.concatenate([J1, J1 + n])
    I2 = np.concatenate([J2, J2 + n])
    d = np.linalg.det
    minor1 = d(DT[np.ix_(I1, I1)])
    minor2 = d(DTi[np.ix_(I2, I2)]) if len(I2) else 1.0
    aa = np.sqrt(np.concatenate([a, a]))
    T = (DT - np.eye(2 * n)) * aa[None, :] / aa[:, None]
    rows = np.abs(T).sum(1) * np.concatenate([br, br]) / A
    disp = np.abs(q[:n] - u) / np.sqrt(a) * br / A
    print(f"N={N} A={A:g} M={Mexp} Y={Y} #mon={len(S.D)}: |Theta^-1 Theta-1|={np.abs(back-X0).max():.1e} "
          f"|det DTheta-1|={abs(d(DT)-1):.1e} |det DXi^-1-1|={abs(d(DX)-1):.1e} "
          f"|m-cons|={abs(np.sum(q[:n]*q[n:])-np.sum(abs(u)**2)):.1e} "
          f"minor J1={minor1.real:.12f} minor J2 of inverse={minor2.real:.12f} diff={abs(minor1-minor2):.1e} "
          f"max <n> rowsum/A={rows.max():.3f} max <n>|displ|/(A a^1/2)={disp.max():.3f}")


if __name__ == "__main__":
    for N in (2, 3, 5):
        for Mexp in (8, 12):
            for A in (0.05, 0.01, 0.001):
                for Y in (1, 2):
                    run(N, A, Mexp, Y, seed=int(1000 * N + Mexp + Y))
