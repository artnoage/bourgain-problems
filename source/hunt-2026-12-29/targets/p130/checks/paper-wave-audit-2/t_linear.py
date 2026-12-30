"""Numerical tests of Section 2 (truncated matrices) and of the derivative bounds of Lemma 7.1/7.2."""
import numpy as np
rng = np.random.default_rng(0)
rs = 1 / 2560
L = 400  # truncation


def Wmat(v, L):
    # v[i] for i>=1, zero beyond
    j = np.arange(1, L + 1)
    J, K = np.meshgrid(j, j, indexing="ij")
    vv = np.zeros(2 * L + 2, dtype=complex)
    vv[1:len(v)] = v[1:]
    s = J + K
    d = np.abs(J - K)
    W = np.zeros((L, L), dtype=complex)
    ev = (s % 2 == 0)
    W[ev] = vv[(s[ev] // 2)] - np.where(d[ev] > 0, vv[d[ev] // 2], 0)
    return W


def eig(v, L):
    j = np.arange(1, L + 1)
    M = np.diag(j.astype(complex) ** 2) + Wmat(v, L)
    w, X = np.linalg.eig(M)
    order = np.argsort(w.real)
    w = w[order]
    X = X[:, order]
    X = X / np.diag(X)
    return w, X.T  # X.T[j] = eta_j.


def randv(nmax, amp, kind):
    v = np.zeros(nmax + 1, dtype=complex)
    if kind == 0:
        v[1:] = amp * np.exp(2j * np.pi * rng.random(nmax))
    elif kind == 1:
        v[1:] = amp * rng.choice([-1, 1], nmax)
    elif kind == 2:
        v[1:] = amp * (2 * rng.random(nmax) - 1)
    elif kind == 3:
        v[1:] = amp
    elif kind == 4:
        v[1:] = amp * (-1.0) ** np.arange(nmax)
    return v


m1 = m2 = m3 = 0
for kind in range(5):
    for amp in (4 * rs, 2 * rs, rs):
        v = randv(L, amp, kind)
        w, eta = eig(v, L)
        j = np.arange(1, L + 1)
        keep = L // 2
        r1 = np.max(np.abs(w - j ** 2)[:keep]) / (4 * amp)
        J, K = np.meshgrid(j, j, indexing="ij")
        D = np.abs(J ** 2 - K ** 2).astype(float)
        np.fill_diagonal(D, 0)
        r2 = np.max((np.abs(eta) * D)[:keep]) / (5 * amp)
        m1 = max(m1, r1); m2 = max(m2, r2)
        # derivative test  |v| <= 2 r_*
        if amp <= 2 * rs:
            for kd in range(5):
                d = randv(L, 1.0, kd)
                h = 1e-6
                wp, _ = eig(v + h * d, L)
                wm, _ = eig(v - h * d, L)
                der = (wp - wm) / (2 * h)
                m3 = max(m3, np.max(np.abs(der[:keep] - d[1:keep + 1])))
print("Lemma 2.1(a): |Lambda-j^2|/(4|v|) max", m1, " |eta||j^2-l^2|/(5|v|) max", m2)
print("Lemma 2.1(c): max |D Lambda_j[d] - d_j| =", m3, " (allowed 0.0625)")

# Lemma 2.2: sum_b b^{1/2} sup|Omega| <= C (j1 j2 j3)^{1/2}; test the ratio for V=0 and for random v (pointwise in v)
Nm = 120
Lx = 200
v = randv(Lx, 2 * rs, 1).real
w, eta = eig(v, Lx)
eta = eta.real
cn = 1 / np.sqrt((eta ** 2).sum(1))
x = (np.arange(4096) + 0.5) * np.pi / 4096
phi = np.sqrt(2 / np.pi) * np.sin(np.outer(np.arange(1, Lx + 1), x))
psi = (cn[:, None] * eta) @ phi
dx = np.pi / 4096
best = 0
for _ in range(400):
    j1, j2, j3 = [int(np.exp(rng.uniform(0, np.log(50)))) for _ in range(3)]
    f = psi[j1 - 1] * psi[j2 - 1] * psi[j3 - 1]
    Om = psi[:150] @ f * dx
    val = (np.sqrt(np.arange(1, 151)) * np.abs(Om)).sum() / np.sqrt(j1 * j2 * j3)
    best = max(best, val)
print("Lemma 2.2: max of sum b^{1/2}|Omega|/(j1j2j3)^{1/2} for one random v:", best)

# (2.2)
for j in (1, 2, 3, 10, 100, 1000):
    l = np.arange(1, 200000)
    l = l[l != j]
    print(j, "sum 1/|l^2-j^2| =", (1 / np.abs(l.astype(float) ** 2 - j ** 2)).sum(), end="; ")
print()
