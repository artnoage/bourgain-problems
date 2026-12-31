"""Sanity checks for the second derivations in AUDIT-PAPER-2.md (evidence only, not proof).

A. For all V, 0 <= x, x+2 <= b, 0 < eta <= 1:
      |{E : R_E(b) < eta/(3 sqrt 2) * ||P_{x->b}(E)|| * R_E(x)}| <= 16 eta.
B. Boole: |{E : |G(y,y;E)| > 1/eta}| = 2 eta for a finite Jacobi matrix.
C. Exponential moments: int_I exp(-1/(2J) sum (X_j+Y_j)) dE  against  the product bound.
D. The explicit barrier x = 439008350045341 of lambda*mu for K = 4, m = 2.
"""
import numpy as np
from sympy import factorint

rng = np.random.default_rng(1)


def mobius(n):
    f = factorint(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)


def orbit(E, V, b):
    """psi(0..b+1) for psi(0)=0, psi(1)=1; V[n] is the potential at n (n>=1)."""
    psi = np.zeros((b + 2, E.size))
    psi[1] = 1.0
    for n in range(1, b + 1):
        psi[n + 1] = (E - V[n]) * psi[n] - psi[n - 1]
    return psi


def transfer_norm(E, V, x, b):
    a11 = np.ones_like(E); a12 = np.zeros_like(E)
    a21 = np.zeros_like(E); a22 = np.ones_like(E)
    for n in range(x + 1, b + 1):
        c = E - V[n]
        a11, a12, a21, a22 = c * a11 - a21, c * a12 - a22, a11, a12
    fro2 = a11**2 + a12**2 + a21**2 + a22**2
    return np.sqrt((fro2 + np.sqrt(np.maximum(fro2**2 - 4, 0))) / 2)


def checkA():
    worst = 0.0
    M = 4_000_001
    for trial in range(8):
        b = int(rng.integers(12, 40)); x = int(rng.integers(0, b - 6))
        V = np.zeros(b + 2)
        if trial < 3:
            V[1:] = [mobius(n) for n in range(1, b + 2)]
        elif trial < 6:
            V[1:] = rng.choice([-1.0, 0.0, 1.0], size=b + 1)
        else:
            V[1:] = 3 * rng.random(b + 1)
        W = 2 + np.abs(V).max() + 1
        E = np.linspace(-W, W, M); dE = E[1] - E[0]
        psi = orbit(E, V, b)
        Rb = np.hypot(psi[b], psi[b + 1]); Rx = np.hypot(psi[x], psi[x + 1])
        P = transfer_norm(E, V, x, b)
        for eta in (1.0, 0.3, 0.1, 0.03, 0.01):
            meas = np.count_nonzero(Rb < eta / (3 * np.sqrt(2)) * P * Rx) * dE
            worst = max(worst, meas / (16 * eta))
    print("A: largest measure / (16 eta) =", round(worst, 4), "(must be <= 1)")
    # sharper form, to see how much room there is
    for c in (1.0, 0.5):
        r = []
        for eta in (0.3, 0.1, 0.03, 0.01):
            r.append(np.count_nonzero(Rb < c * eta * P * Rx) * dE / (16 * eta))
        print("   constant", c, "instead of 1/(3 sqrt2): ratios", np.round(r, 4))


def checkB():
    b = 14
    V = rng.choice([-1.0, 0.0, 1.0], size=b)
    H = np.diag(V) + np.diag(np.ones(b - 1), 1) + np.diag(np.ones(b - 1), -1)
    ev, U = np.linalg.eigh(H)
    w = U[5] ** 2
    for eta in (0.2, 0.02):
        # {G > 1/eta}: roots of sum w/(E-e) = +-1/eta, as eigenvalues of a rank one perturbation
        up = np.linalg.eigvalsh(np.diag(ev) + eta * np.outer(U[5], U[5]))
        lo = np.linalg.eigvalsh(np.diag(ev) - eta * np.outer(U[5], U[5]))
        print("B: eta", eta, " measure", round(float((up - ev).sum() + (ev - lo).sum()), 12), " 2 eta", 2 * eta)


def checkC():
    """K = 6, m = 2 barriers repeated with random gaps and random signs."""
    K, m = 6, 2
    A = K**m
    J = 12
    pos = []; n = 0
    for _ in range(J):
        n += int(rng.integers(0, 25)); pos.append(n); n += A
    N = n + 7
    V = rng.choice([-1.0, 0.0, 1.0], size=N + 2)
    for x in pos:
        V[x + 1:x + A + 1] = 0
        for i in range(1, m + 1):
            V[x + K**i] = rng.choice([-1.0, 1.0])
    E = np.linspace(-1.5, 1.5, 600_001); dE = E[1] - E[0]
    logR = np.zeros((N + 1, E.size))
    p0 = np.zeros_like(E); p1 = np.ones_like(E); s = np.zeros_like(E)
    for n in range(1, N + 1):
        p0, p1 = p1, (E - V[n]) * p1 - p0
        r = np.hypot(p0, p1); p0 /= r; p1 /= r; s = s + np.log(r); logR[n] = s
    b = [x + A for x in pos]; nxt = pos[1:] + [N]
    X = np.array([logR[b[j]] - logR[pos[j]] for j in range(J)])
    Y = np.array([logR[nxt[j]] - logR[b[j]] for j in range(J)])
    lhs = np.exp(-(X + Y).sum(0) / (2 * J)).sum() * dE
    rhs = np.mean([np.sqrt((np.exp(-X[j]).sum() * dE) * (np.exp(-Y[j]).sum() * dE)) for j in range(J)])
    print("C: int exp(-(1/2J) sum) =", round(lhs, 4), " <= mean of products =", round(rhs, 4),
          "; int exp(-2Y_j) max =", round(float(max((np.exp(-2 * Y[j]).sum() * dE) for j in range(J))), 3), "<= 2 pi + |I|")
    print("   int exp(-2X_j) max =", round(float(max((np.exp(-2 * X[j]).sum() * dE) for j in range(J))), 3), "<= 2 pi")


def checkD():
    x = 439008350045341
    row = [mobius(x + j) for j in range(1, 17)]
    print("D: mu(x+1..x+16) =", row)
    assert all((row[j - 1] != 0) == (j in (4, 16)) for j in range(1, 17))
    print("   mu(48..51) =", [mobius(47 + j) for j in range(1, 5)], "(K=4, m=1, x=47)")


checkA(); checkB(); checkC(); checkD()
