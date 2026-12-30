"""Toy examples for Proposition 9 (p=2): J(nu;X_1..X_k;P) = double integral of |E exp(i M <xi, X_1...X_k u>)|.
nu, P: random points of self-similar sets of small dimension in the plane, X_h = norm * rotation, norms in a
Cantor-like set.  Shows (1) decay when neither measure is near a line, (2) no decay for orthogonal lines and trivial
rotations, i.e. the hypothesis on (p-1)-planes (alpha_{p-1}(Gamma) >= alpha_0) cannot be dropped.  Illustration only."""
import numpy as np
rng = np.random.default_rng(9)


def cantor(n, digits, base, depth):
    d = rng.choice(digits, size=(n, depth))
    return (d * base ** (-np.arange(1, depth + 1.))).sum(axis=1)


def J2(xi, u, norms, rots, k, M, nx=4000):
    s = np.ones(nx); R = np.tile(np.eye(2), (nx, 1, 1))
    for _ in range(k):
        s = s * norms(nx); R = R @ rots(nx)
    X = s[:, None, None] * R
    v = np.einsum('aij,bj->abi', X, u)                      # (nx, nu, 2)
    ph = np.einsum('ci,abi->acb', xi, v)
    return np.abs(np.exp(1j * M * ph).mean(axis=0)).mean()


base = 6.; depth = 9
dig = np.array([0, 1, 5])                                     # dimension log 3/log 6 = 0.61
norm = lambda n: 1 + cantor(n, np.array([0, 5]), 6., depth)   # dimension log 2/log 6 = 0.39
triv = lambda n: np.tile(np.eye(2), (n, 1, 1))


def rot(n):
    t = 2 * cantor(n, np.array([0, 5]), 6., depth)
    return np.stack([np.stack([np.cos(t), -np.sin(t)], -1), np.stack([np.sin(t), np.cos(t)], -1)], -2)


def curve(n):
    t = cantor(n, np.array([0, 5]), 6., depth)                # a set of dimension 0.39 on a parabola (not near a line)
    return np.stack([t, t ** 2], -1)


m = 60
for M in (1e2, 1e3, 1e4):
    A, B = curve(m), curve(m)
    A, B = A - curve(m), B - curve(m)
    l1 = np.stack([cantor(m, dig, base, depth), np.zeros(m)], -1)
    l2 = np.stack([np.zeros(m), cantor(m, dig, base, depth)], -1)
    print('M=%.0e  curved sets: ' % M, ' '.join('k=%d %.3f/%.3f' % (k, J2(A, B, norm, triv, k, M), J2(A, B, norm, rot, k, M))
                                               for k in (1, 2, 4, 6)),
          '| orthogonal lines, trivial rotations: k=6 %.3f; same line: k=6 %.3f'
          % (J2(l1, l2, norm, triv, 6, M), J2(l1, l1[::-1], norm, triv, 6, M)))
print('noise level of the average over 4000 samples: about', round(4000 ** -.5, 3))
