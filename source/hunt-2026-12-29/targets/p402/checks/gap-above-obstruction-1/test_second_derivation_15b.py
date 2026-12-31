"""Second derivation of Lemma 1.5(b) (auditor): elementary, without Lojasiewicz.
 (i)  exact identity  -B(w1,w1)=2 c1 e1 B(c,e),  -B(w2,w2)=2 c2 e2 B(c,e)   (notation of the proof of Lemma 1.2(a))
 (ii) spectral projections of S=Ad(g) are polynomials in S with coefficients <= C t^{-C}: test of
      dist([X_k,w],V) <= K eps  if Ad(g_k)V in V up to eps  (linear in eps)
 (iii) near-concircular quadruples: distance of a^c from the span of short brackets with bounded coefficients."""
import random
import numpy as np
from lib_exact import *

rng = random.Random(7)
nr = np.random.default_rng(7)

def part_i():
    # (i) exact
    bad = 0
    for d in (3, 5, 7, 10):
        S = Space(d)
        for _ in range(40):
            P = [rvec(rng, d) for _ in range(4)]
            a, b, c, e = [S.v(x) for x in P]
            tau = S.B(a, b)
            if tau == 0:
                continue
            c1, c2, e1, e2 = S.B(c, b) / tau, S.B(c, a) / tau, S.B(e, b) / tau, S.B(e, a) / tau
            cp = [z - c1 * x - c2 * y for x, y, z in zip(a, b, c)]
            ep = [z - e1 * x - e2 * y for x, y, z in zip(a, b, e)]
            w1 = [c1 * y - e1 * x for x, y in zip(cp, ep)]
            w2 = [c2 * y - e2 * x for x, y in zip(cp, ep)]
            ok = (-S.B(w1, w1) == 2 * c1 * e1 * S.B(c, e)) and (-S.B(w2, w2) == 2 * c2 * e2 * S.B(c, e))
            # decomposition of c^e
            lhs = S.wedge(c, e)
            rhs = [(c1 * e2 - c2 * e1) * x + y + z + t for x, y, z, t in
                   zip(S.wedge(a, b), S.wedge(a, w1), S.wedge(b, w2), S.wedge(cp, ep))]
            ok = ok and lhs == rhs
            # brackets
            ok = ok and S.bracket(S.wedge(a, w1), S.wedge(b, w2)) == [-tau * x - S.B(w1, w2) * y for x, y in
                                                                      zip(S.wedge(w1, w2), S.wedge(a, b))]
            u = [S.B(ep, w1) * x - S.B(cp, w1) * y for x, y in zip(cp, ep)]
            ok = ok and S.bracket(S.wedge(cp, ep), S.wedge(a, w1)) == S.wedge(a, u) and S.B(u, w1) == 0
            # |u|^2=|c'^e'|^2 |w1|^2 for -B
            area = S.B(cp, cp) * S.B(ep, ep) - S.B(cp, ep) ** 2
            ok = ok and S.B(u, u) == area * S.B(w1, w1)
            bad += not ok
    print("(i) exact identities: failures", bad)


# floating point part
def G(d):
    M = -2 * np.eye(d + 2)
    M[d:, d:] = [[0, 1], [1, 0]]
    return M


def v(x):
    return np.concatenate([x, [x @ x, 1.0]])


def wedge(a, b):
    return np.outer(a, b) - np.outer(b, a)


def T(c):
    d = len(c)
    M = np.eye(d + 2)
    M[:d, d + 1] = c
    M[d, :d] = 2 * c
    M[d, d + 1] = c @ c
    return M


def loxo(P, Q, t, O):
    d = len(P)
    J = np.eye(d + 2)
    J[d:, d:] = [[0, 1], [1, 0]]
    s = (P - Q) / ((P - Q) @ (P - Q))
    A = T(Q) @ J @ T(s)          # 0 -> P, oo -> Q
    D = np.eye(d + 2)
    D[:d, :d] = O
    D[d, d], D[d + 1, d + 1] = t, 1 / t
    return A @ D @ np.linalg.inv(A)


def basis(d):
    n = d + 2
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def adjm(M, d):
    pr = basis(d)
    n = d + 2
    idx = {p: k for k, p in enumerate(pr)}
    R = np.zeros((len(pr), len(pr)))
    for k, (i, j) in enumerate(pr):
        W = np.outer(M[:, i], M[:, j]) - np.outer(M[:, j], M[:, i])
        R[:, k] = [W[a, b] for (a, b) in pr]
    return R


def admat(X, d):
    pr = basis(d)
    g = G(d)
    R = np.zeros((len(pr), len(pr)))
    for k, (i, j) in enumerate(pr):
        Y = np.zeros((d + 2, d + 2))
        Y[i, j], Y[j, i] = 1, -1
        W = X @ g @ Y - Y @ g @ X
        R[:, k] = [W[a, b] for (a, b) in pr]
    return R


def orth(A):
    Q, R = np.linalg.qr(A)
    return Q


def part_ii_iii():
    # (ii)
    print("(ii) max dist([X,w],V)/eps, V=(exactly invariant space) perturbed by eps; rotations: random, order 2, order 3, identity")
    for d in (5, 7):
        pr = basis(d)
        for t in (.5, .1, .01):
            out = []
            for eps in (1e-4, 1e-6, 1e-8):
                worst = 0
                for it in range(12):
                    P, Q = nr.uniform(-.6, .6, size=(2, d))
                    kind = it % 4
                    if kind == 0:
                        O = np.linalg.qr(nr.normal(size=(d, d)))[0]
                    elif kind == 1:
                        H = np.linalg.qr(nr.normal(size=(d, d)))[0]
                        O = H @ np.diag([1.] * 2 + [-1.] * (d - 2)) @ H.T
                    elif kind == 2:
                        H = np.linalg.qr(nr.normal(size=(d, d)))[0]
                        R3 = np.eye(d)
                        R3[:3, :3] = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
                        O = H @ R3 @ H.T
                    else:
                        O = np.eye(d)
                    g = loxo(P, Q, t, O)
                    Sg = adjm(g, d)
                    X = wedge(v(P), v(Q))
                    # invariant space: span of real parts of eigenvectors of Sg (random selection, closed under conjugation)
                    lam, U = np.linalg.eig(Sg)
                    cols = []
                    for k in nr.permutation(len(lam))[:nr.integers(1, 6)]:
                        cols += [U[:, k].real, U[:, k].imag]
                    A = np.array(cols).T
                    uu, ss, _ = np.linalg.svd(A, full_matrices=False)
                    A = uu[:, ss > 1e-6]
                    E = nr.normal(size=A.shape)
                    V = orth(A + eps * E / np.linalg.norm(E))
                    SV = orth(Sg @ V)
                    e1 = np.linalg.norm(SV - V @ (V.T @ SV), 2)
                    aX = admat(X, d) @ V
                    e2 = np.linalg.norm(aX - V @ (V.T @ aX), 2)
                    worst = max(worst, e2 / e1)
                out.append("%.1e" % worst)
            print("   d=%d t=%.2f  eps=1e-4,1e-6,1e-8: ratio <= %s" % (d, t, out))

    # (iii) nearly concircular points: a^c as combination of brackets of length <=4, cost = norm of coefficients
    print("(iii) quadruples at distance h from a circle: best approximation of a^c by X, a^w1, a^w2, a^u with coefficients <= 1/sqrt(eps)")
    d = 5
    for h in (1e-1, 1e-2, 1e-3, 1e-5, 1e-7, 0):
        worst = 0
        for _ in range(200):
            ang = np.sort(nr.uniform(0, 2 * np.pi, 4))
            if min(np.diff(np.concatenate([ang, [ang[0] + 2 * np.pi]]))) < .3:
                continue
            ang = nr.permutation(ang)
            H = np.linalg.qr(nr.normal(size=(d, d)))[0]
            pts = [(.7 * np.cos(x) * H[0] + .7 * np.sin(x) * H[1]) + h * nr.normal(size=d) for x in ang]
            g = G(d)
            a, b, c, e = map(v, pts)
            B = lambda x, y: x @ g @ y
            tau = B(a, b)
            c1, c2, e1, e2 = B(c, b) / tau, B(c, a) / tau, B(e, b) / tau, B(e, a) / tau
            cp, ep = c - c1 * a - c2 * b, e - e1 * a - e2 * b
            w1 = c1 * ep - e1 * cp
            area = np.sqrt(max(0, B(cp, cp) * B(ep, ep) - B(cp, ep) ** 2))
            nn = lambda x: np.sqrt(max(0, -B(x, x)))
            # method 1 cost: 1/(area |w1|), method 2 error: |c1| area/|w1|
            for eps in (1e-6, 1e-10):
                err = min(eps / max(area, 1e-300), area) / nn(w1) ** 2
                worst = max(worst, err / np.sqrt(eps))
        print("   h=%.0e  max over eps of (error)/sqrt(eps) = %.2f" % (h, worst))


if __name__ == '__main__':
    part_i()
    part_ii_iii()
